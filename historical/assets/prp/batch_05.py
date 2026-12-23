"""Đạo cụ lô 05 (HC-PRP-101..130): cảng đói, kho giấy Warsaw, phố đèn che, dây phơi, bàn ăn thiếu một người, rừng cao su, làng ẩn, tàu trắng, bến cảng Sậy; và đàn thú dùng chung.

Gốc (0,0) là điểm chạm sàn, hoặc chỗ nắm với vật cầm tay; y âm là lên. Người lớn cao khoảng 330 đơn vị, 2 đơn vị xấp xỉ 1 cm.
Trạng thái (mở/đóng, đầy/vơi, sáng/tắt, đi/đứng) là tham số của cùng một mã. chi='...': chỉ vẽ một món trong bộ, gốc đặt ở chỗ cầm.
Vật buông tay theo hệ `thang`: luôn rủ thẳng xuống đất. Chữ trên giấy là vạch, trừ nơi kịch bản nêu đúng chữ. Vật rất nhỏ được phóng 1,5 đến 2 lần, có ghi ở từng mã.
"""
from ...core.registry import asset
from .kit_b_vatdung import *
from .kit_b_thu import *


# ================================================================ Piraeus 1941
@asset('HC-PRP-101', 'Bao đậu, giỏ trứng, bó hành', era='WW2', basis='hàng cứu đói cảng Piraeus 1941–1942 gồm đậu, hành, trứng; bao đay, giỏ liễu, hành bện túm; hình khối chung', w=360, h=210)
def dau_trung_hanh(g, do=0., chi='ca', day_=1., lan=0., held=True):
    """do: 0..1 bao nứt, đậu trào ra ván như mưa. day_: mực đậu trong bao mở miệng. chi='bao' (gốc ở đáy), 'trung' (gốc ở quai giỏ), 'hanh' (gốc ở túm lá),
    'cu': một củ hành trên ván, lan là quãng lăn (px)."""
    dau = ('#d9b978', '#c79c58', '#e6cd96')

    def cu(x, y, r, rot=0., key=0):
        with g.at(x, y, rot=rot):
            c = ('#c98343', '#b9733a', '#d6985a')[key % 3]
            p = S([(-r * .16, -r * 1.24), (-r * .34, -r * .92), (-r * .98, -r * .36), (-r * .84, r * .58), (0, r * .92), (r * .84, r * .58), (r * .98, -r * .36), (r * .34, -r * .92), (r * .14, -r * 1.24)])
            ob(g, p, [shade(c, .34), c, shade(c, -.38)], 2.4, (-r, -r), (r, r))
            with g.clip(p):
                for q in (-.62, -.24, .2, .58):
                    g.curve([(0, -r * 1.1), (q * r * 1.2, -r * .1), (q * r * .5, r)], 1.5, shade(c, -.42), .6)
                g.curve([(-r * .5, -r * .45), (-r * .66, 0), (-r * .5, r * .35)], r * .14, '#fff0d2', .55)
            for q in (-.2, 0, .2):
                g.line([(q * r, r * .86), (q * r * 1.8, r * 1.12)], 1.5, '#e8d9b0')

    def bao(x):
        k = ease(clamp(do))
        with g.at(x, 0):
            if k < .02:
                def trong(g, mx, my, m):
                    y = my + (1 - clamp(day_)) * 14 - 4
                    g.ellipse(mx, y, m * .92, 12, '#b98f4f', outline=False, shade_k=0)
                    r = rnd('mặt đậu')
                    for _ in range(46):
                        a, q = r.uniform(0, TAU), math.sqrt(r.random())
                        hat(g, mx + m * .84 * q * math.cos(a), y - 5 * (1 - q) + 10 * q * math.sin(a), 4.2, r.choice(dau), r.uniform(-40, 40))
                contact(g, 0, 0, 78, 9, .45)
                bao_tai(g, 138, 176, '#b6976a', 'bao đậu', buoc=False, mieng=trong if day_ > .05 else None, soc='#5f7f8f')
                return
            contact(g, 10, 0, 96, 9, .45)
            with g.at(0, 0, rot=-7 * k):
                p = bao_tai(g, 138 + 14 * k, 176 - 62 * k, '#b6976a', 'bao đậu', buoc=True, soc='#5f7f8f')
                ob(g, S([(30, -86 + 24 * k), (44, -104 + 24 * k), (52, -62 + 14 * k), (62, -20), (44, -16), (38, -50)]), ['#3b2c1a', '#5c4427'], 2.4)      # vết nứt
            r = rnd('đậu trào')
            for i in range(int(26 + 150 * k)):                                       # dòng đậu tuôn rồi trải trên ván
                u = r.random()
                xx = 46 + (30 + 150 * k) * (u ** .8)
                h = 46 * k * (1 - u) ** 1.7
                hat(g, xx + r.uniform(-5, 5), -r.random() * h - 2, r.uniform(3.8, 5.2), r.choice(dau), r.uniform(-60, 60))
            for i in range(int(20 * k)):                                             # vài hạt còn nảy
                ph = r.random()
                f = (g.t * 1.3 + ph) % 1.
                hat(g, 70 + 170 * ph * k, -4 - 46 * abs(math.sin(f * TAU)) * (1 - f) * r.uniform(.3, 1), 4.2, r.choice(dau))

    def gio(x, y, s=1.):
        with g.at(x, y, scale=s):
            r = rnd('trứng')
            net(g, [(-50, 0), (-40, -64), (0, -88), (40, -64), (50, 0)], 6, '#a9793f', 3)     # quai, vẽ sau lưng trứng
            for i, (q, h) in enumerate(((-34, -6), (-12, -14), (12, -14), (34, -6), (-24, 0), (0, -3), (24, 0))):
                c = ('#f3e6cf', '#e4c9a4', '#f8efdf')[i % 3]
                ob(g, S([(q - 13, h), (q - 9, h - 17), (q, h - 24), (q + 9, h - 17), (q + 13, h), (q, h + 9)]), [shade(c, .4), c, shade(c, -.3)], 2.2, (q - 13, h - 20), (q + 13, h + 8))
            p = S([(-58, -2), (-50, 34), (-38, 58), (38, 58), (50, 34), (58, -2)])
            q = L([(-60, -2), (60, -2), (48, 60), (-48, 60)])
            ob(g, q, ['#c99a55', '#a97b3e', '#7a552a'], 2.6, (-60, 0), (60, 0))
            with g.clip(q):
                for i in range(5):
                    yy = 6 + i * 12
                    dash(g, [(-62, yy), (62, yy)], 8, 11, 7, shade('#c99a55', .22 if i % 2 else .05))
                    g.line([(-62, yy + 6), (62, yy + 6)], 1.6, '#5e4020', .7)
            ob(g, R(-64, -8, 128, 12, 6), ['#dcb06a', '#9a6d36'], 2.4)
            dash(g, [(-60, -2), (60, -2)], 7, 4, 7, '#6d4a22', .5)

    def bo(x, y):
        """Túm hành bện lá, gốc ở đầu túm."""
        with g.at(x, y):
            for i, (q, h, a) in enumerate(((-22, 56, 10), (24, 60, -12), (0, 74, 0), (-16, 92, 6), (18, 96, -8), (0, 114, 2))):
                g.curve([(0, 2), (q * .4, h * .5), (q, h - 14)], 7, '#6d6a34')
                g.curve([(0, 2), (q * .4, h * .5), (q, h - 14)], 4, '#a7a258')
            for i, (q, h, a) in enumerate(((-24, 62, 10), (26, 66, -12), (1, 78, 0), (-19, 98, 6), (20, 102, -8), (0, 120, 2))):
                cu(q, h, 18, a, i)
            for q in (-10, -3, 5, 11):
                g.curve([(q * .3, 4), (q * .9, -10), (q * 1.9, -22)], 5.4, '#6d6a34')
                g.curve([(q * .3, 4), (q * .9, -10), (q * 1.9, -22)], 3, '#c2bb72')
            day(g, [(-8, 4), (0, 8), (8, 4)], 5, '#cdb27a', xoan=False)

    if chi == 'cu':
        contact(g, 0, 0, 20, 5, .4)
        cu(0, -17, 19, math.degrees(lan / 19) + (74 if not lan else 0))
        return
    if chi == 'trung':
        with thang(g, 1.6 * math.sin(g.t * 1.3), held):
            gio(0, 88)
        return
    if chi == 'hanh':
        with thang(g, 2 * math.sin(g.t * 1.2), held):
            bo(0, 0)
        return
    if chi == 'bao':
        bao(0)
        return
    if do < .02:
        contact(g, 144, 0, 34, 6, .36)                                              # hành dựa sau, giỏ đứng trước
        with g.at(140, -136, rot=4):
            bo(0, 0)
    bao(-88)
    contact(g, 46 + 92 * do, 0, 60, 8, .42)
    gio(46 + 92 * do, -60)
    if do >= .02:
        cu(-2 + 150 * do, -15, 17, 80, 1)


# ================================================================ Warsaw 1950
@asset('HC-PRP-102', 'Thùng sữa kim loại hoen gỉ, nắp kẹp', era='WW2', basis='hai thùng sữa đựng phần hai kho lưu trữ bí mật ghetto Warsaw, đào thấy ngày 1/12/1950 (hiện vật Viện Lịch sử Do Thái và USHMM), cỡ thùng ước theo người đứng cạnh, chưa đối chiếu số đo', w=350, h=190)
def thung_sua(g, the='dat', mo=.55, sang=1., giay=1., chi='ca', do=0.):
    """the='dat': hai thùng nằm nghiêng trong hố đất như hai người ngủ; 'dung': hai thùng đứng trên sàn phòng sấy. mo: 0 nắp kẹp … 1 nắp bật ngửa; sang: ánh ấm từ lòng thùng;
    giay: cuộn giấy lộ ở miệng. chi='mot': một thùng đứng, gốc giữa đáy; do: 0..1 thùng bị dốc ngược về phía phải (dùng với chi='mot')."""
    def thung(mo, sang, key, giay=1.):
        c = '#a7a9a2'
        def nap(m):
            """Nắp mũ có quai kẹp, bản lề bên trái."""
            with g.at(-26, -122, rot=-112 * ease(m)):
                ob(g, S([(-3, 2), (-3, -9), (8, -17), (26, -20), (44, -17), (55, -9), (55, 2)]), [shade(c, .34), c, shade(c, -.36)], 2.4, (0, 0), (52, 0))
                ob(g, R(-4, -2, 60, 8, 3), [shade(c, .14), shade(c, -.38)], 2.2)
                net(g, [(16, -18), (26, -27), (36, -18)], 4.4, shade(c, -.1), 2.4)
                g.ellipse(40, -9, 6, 3, '#9a5a30', outline=False, shade_k=0, alpha=.7)
        if mo > .5:
            nap(mo)
        if mo > .06:
            ob(g, O(0, -121, 25, 7), ['#1c1814', '#3a2d1c'], 2.2)
            if giay:
                for i, (q, h, rr) in enumerate(((-12, 24, -9), (3, 30, 3), (14, 20, 12))):
                    with g.at(q, -119, rot=rr):
                        ob(g, R(-6, -h * giay, 12, h * giay, 3), ['#d8c79c', '#f6ebcf', '#b7a276'], 1.8, (-6, 0), (6, 0))
                        g.ellipse(0, -h * giay, 6, 2.4, '#efe0ba', width=1.5, shade_k=0)
        than = S([(-46, 0), (-48, -8), (-47, -74), (-42, -88), (-27, -102), (-25, -120), (25, -120), (27, -102), (42, -88), (47, -74), (48, -8), (46, 0), (0, 4)])
        cyl(g, than, c, 3, hi=.42, lo=-.48, kind='xuoc', a=.4)
        r = rnd(f'gỉ{key}')
        with g.clip(than):
            for _ in range(15):                                                    # gỉ loang, vết lõm
                x, y, s = r.uniform(-46, 46), r.uniform(-104, 2), r.uniform(5, 17)
                soft(g, O(x, y, s, s * r.uniform(.4, .9)), r.choice(('#8f4f26', '#a8642f', '#6e3a1d')), .55, 3)
                if r.random() < .5:
                    g.curve([(x, y), (x + 1, y + 12), (x, y + r.uniform(16, 34))], 2.6, '#8a4c26', .5)
            for y in (-78, -14):
                g.curve([(-50, y), (0, y + 7), (50, y)], 6, shade(c, -.45), .8)
                g.curve([(-50, y - 2), (0, y + 5), (50, y - 2)], 2.4, shade(c, .5), .8)
        g.c.drawPath(than, g.stroke_paint(shade(c, -.72), 3))
        for s in (-1, 1):                                                          # quai hai bên cổ
            net(g, [(s * 29, -103), (s * 47, -106), (s * 50, -88), (s * 43, -82)], 5.4, shade(c, -.12), 2.8)
        if mo <= .5:
            nap(mo)
        if mo < .06:                                                               # kẹp gài
            for s in (-1, 1):
                net(g, [(s * 27, -108), (s * 32, -118), (s * 27, -128)], 4, '#6d6f6a', 2.2)
        if sang and mo > .06:
            keep, g.tint = g.tint, None
            k = sang * ease(min(1, mo * 2)) * (.92 + .08 * math.sin(g.t * 1.9))
            g.beam([(-22, -121), (22, -121), (60, -206), (-60, -206)], '#ffd68a', .34 * k, 12)
            g.glow(0, -128, 92, '#ffcf80', .62 * k)
            g.tint = keep

    if chi == 'mot':
        contact(g, 0, 0, 56, 8, .45)
        with g.at(48 * ease(do), -48 * math.sin(math.pi * ease(do) * .5) * 2.4 * do, rot=150 * ease(do)):
            thung(mo, sang, 0, giay)
        return
    if the == 'dung':
        for x, m, s in ((62, 0., 0.), (-62, mo, sang)):
            contact(g, x, 0, 56, 8, .45)
            with g.at(x, 0):
                thung(m, s, x, giay)
        return
    r = rnd('hố đất')
    c = '#6d5238'
    sau = [(-172, 4), (-160, -34), (-128, -62), (-84, -74), (-30, -70), (30, -82), (84, -72), (132, -52), (166, -20), (174, 4)]
    ob(g, L([*sau, (90, 11), (0, 13), (-90, 11)]), [shade(c, -.12), shade(c, -.46)], 2.8, kind='dat', a=.6)
    for x, y, rot, m, s, k in ((26, -46, 68, 0., 0., 1), (-104, -26, 57, mo, sang, 0)):
        with g.clip(R(-260, -300, 520, 302)), g.at(x, y, rot=rot):
            soft(g, O(4, -40, 50, 84), '#1a100a', .5, 8)
            thung(m, s, k, giay)
    truoc = [(-176, 6), (-166, -16), (-140, -27), (-104, -16), (-60, -25), (-20, -11), (30, -20), (76, -11), (122, -25), (158, -12), (176, 6)]
    ob(g, S([*truoc, (110, 13), (0, 15), (-110, 13)]), [shade(c, .16), shade(c, -.32)], 2.6, kind='dat', a=.6)
    for _ in range(30):
        x = r.uniform(-160, 160)
        q = r.uniform(2.5, 7)
        g.ellipse(x, r.uniform(-12, 6), q, q * .66, shade(c, r.uniform(-.4, .34)), outline=False, shade_k=0)
    for x, y, a in ((-150, -26, -12), (106, -24, 8), (142, -8, 20)):                 # gạch vụn
        with g.at(x, y, rot=a):
            hop(g, -15, 5, 30, 12, 6, 5, '#a65b3f', 2, kind='dat')


@asset('HC-PRP-103', 'Vỏ kẹo và tờ khai viết tay cùng một chữ r lệch', era='WW2', basis='vỏ kẹo, giấy khai lượm trong kho lưu trữ bí mật ghetto Warsaw 1940–1943; giấy kẹo in hải đăng là hư cấu; phóng 2 lần; chữ là nét lượn, chỉ chữ r là thật theo kịch bản', w=300, h=204)
def vo_keo(g, chi='ca', r_=1., keo=True, tan=0., held=True):
    """'ca': hai món kẹp trên giá soi nhỏ của phòng lưu trữ. 'vo': riêng vỏ kẹo duỗi phẳng, gốc ở mép dưới; 'to': riêng tờ khai nửa trang; 'keo': viên kẹo còn gói, gốc ở tai xoắn.
    r_: độ nổi của chữ r lệch (0 tắt … 1 rõ, có khoanh); keo: viên kẹo đặt cạnh; tan: 0..1 mực tím nhạt dần."""
    muc = mix('#4a3568', '#cdbfb0', clamp(tan))

    def vo(s=1., nhau=1.):
        with g.at(0, 0, scale=s):
            r = rnd('giấy bóng')
            c = '#e9dcc0'
            mep = [(-62, 2), (-56, -10), (-64, -20), (-55, -32), (-63, -44), (-54, -58), (-62, -70), (-30, -73), (0, -70), (30, -74), (62, -70), (55, -56), (64, -44), (54, -30), (63, -18), (55, -8), (62, 2), (28, 0), (0, 3), (-30, 0)]
            p = L(mep)
            ob(g, p, [shade(c, .3), c, shade(c, -.18)], 2.2, ink='#6d5b40')
            with g.clip(p):
                fill(g, R(-40, -80, 80, 90), ['#8fb8cc', '#dfe9e2'])
                g.rect(-40, -24, 80, 30, '#3d6f8f', outline=False, shade_k=0)
                for i in range(3):
                    g.curve([(-40, -18 + i * 8), (-14, -22 + i * 8), (12, -17 + i * 8), (40, -21 + i * 8)], 2, '#cfe4ea', .9)
                ob(g, S([(-16, -14), (-4, -24), (14, -22), (24, -12), (4, -9)]), ['#6d6156', '#40382f'], 1.6)       # mỏm đá
                ob(g, L([(-5, -22), (-3.6, -52), (7.6, -52), (9, -22)]), ['#fff6e6', '#cdbfa8'], 1.8, (-5, 0), (9, 0))      # hải đăng sọc đỏ
                for y in (-30, -44):
                    g.poly([(-4.8, y), (8.8, y), (8.4, y - 7), (-4.4, y - 7)], '#c3402f', outline=False, shade_k=0)
                ob(g, R(-3, -60, 10, 8), ['#ffd98a', '#e2a63e'], 1.6)
                ob(g, L([(-5, -60), (2, -67), (9, -60)]), ['#c3402f', '#7e241a'], 1.6)
                g.beam([(6, -56), (40, -66), (40, -48)], '#fff3c0', .7, 2, mode='SrcOver')
                g.beam([(-2, -56), (-40, -64), (-40, -50)], '#fff3c0', .7, 2, mode='SrcOver')
                for s_ in (-1, 1):                                                # hai tai giấy còn nếp xoắn, có dòng viết tay
                    for i in range(5):
                        g.line([(s_ * 42, -64 + i * 14), (s_ * 62, -70 + i * 17)], 1.5, shade(c, -.3), .8)
                for _ in range(9):
                    x, y = r.uniform(-56, 56), r.uniform(-68, 0)
                    g.line([(x, y), (x + r.uniform(-16, 16), y + r.uniform(-14, 14))], 1.2, '#ffffff', .55 * nhau)
                g.rect(-38, -12, 76, 15, '#f3e9d2', outline=False, shade_k=0, alpha=.92)
                q = quad((-38, -13), (38, -13), (38, 4), (-38, 4))
                dong_tay(g, q, 1, 'dòng vỏ kẹo', 1.5, muc, 1., .06, .96, .55, .55)
                g.rect(6, -11, 13, 13, '#f3e9d2', outline=False, shade_k=0)
                chu_r(g, 12, 0, 12, muc, 2.)
            if r_ > .02:
                g.c.drawPath(O(12.5, -5, 11, 9, -10), g.stroke_paint('#c23a2a', 1.7, r_))

    def to(s=1.):
        with g.at(0, 0, scale=s):
            q = to_giay(g, 112, 104, '#e6d3a6', 2.2, 1.6, .4, 'khai')
            g.line([q(.14, .115), q(.62, .115)], 3.2, muc, .95)
            dong_tay(g, q, 6, 'tờ khai', 1.7, muc, .95, .10, .92, .26, .84, r=((1, .54), (3, .27)))
            if r_ > .02:
                for i, u in ((1, .54), (3, .27)):
                    x, y = q(u + .01, .26 + i * .116 - .01)
                    g.c.drawPath(O(x, y - 1, 9.6, 9, -10), g.stroke_paint('#c23a2a', 1.8, r_))
            x, y = q(.82, .92)                                                     # dấu ngón tay
            for i in range(4):
                g.c.drawPath(O(x, y - 4, 3 + i * 2.6, 4 + i * 3.1, 12), g.stroke_paint('#5b4a7a', 1.3, .85))
            for v in (.5,):                                                        # nếp gấp đôi
                g.line([q(0, v), q(1, v)], 1.6, '#8a7449', .7)
                g.line([q(0, v + .012), q(1, v + .012)], 1.2, '#fff6de', .7)

    def vien(s=1.):
        with g.at(0, 0, scale=s):
            for k in (-1, 1):
                ob(g, L([(k * 13, 0), (k * 31, -11), (k * 28, -4), (k * 34, 1), (k * 28, 6), (k * 31, 12)]), ['#f0e4ca', '#a9c3cd'], 1.8)
            ob(g, S([(-15, 0), (-11, -11), (0, -14), (11, -11), (15, 0), (11, 11), (0, 14), (-11, 11)]), ['#ffe0a0', '#e0913a', '#9c4f1c'], 2.2, (-14, -12), (14, 12))
            g.curve([(-8, -7), (-2, -10), (5, -9)], 3, '#ffffff', .8)

    if chi in ('vo', 'to', 'keo'):
        with thang(g, 0, held):
            (vo if chi == 'vo' else to if chi == 'to' else vien)()
        return
    contact(g, 0, 0, 142, 8, .42)
    c = '#7d5a3a'
    for x, h, a in ((-66, 178, -5), (64, 146, 6)):                                  # hai thanh đỡ sau lưng giấy
        with g.at(x, -14, rot=a):
            ob(g, R(-9, -h, 18, h, 3), [shade(c, .16), shade(c, -.24)], 2.6, kind='go')
            ob(g, R(-16, -h - 7, 32, 15, 4), ['#c9a04a', '#8a6426'], 2.2)              # kẹp đồng
    ob(g, L([(-132, -16), (132, -16), (112, -52), (-112, -52)]), ['#39463f', '#4c5b52'], 2.6, kind='min', a=.25)      # nỉ xanh mặt giá
    soft(g, O(-60, -30, 60, 7), a=.45, blur=5)
    with g.at(-62, -30, rot=-5):
        to(1.36)
    soft(g, O(64, -30, 58, 6), a=.45, blur=5)
    with g.at(60, -34, rot=7):
        vo(1.24)
    for x, h, a in ((-66, 178, -5), (64, 146, 6)):
        with g.at(x, -14, rot=a):
            ob(g, R(-11, -h - 2, 22, 15, 3), ['#e4c47a', '#9a7430'], 2.2)
    ob(g, R(-142, -18, 284, 18, 2), [shade(c, .16), shade(c, -.24)], 3, kind='go', rot=90, a=.5)
    ob(g, R(-142, -27, 284, 10, 2), [shade(c, .36), shade(c, 0.)], 2.4, kind='go', rot=90)
    if keo:
        with g.at(112, -40, rot=-8):
            vien(.86)


# ================================================================ Belfast 1941
@asset('HC-PRP-104', 'Chồng thư nặc danh phong bì xanh', era='WW2', basis='văn phòng phẩm giá rẻ Anh–Bắc Ireland 1941: phong bì xanh lam, giấy kẻ dòng, tem đỏ dán lệch; phóng 1,8 lần; địa chỉ là vạch, tem trơn', w=286, h=182)
def thu_xanh(g, so_=9, mo=1., chi='ca', uot=0., held=True):
    """so_: số phong bì đã nhận (1..9), xếp bậc thang trong khay gỗ; mo: lá thư kẻ dòng rút ra dựng phía trước (0 còn trong bì). chi='bi': một phong bì cầm tay, gốc ở mép dưới; 'thu': lá thư kẻ dòng;
    uot: 0..1 ướt mưa, mực nhòe, giấy sẫm."""
    c = mix('#6f98c4', '#46688c', .8 * clamp(uot))

    def thu(s=1.):
        with g.at(0, 0, scale=s):
            q = to_giay(g, 78, 104, mix('#f6f0dd', '#c9c5b4', uot), 2.2, .6, 0, 'thư xanh')
            for i in range(9):
                g.line([q(.02, .14 + i * .095), q(.98, .14 + i * .095)], 1.2, '#7ea2c0', .85)
            g.line([q(.15, .02), q(.15, .98)], 1.3, '#c96a5a', .8)
            dong_tay(g, q, 7, 'nắn nót', 1.7 + 1.4 * uot, '#2b3a5c', .9 - .3 * uot, .19, .94, .20, .77)
            g.line([q(0, .5), q(1, .5)], 1.4, '#a59a7c', .7)

    if chi in ('bi', 'thu'):
        with thang(g, 0, held):
            if chi == 'bi':
                phong_bi(g, 96, 62, c, 'truoc', 13, 'một')
            else:
                thu()
        return
    n = int(clamp(so_, 1, 9))
    contact(g, 4, 0, 138, 8, .42)
    w = '#8a6440'
    r = rnd('tem lệch')
    for i in range(9):                                                             # giá bậc thang: bậc sau cao hơn, phong bì đứng trên từng bậc
        k = 8 - i
        x, y = -64 + i * 17, -14 - k * 9.6
        ob(g, R(x - 58, y, 116, -y, 1), [shade(w, .05 - k * .035), shade(w, -.22 - k * .03)], 2, kind='go', rot=90)
        nghieng, tem, sac = r.uniform(-4, 4), r.uniform(-32, 32), r.uniform(-.10, .10)
        if i < n:
            with g.at(x, y, rot=nghieng):
                soft(g, R(-48, -56, 100, 60), a=.30, blur=5)
                phong_bi(g, 100, 64, shade(c, sac), 'truoc', tem, f'bì {i}')
    ob(g, L([(-140, 0), (140, 0), (140, -14), (-140, -14)]), [shade(w, .22), shade(w, -.2)], 2.8, kind='go', rot=90, a=.5)
    if mo > .02:
        with g.at(-88, -10, rot=-7):
            soft(g, R(-30, -82, 66, 84), a=.3, blur=5)
            with g.at(0, 0, alpha=min(1., mo * 2)):
                thu(.80)


@asset('HC-PRP-105', 'Sổ gác phòng không buộc dây', era='WW2', basis='sổ nhật ký trạm gác phòng không (ARP warden) Anh 1939–1945, bìa vải cứng, buộc dây gai, bút chì buộc kèm; phóng 1,3 lần; dòng ghi là vạch', w=190, h=150, held=True)
def so_gac(g, mo=1., xoa=.7, lat=0., held=True):
    """Gốc ở lòng bàn tay đỡ dưới gáy sổ. mo: 1 mở đọc … 0 khép lại, dây gai buộc chéo; xoa: 0..1 số dòng bị gạch và tẩy; lat: 0..1 trang đang lật."""
    bia = '#6b3f34'
    with thang(g, -6, held):
        if mo < .5:
            with g.at(6, 8, rot=-3):
                for i in range(4):
                    ob(g, L([(-46 + i, -4 - i), (50 + i, -4 - i), (50 + i, -112 - i), (-46 + i, -112 - i)]), ['#efe4c6', '#cdbd95'], 1.4)
                p = R(-52, -118, 102, 120, 5)
                ob(g, p, [shade(bia, .24), bia, shade(bia, -.32)], 3, kind='min', a=.4)
                g.rect(-52, -118, 16, 120, shade(bia, -.36), width=2, shade_k=0, r=3)
                ob(g, R(-22, -98, 58, 30, 2), ['#f2e6c8', '#d6c59b'], 2)
                g.line([(-14, -87), (28, -87)], 3, MUC, .85)
                g.line([(-14, -77), (14, -77)], 2.4, MUC, .7)
                for pts in ([(-52, -46), (0, -50), (50, -46)], [(2, -118), (4, -60), (0, 2)]):
                    day(g, pts, 5, '#c9a969')
                nut(g, 3, -49, 1.05, '#c9a969')
            return
        W, H = 82., 104.
        with g.at(4, 6):
            day(g, [(60, -4), (82, 22), (70, 44), (86, 58)], 4, '#c9a969')           # dây buộc buông, bút chì đung đưa
            with g.at(86, 58, rot=12 + 7 * math.sin(g.t * 1.7)):
                ob(g, R(-4, -2, 8, 44, 2), ['#d9a13a', '#a8701e'], 1.8, (-4, 0), (4, 0))
                ob(g, L([(-4, 42), (4, 42), (0, 54)]), ['#e8cfa0', '#b99562'], 1.6)
                g.line([(0, 51), (0, 54)], 2.4, '#26231f')
            ob(g, L([(-W - 6, 7), (W + 6, 7), (W + 3, -H - 6), (-W - 3, -H - 6)]), [shade(bia, .16), shade(bia, -.3)], 3, kind='min')
            for k in (-1, 1):
                for i in (3, 2, 1):
                    ob(g, L([(k * 2, 8 - i), (k * (W + i * 1.2), 2 + i), (k * (W + i * 1.2), -H + i), (k * 2, -H + 5 + i)]), ['#e6dcc0', '#c9bb98'], 1.3)
                tr = skia.Path()
                tr.moveTo(0, 5)
                tr.quadTo(k * W * .3, -6, k * W, 0)
                tr.lineTo(k * W, -H)
                tr.quadTo(k * W * .3, -H - 8, 0, -H + 4)
                tr.close()
                ob(g, tr, ['#fbf4e0', '#d9cca6'] if k > 0 else ['#d9cca6', '#fbf4e0'], 2.2, (0 if k > 0 else -W, 0), (W if k > 0 else 0, 0))
                q = quad((0, -H + 3) if k > 0 else (-W, -H), (W, -H) if k > 0 else (0, -H + 3), (W, 0) if k > 0 else (0, 5), (0, 5) if k > 0 else (-W, 0))
                r = rnd(f'sổ gác{k}')
                with g.clip(tr):
                    for i in range(9):
                        v = .14 + i * .092
                        g.line([q(.05, v + .03), q(.95, v + .03)], 1.1, '#8fa8b4', .7)
                        g.line([q(.08, v), q(.19, v)], 2.4, '#33302c', .9)              # cột giờ
                        e = r.uniform(.6, .92)
                        u = .25
                        while u < e:
                            d = r.uniform(.07, .16)
                            g.line([q(u, v), q(min(e, u + d), v)], 2.1, '#33302c', .82)
                            u += d + .03
                        if r.random() < xoa:                                       # gạch đè, vệt tẩy, viết lại bên trên
                            u0, u1 = .26, r.uniform(.5, .82)
                            fill(g, L([q(u0, v - .035), q(u1, v - .035), q(u1, v + .032), q(u0, v + .032)]), [('#c9bfa8', .75), ('#a39a88', .75)], blur=1.4)
                            for _ in range(3):
                                g.line([q(u0, v + r.uniform(-.03, .03)), q(u1, v + r.uniform(-.03, .03))], 1.9, '#8a2f26', .85)
            soft(g, L([(-9, 9), (9, 9), (9, -H - 4), (-9, -H - 4)]), '#3a2a1c', .3, 5)
            if 0 < lat < 1:
                a = math.pi * ease(lat)
                x, z = math.cos(a) * W, math.sin(a) * H * .45
                tr = skia.Path()
                tr.moveTo(0, 4)
                tr.quadTo(x * .5, -z * .5 - 8, x, -z)
                tr.lineTo(x, -H - z)
                tr.quadTo(x * .5, -H - z * .5 - 8, 0, -H + 4)
                tr.close()
                ob(g, tr, ['#fbf4e0', '#d3c6a2'], 2.2)


@asset('HC-PRP-106', 'Đèn pin che nửa ống kính', era='WW2', basis='đèn pin ống kim loại Anh 1939–1945, quy định che tối: dán giấy che nửa mặt kính và chĩa xuống đất', w=300, h=120, held=True)
def den_pin(g, sang=1., che=.5, goc=14., dai=270., held=True):
    """Gốc ở giữa thân đèn, đèn chĩa về phía trước. sang: 0..1; che: phần mặt kính bị giấy che từ trên xuống; goc: độ chúc xuống đất; dai: chiều dài luồng sáng."""
    with thang(g, goc, held):
        c = '#8f979b'
        if sang > .01:
            keep, g.tint = g.tint, None
            k = sang * (.96 + .04 * math.sin(g.t * 11))
            top = lerp(-17, 15, clamp(che))
            e = lerp(-88, 60, clamp(che))
            fill(g, L([(60, top), (60, 17), (60 + dai, 92), (60 + dai, e)]), [('#fff0c0', .62 * k), ('#ffe6a4', .22 * k), ('#ffe6a4', 0.)], (60, 0), (60 + dai, 0), blur=4)
            g.glow(62, (top + 17) / 2, 54, '#fff1c4', .85 * k)
            g.tint = keep
        ob(g, L([(-60, -11), (28, -11), (28, 11), (-60, 11)]), [shade(c, .36), c, shade(c, -.5)], 2.6, (0, -11), (0, 11))
        for i in range(8):
            g.line([(-46 + i * 7, -9), (-46 + i * 7, 9)], 1.8, shade(c, -.45), .8)
        ob(g, R(-67, -9, 8, 18, 3), [shade(c, .2), shade(c, -.5)], 2.2)
        g.c.drawPath(O(-73, 0, 6, 6), g.stroke_paint(shade(c, -.6), 3))
        ob(g, R(4, -17, 20, 7, 3), ['#c0392b', '#6e1c14'], 2)                          # nút gạt
        ob(g, L([(26, -11), (48, -20), (60, -20), (60, 20), (48, 20), (26, 11)]), [shade(c, .42), c, shade(c, -.5)], 2.6, (0, -20), (0, 20))
        ob(g, O(61, 0, 7, 20), ['#fff4cc', '#ffd676'] if sang > .3 else ['#cfd8da', '#7d8a90'], 2.2)
        if che > .02:                                                              # giấy bồi dán che nửa trên, băng dính
            with g.clip(O(61, 0, 8.5, 21.5)):
                ob(g, R(50, -24, 24, 24 + lerp(-20, 20, clamp(che)), 0), ['#4a3a2a', '#2e241a'], 2)
            ob(g, L([(44, -21), (62, -23), (62, -16), (44, -14)]), ['#d8c79a', '#b09a68'], 1.6)


# ================================================================ Ngày dây phơi 1945
@asset('HC-PRP-107', 'Ga giường trắng nhiều cỡ và một áo sơ mi xanh, kẹp gỗ', era='WW2', basis='dây phơi làng Franken (Đức) tháng 4/1945: cột gỗ chạc, vải lanh trắng, kẹp gỗ hai càng; khăn trải bàn viền ren', w=960, h=410)
def day_phoi(g, gio=.5, ao=1., thao=0., vit=True, uot=0.):
    """Gốc ở đất giữa hai cột. gio: 0 lặng … 1 no như buồm; ao: 1 có áo sơ mi xanh, 0 chỉ còn khoảng trống hình cái áo và chiếc kẹp thứ bốn mươi hai kẹp vào không khí;
    thao: 0..1 thu dần từ trái sang phải; vit: miếng vá hình con vịt."""
    X0, X1, Y = -410., 410., -352.
    dy = lambda x: Y + 26 * (1 - (2 * (x - X0) / (X1 - X0) - 1) ** 2)
    song = lambda x, k: math.sin(g.t * 2.2 - x * .013 + k)

    def cot(x, s):
        contact(g, x, 0, 26, 5, .4)
        timber(g, [(x - s * 16, 2), (x, Y - 8)], 13, 10, c='#8a6a48')
        net(g, [(x, Y + 14), (x - s * 15, Y - 34)], 7, '#8a6a48', 2.6)
        net(g, [(x, Y + 14), (x + s * 15, Y - 32)], 7, '#8a6a48', 2.6)
        day(g, [(x, Y - 4), (x - s * 40, Y + 170), (x - s * 62, 0)], 3.6, '#b09a6c')
        ob(g, L([(x - s * 66, 6), (x - s * 58, 6), (x - s * 60, -16), (x - s * 66, -16)]), ['#8a6a48', '#5a4028'], 2)

    def kep(x, y, rot=0.):
        with g.at(x, y, rot=rot):
            for q in (-1, 1):
                ob(g, L([(q * 1, -13), (q * 6, -13), (q * 5, 12), (q * .6, 12)]), ['#ddb67c', '#a87d47'], 1.6)
            g.line([(-5, -3), (5, -3)], 2.4, '#6c6f72')

    def vai_phoi(x, w, h, c, key, vien=0):
        """Một tấm vải vắt trên dây, mép dưới bay theo gió. Trả về hàm điểm (u, v)."""
        def P(u, v):
            xx = x + (u - .5) * w
            b = gio * v ** 1.3
            return (xx + b * (44 + 15 * song(xx, key)) + 5 * v * song(xx, key + 1.6) * (.3 + gio), dy(xx) + v * h - b * h * (.10 + .05 * song(xx, key + 1)) + 3.4 * math.sin(u * math.pi * 5 + key) * v)
        n = 10
        pts = [P(i / n, 0) for i in range(n + 1)] + [P(1, .5)] + [P(1 - i / n, 1) for i in range(n + 1)] + [P(0, .5)]
        p = L(pts)
        a, b = P(0, .5), P(1, .5)
        k = .08 + .16 * gio
        fill(g, p, [shade(c, .5), shade(c, -k), shade(c, .4), shade(c, -k * .8), shade(c, .45), shade(c, -k)], a, b, [0, .2, .42, .6, .8, 1])
        tex(g, p, 'min', .6, .14)
        with g.clip(p):
            for i in range(1, 6):
                u = i / 6 + .03 * math.sin(key + i)
                nep(g, [P(u, .04), P(u + .02 * song(x, i), .5), P(u - .02, .98)], 3 + 2 * gio, c, -.26, .55)
            g.line([P(0, .93), P(.5, .93), P(1, .93)], 1.6, shade(c, -.3), .7)
            if uot:
                fill(g, p, [('#8fa3b2', .1 * uot), ('#8fa3b2', .45 * uot)])
        g.c.drawPath(p, g.stroke_paint(shade(c, -.58), 2.8))
        if vien:                                                                   # viền ren khăn trải bàn thờ
            for i in range(17):
                xx, yy = P(i / 16, 1.0)
                g.c.drawPath(O(xx, yy + 5, w / 34, 7), g.stroke_paint('#fbf8ee', 3))
                g.c.drawPath(O(xx, yy + 5, w / 34, 7), g.stroke_paint(shade(c, -.5), 1.1))
        m = max(2, int(w / 74))
        for i in range(m):
            xx = P((i + .5) / m if m > 2 else (.08, .92)[i], 0)[0]
            kep(xx, dy(xx) - 1, 4 * song(xx, 2))
        return P

    cot(X0, 1)
    cot(X1, -1)
    g.curve([(X0 + i * (X1 - X0) / 12, dy(X0 + i * (X1 - X0) / 12)) for i in range(13)], 5.4, '#5b4a30')
    g.curve([(X0 + i * (X1 - X0) / 12, dy(X0 + i * (X1 - X0) / 12)) for i in range(13)], 3, '#cbb484')
    do = [(-294, 184, 262, '#f3efe4', 0), (-118, 122, 176, '#ece9e2', 1), (18, 104, 128, '#f6f1e2', 2)]
    for i, (x, w, h, c, v) in enumerate(do):
        if (x - X0) / (X1 - X0) < thao:
            continue
        P = vai_phoi(x, w, h, c, i * 1.7, v == 2)
        if v == 1 and vit:                                                         # miếng vá hình con vịt
            m = P(.52, .58)
            with g.at(*m, rot=6 * song(x, 0) * gio):
                q = S([(-30, -2), (-20, 5), (-8, -4), (0, -10), (2, -24), (12, -31), (22, -25), (32, -21), (22, -16), (21, -4), (22, 10), (10, 20), (-10, 20), (-24, 12)])
                ob(g, q, ['#d8c79e', '#b6a173'], 1.8, kind='min')
                g.c.drawPath(q, g.stroke_paint('#7d5a3a', 1.2))
                g.ellipse(13, -23, 1.8, 1.8, '#4a3423', outline=False, shade_k=0)
    # áo sơ mi xanh, dốc ngược treo vạt như người ta vẫn phơi: kẹp ở vai
    x, c = 150, '#4f7fb0'
    if (x - X0) / (X1 - X0) >= thao:
        yy = dy(x) + 2
        if ao > .5:
            b = gio
            t1, t2 = song(x, 0), song(x, 1.4)
            for s in (-1, 1):                                                      # tay áo đung đưa
                a0 = (x + s * 50, yy + 16)
                a1 = (x + s * 74 + b * 22 + 5 * t1, yy + 76 - b * 10)
                a2 = (x + s * 72 + b * 52 + 10 * t2, yy + 134 - b * 26)
                ob(g, tube([a0, a1, a2], 34, 24), [shade(c, .1 if s > 0 else -.08), shade(c, -.34)], 2.8, kind='min')
                ob(g, tube([(lerp(a1[0], a2[0], .84), lerp(a1[1], a2[1], .84)), a2], 27, 27), [shade(c, .26), shade(c, -.16)], 2.4)
            than = S([(x - 30, yy - 2), (x - 58, yy + 8), (x - 48, yy + 40), (x - 46 + b * 16, yy + 100), (x - 50 + b * 40 + 5 * t1, yy + 166 - b * 12), (x + b * 44 + 6 * t2, yy + 176 - b * 14), (x + 50 + b * 40 + 5 * t2, yy + 164 - b * 16), (x + 46 + b * 16, yy + 100), (x + 48, yy + 40), (x + 58, yy + 8), (x + 30, yy - 2), (x, yy + 8)])
            ob(g, than, [shade(c, .28), c, shade(c, -.30)], 3, (x - 50, 0), (x + 60, 0), kind='min')
            g.curve([(x + 1, yy + 12), (x + 2 + b * 10, yy + 90), (x + b * 42, yy + 172 - b * 12)], 2.2, shade(c, -.5))
            for q in range(4):
                g.ellipse(x + 5 + b * 38 * (q / 4) ** 1.4, yy + 30 + q * 36, 2.6, 2.6, '#f2ecdc', width=1.2, shade_k=0)
            ob(g, L([(x - 26, yy - 4), (x, yy + 12), (x + 26, yy - 4), (x + 30, yy + 14), (x + 8, yy + 26), (x, yy + 14), (x - 8, yy + 26), (x - 30, yy + 14)]), [shade(c, .38), shade(c, .06)], 2.2)
            ob(g, R(x + 16 + b * 6, yy + 48, 24, 28, 2), [shade(c, .2), shade(c, -.1)], 1.8)
            kep(x - 40, yy - 3, 3 * t1)
            kep(x + 40, yy - 3, 3 * t2)
        else:
            kep(x + 40, yy - 3 + 1.4 * song(x, 0), 5 * song(x, 0))
    for i, (x, w, h, c, v) in enumerate([(306, 166, 226, '#efece4', 3)]):
        if (x - X0) / (X1 - X0) >= thao:
            vai_phoi(x, w, h, c, 6.1, False)


@asset('HC-PRP-108', 'Tạp dề đỏ có vệt tròn sẫm màu', era='WW2', basis='khăn, tạp dề may lại từ vải cờ tháo bỏ ở Đức 1945–1946 (hiện vật gia dụng trong bảo tàng địa phương); chỉ còn mảng tròn vải ít phai, không biểu tượng nào', w=250, h=390)
def tap_de(g, gio=.5, chi='treo', held=True):
    """'treo': kẹp trên xà cột phơi chữ T, gốc ở chân cột; 'cam': cầm ở vòng cổ buông xuống, gốc ở vòng cổ. gio: 0..1 độ bay."""
    c = '#b23a2c'

    def ao(b):
        t1, t2 = math.sin(g.t * 2.6), math.sin(g.t * 2.6 + 1.3)
        W = lambda v: b * (v ** 1.4) * (62 + 13 * math.sin(g.t * 2.6 - v * 3))
        for s in (-1, 1):                                                          # dây lưng
            net(g, [(s * 58 + W(.42), 86), (s * 82 + W(.6) + 8 * t1 * b, 104 - 8 * b), (s * 84 + W(.8) + 14 * t2 * b, 150 - 22 * b)], 6, shade(c, .06), 2.4)
        p = S([(-30, 2), (-33, 44), (-60, 84), (-66 + W(.7), 158), (-70 + W(1), 224 - 16 * b + 6 * t1 * b), (-24 + W(1), 236 - 20 * b), (30 + W(1), 226 - 26 * b + 7 * t2 * b), (72 + W(1), 220 - 32 * b), (66 + W(.7), 154 - 8 * b), (60, 84), (33, 44), (30, 2), (0, 7)])
        fill(g, p, [shade(c, .24), c, shade(c, .12), shade(c, -.24), shade(c, .06), shade(c, -.32)], (-66, 60), (80, 74), [0, .22, .45, .62, .8, 1])
        tex(g, p, 'min', .6, .26)
        with g.clip(p):
            fill(g, O(W(.52), 116 - 5 * b, 44, 46), [shade('#8c2018', .02), '#77170f'])      # vải dưới hình tròn cũ không phai nắng nên sẫm hơn
            g.c.drawPath(O(W(.52), 116 - 5 * b, 44, 46), g.stroke_paint('#e0a08c', 1.8, .5))
            dash(g, [(W(.52) + 47 * math.cos(q / 20 * TAU), 116 - 5 * b + 49 * math.sin(q / 20 * TAU)) for q in range(21)], 1.5, 4, 5, '#5d120c', .8)      # vết chỉ cũ
            for u in (-.7, -.3, .2, .62):
                nep(g, [(u * 50, 90), (u * 56 + W(.7), 160), (u * 66 + W(1), 232)], 4, c, -.34, .6)
            g.curve([(-66 + W(.95), 214 - 14 * b), (W(.95), 224 - 18 * b), (70 + W(.95), 210 - 30 * b)], 2, shade(c, -.4), .8)
        g.c.drawPath(p, g.stroke_paint(shade(c, -.68), 3))
        ob(g, S([(-60, 78), (0, 86), (60, 78), (61, 92), (0, 100), (-61, 92)]), [shade(c, .2), shade(c, -.16)], 2.2)
        ob(g, L([(-30, 0), (30, 0), (31, 12), (-31, 12)]), [shade(c, .24), shade(c, -.06)], 2.2)

    if chi == 'cam':
        with thang(g, 0, held):
            net(g, [(-24, 34), (-16, 8), (0, 0), (16, 8), (24, 34)], 5, shade(c, .1), 2.4)
            with g.at(0, 32):
                ao(gio * .5)
        return
    w = '#8a7258'
    contact(g, -74, 0, 34, 6, .42)
    ob(g, S([(-104, 6), (-96, -9), (-74, -14), (-52, -9), (-44, 6)]), ['#8d8474', '#5c5548'], 2.4, kind='dat')
    timber(g, [(-74, 0), (-74, -372)], 17, 15, c=w)
    timber(g, [(-118, -346), (118, -346)], 14, 14, c=w)
    net(g, [(-74, -300), (-30, -342)], 7, w, 2.8, smooth=False)
    for x in (-108, -60, 34, 106):
        g.ellipse(x, -357, 4.4, 4.4, '#8b8f92', width=1.8)
    for x in (12, 64):
        net(g, [(x + (38 - x) * .12, -300), (x, -330), (x, -340)], 4.6, shade(c, .1), 2.2)
    with g.at(38, -306):
        ao(gio)
    for x in (12, 64):
        for q in (-1, 1):
            ob(g, L([(x + q, -351), (x + q * 6, -351), (x + q * 5, -326), (x + q * .6, -326)]), ['#ddb67c', '#a87d47'], 1.6)
        g.line([(x - 5, -341), (x + 5, -341)], 2.4, '#6c6f72')


# ================================================================ Liverpool 1947–1998
@asset('HC-PRP-109', 'Ghế gỗ mặt đệm khâu lại bằng chỉ xanh', era='WW2', basis='ghế ăn tự đóng từ gỗ thùng trà, Liverpool thập niên 1940; mặt đệm vải bố khâu chỉ len xanh; vết khuôn chữ trên gỗ chỉ là vạch', w=250, h=200)
def ghe_dem(g, lat=0., mo=0., moi=0.):
    """Gốc ở sàn giữa bốn chân. lat: 0 đứng … 1 lật ngửa, thấy đáy ghế; mo: 0..1 đường chỉ bị cắt, giấy tờ trào ra; moi: 1 chỉ xanh mới tinh, sáng hơn."""
    w = '#9a7248'
    chi_ = '#3fae6c' if moi > .5 else '#2f8a5a'
    contact(g, 0, 0, 74, 9, .44)

    def chan_ghe(x, y0, y1, sang):
        ob(g, L([(x - 7, y0), (x + 7, y0), (x + 5.6, y1), (x - 5.6, y1)]), [shade(w, .16 if sang else -.24), shade(w, -.2 if sang else -.48)], 2.6, (x - 7, 0), (x + 7, 0), kind='go')

    def giay(cx, cy, k, xuong=1):
        """Giấy tờ, ảnh cưới, gói trà trào khỏi đệm, vãi quanh chân ghế."""
        r = rnd('giấy trong ghế')
        for i in range(int(3 + 15 * k)):
            e = r.random()
            x = cx + r.uniform(-1, 1) * (26 + 88 * k * e)
            y = lerp(cy, -4, e ** .5) if xuong else cy - r.uniform(0, 26)
            with g.at(x, y, rot=r.uniform(-60, 60) if e < .8 else r.uniform(-12, 12)):
                ww, hh = r.uniform(24, 44), r.uniform(16, 30)
                cc = r.choice(('#efe3c4', '#e2cf9f', '#f6efdc', '#d8c79c', '#b9c9d2'))
                ob(g, L([(-ww / 2, 0), (ww / 2, -2), (ww / 2 - 1, -hh), (-ww / 2 + 2, -hh + 1)]), [shade(cc, .16), shade(cc, -.16)], 1.7)
                for j in range(3):
                    g.line([(-ww * .36, -hh * (.28 + j * .22)), (ww * r.uniform(0, .36), -hh * (.28 + j * .22))], 1.5, MUC, .7)
        if k > .5:
            with g.at(cx + 74, -2, rot=-6):                                         # gói trà buộc dây
                ob(g, L([(-19, 0), (19, 0), (17, -28), (-17, -28)]), ['#d9b36a', '#a57a3a'], 2.2)
                ob(g, R(-10, -22, 20, 15, 1), ['#b83a2c', '#7e241a'], 1.4)
                g.line([(0, 0), (0, -28)], 2, '#f0e4c8')
                g.line([(-18, -14), (18, -14)], 2, '#f0e4c8')

    e = ease(clamp(lat))
    if e > .5:                                                                     # lật ngửa: mặt đệm úp sàn, bốn chân chổng lên, đáy vải khâu chỉ xanh
        for x in (-46, 58):
            chan_ghe(x, -40, -128, False)
        ob(g, L([(-104, -4), (-92, -12), (-60, -34), (-72, -26)]), [shade(w, .1), shade(w, -.3)], 2.6, kind='go')
        for q in (0, 1):
            ob(g, tube([(-150 + q * 26, -2 - q * 14), (-104 + q * 26, -8 - q * 14), (-54 + q * 26, -16 - q * 14)], 11, 11), [shade(w, .2), shade(w, -.3)], 2.6, kind='go')
        ob(g, tube([(-142, -4), (-118, -18)], 13, 13), [shade(w, .24), shade(w, -.2)], 2.4)
        ob(g, L([(-68, 0), (62, 0), (88, -36), (-42, -36)]), [shade(w, .24), shade(w, -.06)], 2.8, kind='go', rot=90)
        p = L([(-52, -6), (54, -6), (72, -31), (-34, -31)])
        ob(g, p, ['#c9b48a', '#a28c62'], 2.2, kind='xuoc')
        duong = [(-44, -10), (4, -20), (58, -28)]
        if mo > .02:
            ob(g, S([(-40, -11), (6, -20 - 8 * mo), (52, -27), (8, -17 + 6 * mo)]), ['#4a3420', '#2c1d12'], 1.8)
            giay(8, -24, mo, 1)
        for i in range(9):
            u = i / 8
            if u < mo * .9:
                continue
            x, y = lerp(-44, 58, u), lerp(-10, -28, u)
            g.line([(x - 5, y - 5), (x + 5, y + 4)], 3.4, shade(chi_, -.5))
            g.line([(x - 5, y - 5), (x + 5, y + 4)], 2, chi_)
        for x in (-60, 46):
            chan_ghe(x, -2, -108, True)
        return
    # đứng thẳng, nhìn chếch: lưng ghế bên trái phía sau
    chan_ghe(62, -84, -10, False)
    chan_ghe(-32, -84, -10, False)
    for x in (-32, 62):                                                             # hai trụ lưng, hơi ngả
        ob(g, tube([(x, -84), (x - 3, -140), (x - 9, -192)], 12, 11), [shade(w, .06), shade(w, -.34)], 2.6, kind='go')
    for y, h in ((-190, 22), (-156, 16), (-126, 13)):
        x = (y + 84) * .075
        p = S([(-34 + x, y), (14 + x, y - 5), (64 + x, y), (64 + x, y + h), (14 + x, y + h - 5), (-34 + x, y + h)])
        ob(g, p, [shade(w, .28), shade(w, -.16)], 2.6, kind='go', rot=90, a=.45)
        if h == 22:                                                                # vết khuôn chữ thùng trà còn trên gỗ, chỉ là vạch
            for q in range(5):
                g.line([(-20 + x + q * 16, y + 5), (-20 + x + q * 16, y + 13)], 4, '#4b3826', .55)
    for x0, x1, y in ((-54, 40, -36), (-32, 62, -44)):
        net(g, [(x0, y), (x1, y)], 6, shade(w, -.04), 2.4, smooth=False)
    ob(g, L([(-68, -78), (50, -78), (76, -94), (-40, -94)]), [shade(w, .2), shade(w, 0)], 2.6, kind='go', rot=90)
    ob(g, L([(-68, -78), (50, -78), (50, -64), (-68, -64)]), [shade(w, .10), shade(w, -.26)], 2.8, kind='go', rot=90)
    ob(g, L([(50, -78), (76, -94), (76, -80), (50, -64)]), [shade(w, -.22), shade(w, -.42)], 2.6, kind='go')
    dem = '#b9a074'
    p = S([(-64, -78), (-62, -92), (-38, -106), (18, -108), (70, -104), (74, -94), (52, -80), (-4, -76)])
    ob(g, p, [shade(dem, .28), dem, shade(dem, -.30)], 2.8, kind='xuoc', a=.4)
    if mo > .02:
        ob(g, S([(-50, -86), (0, -92 - 10 * mo), (46, -88), (0, -82 + 3 * mo)]), ['#4a3420', '#2c1d12'], 1.8)
        giay(0, -90, mo, 1)
    for i in range(12):                                                            # đường khâu chỉ xanh chạy ngang mặt đệm
        u = i / 11
        if u < mo * .9:
            continue
        x, y = lerp(-55, 60, u), -86 - 3.4 * math.sin(u * 3.1) - u * 4
        g.line([(x - 4, y - 7), (x + 4, y + 5)], 4.4, shade(chi_, -.55))
        g.line([(x - 4, y - 7), (x + 4, y + 5)], 2.8, chi_)
    g.curve([(60, -92), (72, -84), (68, -72)], 2.4, chi_)                            # đuôi chỉ thừa
    chan_ghe(44, -64, 2, True)
    chan_ghe(-60, -64, 2, True)


@asset('HC-PRP-110', 'Tấm bưu thiếp chữ Hoa', era='WW2', basis='bưu thiếp gửi từ Hồng Kông về Liverpool 1947; chữ viết dọc chỉ là vạch, dấu bưu điện vòng tròn trơn; gói trà giấy buộc dây; phóng 2,2 lần', w=250, h=130)
def buu_thiep(g, chi='ca', mat='chu', sang_=0., held=True):
    """'ca': bưu thiếp dựng tựa gói trà, cạnh chén trà nhỏ. 'the': riêng bưu thiếp, gốc giữa mép dưới; 'tra': riêng gói trà. mat: 'chu' mặt viết, 'anh' mặt tranh bến cảng thuyền buồm;
    sang_: 0..1 các nét chữ rực lên khi được đọc."""
    def the():
        W, H = 118., 76.
        q = to_giay(g, W, H, '#f0dfb6', 2.4, .9, 0, 'bưu thiếp')
        with g.clip(L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])):
            if mat == 'anh':
                p = manh(q, .05, .08, .95, .92)
                fill(g, L(p), ['#f0c58a', '#e9dcb8', '#7fa7ac'], stops=[0, .5, .62])
                g.poly([q(.05, .56), q(.2, .36), q(.36, .5), q(.55, .3), q(.75, .47), q(.95, .38), q(.95, .6), q(.05, .6)], '#6f7f86', outline=False, shade_k=0)
                x, y = q(.42, .74)
                ob(g, S([(x - 22, y - 5), (x + 20, y - 6), (x + 13, y + 4), (x - 15, y + 4)]), ['#7a4a30', '#4a2a1c'], 1.6)
                for dx, h in ((-10, 24), (6, 32)):
                    ob(g, S([(x + dx, y - 5), (x + dx - 2, y - h), (x + dx + 12, y - h * .8), (x + dx + 13, y - 8)]), ['#c8623c', '#8a3a24'], 1.6)
            else:
                cot_chu(g, q, 6, 'bưu thiếp Hoa', 2.4, '#2a2f38', .95, .7, 6, .05, .58, .07, .95)
                if sang_ > .02:
                    keep, g.tint = g.tint, None
                    cot_chu(g, q, 6, 'bưu thiếp Hoa', 2.8, '#ffd98a', sang_, .7, 6, .05, .58, .07, .95)
                    g.glow(*q(.32, .5), 60, '#ffcf80', .5 * sang_)
                    g.tint = keep
                g.line([q(.63, .1), q(.63, .92)], 1.4, '#9a8456', .8)
                for i in range(3):
                    g.line([q(.68, .58 + i * .13), q(.68 + (.26, .22, .14)[i], .58 + i * .13)], 2.2, '#2a2f38', .8)
                x, y = q(.86, .25)
                with g.at(x, y, rot=5):
                    ob(g, R(-9, -12, 18, 23), ['#f4ead2', '#d9c9a4'], 1.2)
                    ob(g, R(-7, -10, 14, 19), ['#c65a3c', '#8c3420'], 1)
                    g.ellipse(0, -1, 4, 5, '#f0c9a0', outline=False, shade_k=0)
                x, y = q(.72, .27)
                g.c.drawPath(O(x, y, 13, 13), g.stroke_paint('#3a3f4a', 1.7, .75))
                g.c.drawPath(O(x, y, 8.6, 8.6), g.stroke_paint('#3a3f4a', 1.2, .7))
                g.line([(x - 8, y), (x + 8, y)], 2.6, '#3a3f4a', .7)

    def tra():
        c = '#c9a05c'
        ob(g, L([(-46, 0), (40, 0), (40, -92), (-46, -92)]), [shade(c, .22), shade(c, -.22)], 2.8, kind='dat', a=.35)
        ob(g, L([(40, 0), (58, -8), (58, -98), (40, -92)]), [shade(c, -.18), shade(c, -.4)], 2.6)
        ob(g, L([(-46, -92), (40, -92), (58, -98), (-26, -100)]), [shade(c, .42), shade(c, .12)], 2.6)
        ob(g, R(-28, -76, 50, 54, 2), ['#c2392b', '#8c251b'], 2)
        g.c.drawPath(R(-23, -71, 40, 44, 1), g.stroke_paint('#e9c46a', 1.8))
        for i, pts in enumerate(([(-12, -62), (8, -62)], [(-2, -66), (-2, -46)], [(-12, -52), (8, -54)], [(-10, -38), (-2, -46), (8, -38)])):
            g.line(pts, 3.2, '#f0d28a')
        day(g, [(-46, -50), (-2, -47), (40, -50), (58, -56)], 3.4, '#e6dcc0', xoan=False)
        day(g, [(-4, 0), (-4, -46), (-3, -92), (14, -99)], 3.4, '#e6dcc0', xoan=False)
        nut(g, -3, -49, .9, '#e6dcc0')

    if chi in ('the', 'tra'):
        with thang(g, 0, held):
            the() if chi == 'the' else tra()
        return
    contact(g, 0, 0, 118, 8, .42)
    with g.at(-34, 0):
        tra()
    soft(g, L([(-40, -4), (72, 2), (84, -70), (-22, -74)]), a=.4, blur=6)
    with g.at(30, 2, rot=-7):
        the()
    contact(g, -100, 2, 24, 5, .4)
    bat_tron(g, -98, 2, 23, 30, '#e8ebe6', ('#c98a3a', '#8a5420'), .8, kind='min', a=.2)
    g.curve([(-114, -16), (-102, -10), (-86, -14)], 2.2, '#4a6f9a', .9)


@asset('HC-PRP-111', 'Giấy đăng ký ngoại kiều của mẹ', era='WW2', basis='Certificate of Registration theo Aliens Order 1920 của Anh: sổ bìa cứng gấp nhiều tấm (màu bìa xám là chọn của tranh, hiện vật còn giữ có bìa xanh lục và đen), có ảnh chân dung, dấu tròn, dấu ngón tay; chữ là vạch, không quốc huy; phóng 2 lần', w=230, h=140, held=True)
def so_ngoai_kieu(g, mo=1., dau=1., held=True):
    """Gốc ở lòng bàn tay dưới gáy sổ. mo: 0 gập … 1 xòe ba tấm như đàn phong cầm; dau: 0..1 con dấu úp lên tên."""
    c = '#b8b09a'
    W, H = 64., 104.
    with thang(g, -4, held):
        with g.at(2, 8):
            e = ease(clamp(mo))
            if e < .06:
                for i in range(4):
                    ob(g, R(-W / 2 + i, -H - i, W, H, 3), [shade(c, .1), shade(c, -.2)], 1.4)
                ob(g, R(-W / 2, -H, W, H, 3), [shade(c, .14), c, shade(c, -.26)], 2.8, kind='min', a=.35)
                g.c.drawPath(R(-W / 2 + 7, -H + 8, W - 14, H - 16, 2), g.stroke_paint('#4b463c', 1.8, .8))
                for i, (u, w) in enumerate(((.24, 34), (.33, 24), (.62, 30), (.72, 38), (.82, 20))):
                    g.line([(-w / 2, -H * (1 - u)), (w / 2, -H * (1 - u))], 3 if i < 2 else 2, '#3a362e', .9)
                return
            d = 15 * e                                                              # nếp gấp phong cầm: mép giữa thấp hơn, tấm nghiêng luân phiên
            Xs = [-W * 1.5 * e - W * .5 * (1 - e), -W / 2, W / 2, W * 1.5 * e + W * .5 * (1 - e)]
            Ys = [-d, 0, -d, 0]
            for i in range(3):
                q = quad((Xs[i], Ys[i] - H), (Xs[i + 1], Ys[i + 1] - H), (Xs[i + 1], Ys[i + 1]), (Xs[i], Ys[i]))
                cc = shade('#e6dcc2', (.14, -.12, .1)[i])
                ob(g, L([(Xs[i] - 1, Ys[i] - H - 3), (Xs[i + 1] + 1, Ys[i + 1] - H - 3), (Xs[i + 1] + 1, Ys[i + 1] + 3), (Xs[i] - 1, Ys[i] + 3)]), [shade(c, -.1), shade(c, -.34)], 2.2)
                ob(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [shade(cc, .1), shade(cc, -.12)], 2.2, kind='min', a=.2)
                if i == 0:                                                         # ảnh mẹ
                    p = L(manh(q, .14, .08, .86, .66))
                    ob(g, p, ['#cfc6b4', '#8f8778'], 2)
                    with g.clip(p):
                        x, y = q(.5, .37)
                        ob(g, S([(x - 24, y + 34), (x - 19, y + 17), (x, y + 12), (x + 19, y + 17), (x + 24, y + 34)]), ['#6b6458', '#4a443a'], 1.6)      # áo choàng cổ bẻ
                        ob(g, S([(x - 15, y + 8), (x - 17, y - 10), (x - 6, y - 21), (x + 9, y - 20), (x + 17, y - 6), (x + 14, y + 9)]), ['#4d4439', '#2f2821'], 1.6)      # tóc uốn thập niên 1940
                        ob(g, O(x, y, 11, 13.5), ['#efe6d4', '#c6baa2'], 1.6)
                        ob(g, S([(x - 12, y - 7), (x - 8, y - 16), (x + 6, y - 17), (x + 13, y - 6), (x + 2, y - 10)]), ['#4d4439', '#3a3128'], 1.2)
                        for s in (-1, 1):
                            g.line([(x + s * 4.2, y - 1), (x + s * 4.2, y + 1)], 2.4, '#2b241c')
                        g.curve([(x - 3.6, y + 7), (x, y + 8.4), (x + 3.6, y + 7)], 1.6, '#6b4038')
                    x, y = q(.80, .64)                                              # dấu tròn đè góc ảnh, trơn
                    g.c.drawPath(O(x, y, 11, 11), g.stroke_paint('#4a4f8a', 1.8, .85))
                    g.c.drawPath(O(x, y, 7, 7), g.stroke_paint('#4a4f8a', 1.2, .8))
                    for v, u in ((.76, .84), (.85, .66), (.93, .74)):
                        g.line([q(.14, v), q(u, v)], 2, '#3a362e', .8)
                elif i == 1:
                    for v in range(8):
                        g.line([q(.1, .12 + v * .105), q(.36, .12 + v * .105)], 2, '#3a362e', .8)
                        g.line([q(.42, .145 + v * .105), q(.92, .145 + v * .105)], 1, '#7d7462', .8)
                    dong_tay(g, q, 5, 'khai ngoại kiều', 1.6, '#28324a', .9, .42, .92, .12, .54)
                    if dau > .02:                                                  # dấu đóng ngang qua tên: khung trống
                        x, y = q(.58, .21)
                        with g.at(x, y, rot=-13, alpha=clamp(dau)):
                            g.c.drawPath(R(-24, -9, 48, 18, 2), g.stroke_paint('#a8322a', 2.4))
                            g.line([(-17, 0), (17, 0)], 4, '#a8322a')
                else:
                    for j, (u, v) in enumerate(((.3, .2), (.7, .27), (.36, .5), (.72, .6))):
                        x, y = q(u, v)
                        cc = ('#4a4f8a', '#a8322a', '#3f6b4f', '#4a4f8a')[j]
                        with g.at(x, y, rot=(-12, 9, 14, -6)[j]):
                            g.c.drawPath(O(0, 0, 11, 11) if j % 2 == 0 else R(-13, -8, 26, 16, 2), g.stroke_paint(cc, 1.8, .8))
                            g.line([(-7, 0), (7, 0)], 2.6, cc, .75)
                    x, y = q(.5, .85)
                    for k in range(4):
                        g.c.drawPath(O(x, y, 3 + k * 2.4, 4 + k * 2.7, 14), g.stroke_paint('#2f3550', 1.3, .85))


# ================================================================ Rừng cao su Amazon 1943–1946
@asset('HC-PRP-112', 'Tờ báo ngả vàng cầm ngược', era='WW2', basis='báo khổ lớn Brasil giữa thập niên 1940: cột chữ, ảnh in lưới; ngày in theo kịch bản (8 tháng Năm 1945), người trong ảnh hư cấu; mọi dòng khác là vạch', w=190, h=164, held=True)
def bao_nguoc(g, xoay=180., rach=.6, bay_=1., held=True):
    """Gốc ở giữa mép dưới, chỗ hai tay cầm. xoay: 180 cầm ngược … 0 cầm xuôi (đổi dần để cả tờ quay quanh tâm); rach: độ sờn; bay_: mép giấy rung khi cầm."""
    W, H = 176., 122.
    with thang(g, 1.2 * math.sin(g.t * 1.5) * bay_, held):
        with g.at(0, 6 - H / 2, rot=xoay):
            r = rnd('báo cũ')
            c = '#dcc284'

            def nua(k):
                """Mép ngoài của nửa tờ: k=-1 trang sau, 1 trang nhất; góc trang sau rách và quăn."""
                x = lambda u: k * W / 2 * u
                a = [(0, -H / 2)] + [(x(i / 5), -H / 2 + r.uniform(-3, 3) * rach) for i in range(1, 6)]
                a += [(x(1) + r.uniform(-3, 2) * rach, -H / 2 + H * i / 5) for i in range(1, 5)]
                if k < 0:
                    a += [(x(1), H * .26), (x(.90), H * .30), (x(.84), H * .22 + 14 * (1 - rach)), (x(.74), H * .43), (x(.62), H / 2)]
                else:
                    a += [(x(1), H / 2), (x(.7), H / 2 + 3 * rach)]
                a += [(x(i / 5), H / 2 + r.uniform(-3, 3) * rach) for i in (2, 1)] + [(0, H / 2)]
                return L(a)
            v_ = 1.5 * math.sin(g.t * 1.9) * bay_
            goc_ = {-1: math.tan(math.radians(9 + v_)), 1: math.tan(math.radians(-13 + v_))}
            muc = '#3d3426'
            for k_ in (-1, 1):
              g.c.save()
              g.c.skew(0, goc_[k_])
              g.c.scale(.96, 1)
              p = nua(k_)
              fill(g, p, [shade(c, -.22), shade(c, .28), shade(c, .10), shade(c, -.10)], (0, 0), (k_ * W / 2, 0), [0, .10, .55, 1])
              tex(g, p, 'dat', .5, .3)
              with g.clip(p):
                if k_ < 0:
                    q = quad((-W / 2, -H / 2), (0, -H / 2), (0, H / 2), (-W / 2, H / 2))                 # trang sau, bên trái
                    for k in range(3):
                        u0 = .08 + k * .295
                        g.line([q(u0, .09), q(u0 + .22, .09)], 4.6, muc, .85)
                        dong_chu(g, q, 13, f'cột sau{k}', 1.7, muc, .7, u0, u0 + .25, .16, .94, dut=False)
                else:
                    q = quad((0, -H / 2), (W / 2, -H / 2), (W / 2, H / 2), (0, H / 2))                    # trang nhất
                    for u, w in ((.08, .13), (.27, .07), (.40, .17), (.63, .09), (.78, .13)):      # tên báo: khối đậm
                        g.line([q(u, .085), q(u + w, .085)], 8.5, muc, .95, cap='butt')
                    g.line([q(.06, .155), q(.95, .155)], 1.4, muc, .8)
                    x, y = q(.5, .215)
                    g.text('8 tháng Năm 1945', x, y, 9.6, muc, 1., 'Regular', 'center')
                    g.line([q(.06, .245), q(.95, .245)], 1.4, muc, .8)
                    a = L(manh(q, .08, .275, .92, .70))                                 # ảnh: người đàn ông đội mũ cười, máy bay, đám đông
                    fill(g, a, ['#cdb98a', '#a08d62'])
                    with g.clip(a):
                        x, y = q(.5, .53)
                        for i in range(12):
                            xx, yy = q(.07 + i * .078, .68)
                            g.ellipse(xx, yy + (i % 3) * 2, 4.4, 5.4, '#6b5c40', outline=False, shade_k=0)
                        with g.at(*q(.77, .36), rot=-12):
                            g.poly([(-13, 1), (-9, -2), (9, -2), (14, 0), (9, 2)], '#4b402c', outline=False, shade_k=0)
                            g.poly([(-2, 0), (4, -12), (7, -12), (4, 0), (7, 9), (3, 9)], '#4b402c', outline=False, shade_k=0)
                        g.poly([(x - 22, y + 24), (x - 15, y + 10), (x + 15, y + 10), (x + 22, y + 24)], '#4b402c', outline=False, smooth=True, shade_k=0)
                        g.ellipse(x, y, 11, 12.5, '#eadcb4', outline='#3d3426', width=1.6, shade_k=0)
                        g.poly([(x - 18, y - 6), (x - 10, y - 9), (x - 9, y - 19), (x + 9, y - 19), (x + 10, y - 9), (x + 18, y - 6), (x, y - 4)], '#4b402c', outline=False, shade_k=0)
                        for s in (-1, 1):
                            g.curve([(x + s * 6.4, y - .6), (x + s * 4.2, y - 2.6), (x + s * 2, y - .6)], 1.7, '#3d3426')
                        g.curve([(x - 6, y + 4), (x, y + 8.6), (x + 6, y + 4)], 2, '#3d3426')
                    g.c.drawPath(a, g.stroke_paint(muc, 1.6))
                    for k in range(3):
                        u0 = .08 + k * .295
                        dong_chu(g, q, 5, f'cột nhất{k}', 1.7, muc, .7, u0, u0 + .25, .755, .94, dut=False)
                for v in (-.02, .02):                                             # nếp gấp ngang và dọc
                    g.line([(-W / 2, v * H), (W / 2, v * H)], 1.5, '#8d7440' if v < 0 else '#f1dfae', .7)
                g.line([(0, -H / 2), (0, H / 2)], 2, '#8d7440', .8)
                for x, y, s in ((-58, 38, 15), (66, -44, 12), (-30, -50, 9)):      # ố
                    soft(g, O(x, y, s, s * .8), '#8a5a24', .3, 4)
              g.c.drawPath(p, g.stroke_paint('#5b4726', 2.6))
              g.c.restore()


@asset('HC-PRP-113', 'Sổ nợ khổ lớn, cân tạ, quả cầu cao su đen', era='WW2', basis='kho hàng barracão ở rừng cao su Amazon 1942–1946: cầu mủ hun khói 30–40 kg, cân bàn đòn ngang, sổ ghi nợ; sổ phóng to như cánh cửa theo kịch bản; chữ là vạch, chữ ký là dấu ngón cái', w=500, h=262)
def so_no_can(g, chi='ca', mo=1., cau=1, xep=3, nghieng=.4, lat=0., lan=0.):
    """'ca': cân bàn có quả cầu, sổ mở dựng cạnh, cầu xếp phía trước. chi='so','can','cau': từng món, gốc giữa đáy ('cau' xoay theo quãng lăn lan).
    mo: 0 khép … 1 mở như cánh cửa; lat: trang đang lật; cau: 0/1 cầu trên bàn cân; nghieng: −1..1 đòn cân; xep: số cầu xếp dưới đất (0..3)."""
    def qua(x, y, r, a=0.):
        contact(g, x, y, r * .8, 5, .4)
        with g.at(x, y - r * .94):
            c = '#39332f'
            p = S([(r * (1 + .035 * math.sin(i * 2.4)) * math.cos(i / 14 * TAU), r * .94 * (1 + .03 * math.cos(i * 1.7)) * math.sin(i / 14 * TAU)) for i in range(14)])
            fill(g, p, [shade(c, .42), shade(c, .08), shade(c, -.5)], (-r * .7, -r), (r * .7, r))
            tex(g, p, 'dat', .5, .55)
            with g.clip(p), g.at(rot=math.degrees(a)):                             # các lớp mủ hun khói quấn chồng
                for i in range(7):
                    q = -r * .9 + i * r * .3
                    g.curve([(-r, q + 6), (0, q - 7 + (i % 3) * 5), (r, q + 7)], 2.4, '#6c5f52' if i % 2 else '#171311', .7)
                g.ellipse(r * .1, r * .05, r * .13, r * .11, '#120f0d', outline=False, shade_k=0)      # lỗ que quay
                g.ellipse(r * .1, r * .05, r * .19, r * .16, None or '#6c5f52', outline=False, shade_k=0, alpha=.3)
            g.curve([(-r * .62, -r * .34), (-r * .36, -r * .64), (0, -r * .74)], r * .12, '#cfc2ae', .5)
            g.c.drawPath(p, g.stroke_paint('#0f0c0b', 3))

    def can(x):
        with g.at(x, 0):
            go, sat = '#8a5f38', '#4e5256'
            contact(g, 0, 0, 92, 8, .42)
            for q in (-58, 52):
                banh_lop(g, q, -9, 10, 0, sat, 6, 'dia', lop='#33363a', w=2)
            ob(g, L([(-84, -12), (72, -12), (72, -32), (-84, -32)]), [shade(go, .16), shade(go, -.24)], 2.8, kind='go', rot=90)
            ob(g, L([(-84, -32), (72, -32), (58, -44), (-68, -44)]), [shade(sat, .5), shade(sat, .16)], 2.6, kind='xuoc')
            for q in (-50, -20, 12, 40):
                g.line([(q, -42), (q - 3, -33)], 2, shade(sat, -.4), .8)
            ob(g, L([(52, -40), (74, -40), (70, -206), (56, -206)]), [shade(go, .22), shade(go, -.26)], 2.8, (52, 0), (74, 0), kind='go', a=.5)
            ob(g, R(46, -214, 34, 12, 3), [shade(sat, .3), shade(sat, -.3)], 2.4)
            with g.at(63, -196, rot=9 * clamp(nghieng, -1, 1) + .8 * math.sin(g.t * 2.3)):       # đòn cân khắc vạch, quả đối trọng
                ob(g, L([(-124, -5), (24, -7), (24, 7), (-124, 5)]), ['#e4c47a', '#8f6a2c'], 2.4)
                for i in range(13):
                    g.line([(-114 + i * 8.6, -3), (-114 + i * 8.6, 3 if i % 4 else 5)], 1.4, '#4a3516')
                ob(g, R(-66, -11, 17, 22, 3), [shade(sat, .4), shade(sat, -.3)], 2.2)
                net(g, [(-118, 3), (-118, 26)], 3, sat, 2)
                ob(g, L([(-128, 26), (-108, 26), (-104, 52), (-132, 52)]), [shade(sat, .3), sat, shade(sat, -.4)], 2.4, (-132, 0), (-104, 0))
                ob(g, O(16, 0, 9, 9), ['#e4c47a', '#8f6a2c'], 2)
            if cau:
                qua(-14, -38, 40)

    def so_lon(x):
        """Sổ dựng mở, cao ngang ngực."""
        bia = '#5a2f24'
        W, H = 104., 214.
        e = ease(clamp(mo))
        with g.at(x - W / 2 * (1 - e), 0):
            contact(g, W / 2 * (1 - e), 0, W * (.6 + .5 * e), 8, .42)
            for k in (-1, 1):
                w = W * (e if k < 0 else 1.)
                if w < 8:
                    continue
                d = 16 * k * 0 - 13 * e                                          # mép ngoài xoay về phía sau như cánh cửa
                q = quad((0, -H), (k * w, -H - d * .2 + 9 * e), (k * w, d), (0, 0))
                ob(g, L([q(0, 0), q(1.05, -.012), q(1.05, 1.012), q(0, 1)]), [shade(bia, .16), shade(bia, -.32)], 3, kind='min')
                if e < .1:                                                       # khép: bìa da có đai góc
                    g.c.drawPath(L([q(.1, .05), q(.92, .05), q(.92, .95), q(.1, .95)]), g.stroke_paint('#c99b4a', 2.4))
                    for u, v in ((.86, .07), (.86, .93)):
                        ob(g, O(*q(u, v), 9, 9), ['#e4c47a', '#8f6a2c'], 2)
                    ob(g, L([q(.28, .24), q(.74, .24), q(.74, .38), q(.28, .38)]), ['#e9d6a6', '#c6ab72'], 2)
                    for v in (.285, .335):
                        g.line([q(.34, v), q(.68, v)], 3, MUC)
                    continue
                for i in (3, 2, 1):
                    ob(g, L([q(0, .015), q(.97 + i * .013, .014), q(.97 + i * .013, .986), q(0, .985)]), ['#dccda4', '#bda878'], 1.3)
                tr = L([q(0, .02), q(.96, .02), q(.96, .98), q(0, .98)])
                ob(g, tr, ['#efe0b8', '#d7c391'] if k > 0 else ['#d7c391', '#efe0b8'], 2.2, (0 if k > 0 else -w, 0), (w if k > 0 else 0, 0))
                r = rnd(f'nợ{k}')
                for u in (.62, .80):
                    g.line([q(u, .05), q(u, .95)], 1.6, '#a8322a', .7)
                for i in range(13):
                    v = .09 + i * .066
                    g.line([q(.05, v + .024), q(.93, v + .024)], 1.2, '#94835a', .7)
                    u, m = .09, r.uniform(.4, .57)
                    while u < m:
                        z = min(m, u + r.uniform(.07, .16))
                        g.line([q(u, v), q(z, v)], 3.2, MUC, .85)
                        u = z + .035
                    g.line([q(.66, v), q(.75, v)], 3.2, '#a8322a', .8)
                    if i % 2 == (k > 0):                                         # chữ ký bằng ngón cái
                        xx, yy = q(.87, v)
                        for z in range(3):
                            g.c.drawPath(O(xx, yy, 1.8 + z * 2.1, 2.4 + z * 2.5, 12 * k), g.stroke_paint('#3f3a63', 1.3, .9))
                    else:
                        g.line([q(.83, v), q(.92, v)], 3, MUC, .8)
            if e >= .1:
                soft(g, L([(-9, 0), (9, 0), (9, -H), (-9, -H)]), '#2a1a10', .4, 5)
            if 0 < lat < 1:
                a = math.pi * ease(lat)
                xx, zz = W * .96 * math.cos(a), 22 * math.sin(a)
                ob(g, L([(0, -H + 4), (xx, -H + 4 + zz * .5), (xx, zz * .5 - 4), (0, -4)]), ['#f3e6c2', '#cdb884'], 2.4)

    if chi == 'cau':
        qua(0, 0, 40, lan / 40)
    elif chi == 'can':
        can(6)
    elif chi == 'so':
        so_lon(0)
    else:
        so_lon(134)
        can(-138)
        for i, (x, y, r) in enumerate(((-22, 4, 35), (44, 8, 37), (12, -48, 33))[:int(clamp(xep, 0, 3))]):
            qua(x, y, r, i * 1.1)


# ================================================================ Làng Mây Trong
@asset('HC-PRP-114', 'Tờ bản đồ có vết tẩy tròn', era='WW3', basis='hư cấu; bản đồ địa hình vẽ chì có đường đồng mức, bàn soi nghiêng của phòng bản đồ; ký hiệu và tên chỉ là vạch', w=360, h=270)
def ban_do(g, tay=1., tra_=1., den_=.5, chi_=0., chi='ban', held=True):
    """tay: 0..1 vùng tròn bị tẩy (làng, suối, đường biến mất); tra_: vòng ố chén trà đè lên; den_: đèn soi dưới giấy, chỗ tẩy mỏng sáng hẳn; chi_: 0..1 tô chì nhẹ làm vết hằn hiện lại: đường mòn, suối, chấm làng.
    chi='ban': trên bàn soi nghiêng, gốc giữa chân bàn; 'to': riêng tờ bản đồ cầm tay."""
    W, H = 300., 196.

    def to(q):
        P = lambda u, v: q(u, v)
        c = '#ece2c4'
        g.c.save()
        p = L([P(0, 0), P(1, 0), P(1, 1), P(0, 1)])
        ob(g, p, [shade(c, .16), shade(c, -.06)], 2.4, kind='dat', a=.14)
        g.c.clipPath(p, skia.ClipOp.kIntersect, True)
        fill(g, S([P(u, v) for u, v in ((-.1, .7), (.12, .6), (.3, .74), (.5, .84), (.62, 1.1), (-.1, 1.1))]), [('#a9c0a0', .55), ('#a9c0a0', .55)])
        fill(g, S([P(u, v) for u, v in ((.78, -.1), (.84, .22), (1.1, .3), (1.1, -.1))]), [('#a9c0a0', .5), ('#a9c0a0', .5)])
        for (cx, cy), n, s, e in (((.20, .26), 6, .036, 1.2), ((.83, .66), 6, .034, .9), ((.55, .42), 5, .046, 1.35), ((.42, 1.02), 5, .04, 1.)):      # đường đồng mức
            for i in range(n):
                k = (i + 1) * s
                pts = [P(cx + k * e * (1 + .2 * math.sin(3 * a + cx * 9)) * math.cos(a), cy + k * 1.45 * (1 + .17 * math.cos(2 * a + cy * 7)) * math.sin(a)) for a in (j / 14 * TAU for j in range(14))]
                g.c.drawPath(S(pts), g.stroke_paint('#a5794a', 2.2 if i % 3 == 2 else 1.3, .8))
        song_ = [(-.02, .46), (.12, .50), (.26, .44), (.36, .56), (.52, .64), (.66, .58), (.72, .80), (.84, .92), (1.02, .9)]
        g.curve([P(*z) for z in song_], 6.4, '#7fa9b8')
        g.curve([P(*z) for z in song_], 3, '#a9cbd4')
        dash(g, [P(u, v) for u, v in ((.02, .12), (.2, .08), (.38, .16), (.60, .10), (.76, .30), (.98, .46))], 2.6, 9, 5, '#a8423a', .9, smooth=True)
        for u, v in ((.10, .8), (.33, .90), (.90, .20), (.72, .16), (.93, .78)):      # các làng khác
            x, y = P(u, v)
            g.ellipse(x, y, 3.6, 3.6, '#3a332a', outline=False, shade_k=0)
            g.line([(x + 8, y - 3), (x + 24, y - 3)], 2.4, '#3a332a', .85)
        for i in range(1, 6):
            g.line([P(i / 6, 0), P(i / 6, 1)], .9, '#7d8f96', .4)
        for i in range(1, 4):
            g.line([P(0, i / 4), P(1, i / 4)], .9, '#7d8f96', .4)
        # vùng Mây Trong
        cu, cv = .55, .42
        x, y = P(cu, cv)
        rr = 33.

        def lang_(c1, w, a):
            g.curve([P(.42, .24), P(.49, .33), P(.53, .40), (x, y)], w, c1, a)
            g.curve([(x + 2, y + 2), P(.60, .50), P(.62, .59)], w * 1.3, c1 if chi_ else '#7fa9b8', a)
            g.ellipse(x, y, 4.4, 4.4, c1, outline=False, shade_k=0, alpha=a)
            for s, d in ((-1, 0), (1, 5)):
                g.poly([(x + s * 14 - 5, y - 9 + d), (x + s * 14, y - 15 + d), (x + s * 14 + 5, y - 9 + d)], c1, outline=False, shade_k=0, alpha=a)
        if tay < .98:
            lang_('#3a332a', 2.4, 1 - tay)
        if tay > .02:
            fill(g, O(x, y, rr, rr * .96, 8), [('#f8f3e2', .97 * tay), ('#f1e8cf', .97 * tay)], blur=2.2)
            r = rnd('sợi tẩy')
            for _ in range(20):
                a, d = r.uniform(0, TAU), rr * math.sqrt(r.random()) * .9
                xx, yy = x + d * math.cos(a), y + d * math.sin(a)
                g.line([(xx, yy), (xx + r.uniform(-9, 9), yy + r.uniform(-3, 3))], 1.2, '#cbbd98', .6 * tay)
        if den_ > .02:
            keep, g.tint = g.tint, None
            fill(g, O(x, y, rr * .92, rr * .88), [('#fffbe6', .9 * den_ * tay), ('#fff2c4', .9 * den_ * tay)], blur=5)
            g.glow(x, y, rr * 2.3, '#ffe6a4', .75 * den_ * (.35 + .65 * tay))
            g.tint = keep
        if chi_ > .02:
            with g.clip(O(x, y, rr * 1.08, rr * 1.04)):
                r = rnd('tô chì')
                n = int(70 * chi_)
                for i in range(n):
                    u = i / 70
                    xx = x - rr * 1.1 + u * rr * 2.3
                    g.line([(xx - 16, y + rr), (xx + 16 + r.uniform(-3, 3), y - rr)], 2.6, '#6b6f78', .42)
            with g.clip(R(x - rr - 20, y - 60, 2 * rr * 1.2 * chi_ + 18, 120)):
                lang_('#fbf7ea', 2.8, chi_)
        if tra_ > .02:
            with g.at(x + 5, y + 2):
                g.c.drawPath(O(0, 0, rr * 1.16, rr * 1.12), g.stroke_paint('#8a5a2c', 5.4, .55 * tra_))
                g.c.drawPath(O(0, 0, rr * 1.22, rr * 1.18), g.stroke_paint('#6d431c', 1.6, .8 * tra_))
                g.ellipse(rr * 1.05, rr * .72, 4, 3.4, '#8a5a2c', outline=False, shade_k=0, alpha=.6 * tra_)
        for v in (.5,):
            g.line([P(.5, 0), P(.5, 1)], 1.6, '#b7a67c', .7)
        ob(g, L(manh(P, .03, .80, .20, .95)), ['#f7f0da', '#e2d6b2'], 1.5)
        for i in range(3):
            g.line([P(.05, .835 + i * .04), P(.09, .835 + i * .04)], 2.6, ('#a8423a', '#7fa9b8', '#a5794a')[i])
            g.line([P(.105, .835 + i * .04), P(.175, .835 + i * .04)], 1.6, '#3a332a', .8)
        g.c.restore()

    if chi == 'to':
        with thang(g, 1.4 * math.sin(g.t * 1.1), held):
            to(quad((-108, -146), (108, -146), (108, 0), (-108, 0)))
        return
    k = '#5f6e72'
    contact(g, 0, 0, 160, 9, .44)
    for s in (-1, 1):                                                              # chân bàn chữ A
        for a, b in ((s * 104, s * 146), (s * 104, s * 76)):
            ob(g, tube([(a, -84), ((a + b) / 2, -42), (b, 0)], 11, 9), [shade(k, .18), shade(k, -.34)], 2.6)
    ob(g, tube([(-112, -34), (0, -34), (112, -34)], 8, 8), [shade(k, .1), shade(k, -.3)], 2.2)
    ob(g, L([(-168, -56), (168, -56), (150, -252), (-150, -252)]), [shade(k, .06), shade(k, .24)], 3.2, kind='xuoc', a=.3)
    q = quad((-140, -243), (140, -243), (155, -72), (-155, -72))
    if den_ > .02:
        keep, g.tint = g.tint, None
        g.glow(0, -158, 236, '#ffe7ac', .30 * den_)
        g.tint = keep
    fill(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [mix('#c9d0cc', '#fff3cf', clamp(den_)), mix('#aeb8b6', '#ffe9b0', clamp(den_))])
    g.c.drawPath(L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), g.stroke_paint('#26302f', 2.4))
    to(lambda u, v: q(.045 + .91 * u, .05 + .87 * v))
    ob(g, R(-172, -66, 344, 15, 4), [shade(k, .4), shade(k, -.1)], 2.8)              # gờ đỡ
    ob(g, R(56, -78, 30, 13, 3), ['#f2f0ea', '#c8b8b4'], 2)                         # cục tẩy và bút chì
    ob(g, R(56, -78, 11, 13, 3), ['#6f9ab0', '#476e84'], 1.6)
    ob(g, L([(100, -72), (150, -76), (150, -70), (100, -66)]), ['#d9a13a', '#9c6a1e'], 1.8)
    ob(g, L([(100, -72), (100, -66), (88, -68)]), ['#e8cfa0', '#b99562'], 1.4)
    r = rnd('vụn tẩy')
    if tay > .3:
        for _ in range(16):
            g.ellipse(r.uniform(-40, 60), -67 - r.random() * 3, r.uniform(1.6, 3), 1.4, '#e6ddcf', outline=False, shade_k=0)


@asset('HC-PRP-115', 'Thùng hàng có dù rơi', era='WW3', basis='hư cấu; dù hàng vải trắng nhiều múi và thùng gỗ nẹp đai; chữ và dấu trên thùng là vạch, không phù hiệu', w=470, h=640)
def du_hang(g, the='roi', cao=0., gio=.4, mo=0., chon=0.):
    """the='roi': dù căng, thùng treo dưới, gốc ở mặt đất ngay dưới thùng, cao: thùng còn cách đất bao nhiêu; 'mit': dù trắng mắc trên cây mít, thùng treo lủng lẳng, gốc ở gốc cây;
    'dat': thùng đã chạm đất, dù xẹp phủ bên. mo: 0..1 nắp thùng bật; chon: 0..1 đất lấp dần lên thùng ('dat')."""
    v = '#eceae2'
    lac = (4 * math.sin(g.t * 1.1) + 1.5 * math.sin(g.t * 2.3)) * gio * 1.6

    def ddu(pts, w=5.):
        """Dây dù: lõi vải sáng, viền tối, đủ dày để thấy từ xa."""
        g.curve(pts, w + 3.4, '#3d372c')
        g.curve(pts, w, '#f6ecd0')

    def moc(x, y):
        """Khoen nối dây với đai thùng."""
        ob(g, O(x, y, 7, 7), ['#e6c06a', '#a97f35'], 2.4)

    def thung(x, y, rot=0.):
        with g.at(x, y, rot=rot):
            c = '#a98352'
            A = hop(g, -56, 0, 104, 82, 26, 20, c, 2.8, kind='go')
            F = A[0]
            for i in (1, 2):
                g.line([F(0, i / 3), F(1, i / 3)], 2.2, shade(c, -.5), .8)
            for u in (.06, .94):
                g.line([F(u, 0), F(u, 1)], 12, shade(c, -.5))
                g.line([F(u, .01), F(u, .99)], 8.4, shade(c, .2))
            for u in (.30, .70):                                                   # đai vải
                for w, cc in ((12, '#3d372c'), (8, '#f0e2bd')):
                    g.line([F(u, 1), F(u, 0), A[1](u + .02, 0)], w, cc)
            for i, (a, b) in enumerate(((.40, .60), (.38, .62), (.44, .56))):
                g.line([F(a, .3 + i * .17), F(b, .3 + i * .17)], 4.4, '#4a3522', .85)
            if mo > .02:
                Tq = A[1]
                ob(g, L([Tq(0, 0), Tq(1, 0), (Tq(1, 0)[0] + 10, Tq(1, 0)[1] - 44 * mo), (Tq(0, 0)[0] + 10, Tq(0, 0)[1] - 44 * mo)]), [shade(c, .3), shade(c, -.1)], 2.6, kind='go', rot=90)
                ob(g, L([Tq(.04, .1), Tq(.96, .1), Tq(.96, .9), Tq(.04, .9)]), ['#2c2015', '#4a3722'], 2)
                for i, q in enumerate((.18, .42, .66, .86)):
                    xx, yy = Tq(q, .55)
                    ob(g, S([(xx - 13, yy + 6), (xx - 11, yy - 12), (xx, yy - 17), (xx + 11, yy - 12), (xx + 13, yy + 6)]), [('#d8cba8', '#8fa58c', '#c9b48a', '#b7c4c9')[i], shade(('#d8cba8', '#8fa58c', '#c9b48a', '#b7c4c9')[i], -.3)], 2)

    def mui(cx, cy, rx, ry, treo):
        """Tán dù căng: múi vải phồng, mép dưới hình vỏ sò; treo: điểm chụm dây."""
        n = 8
        us = [math.cos(math.pi * (1 - i / n)) for i in range(n + 1)]
        for i, u in enumerate(us):                                                 # dây dù
            x = cx + rx * u
            y = cy + 12 * math.sqrt(max(0, 1 - u * u))
            g.curve([(x, y), (lerp(x, treo[0], .5) + 5 * u, lerp(y, treo[1], .52)), treo], 5.6, '#3d372c')
            g.curve([(x, y), (lerp(x, treo[0], .5) + 5 * u, lerp(y, treo[1], .52)), treo], 3.4, '#f6ecd0')
        tan = skia.Path()
        tan.moveTo(cx - rx, cy)
        tan.cubicTo(cx - rx * 1.02, cy - ry * 1.28, cx + rx * 1.02, cy - ry * 1.28, cx + rx, cy)
        for i in range(n, 0, -1):
            a, b = cx + rx * us[i], cx + rx * us[i - 1]
            ya, yb = (cy + 12 * math.sqrt(max(0, 1 - q * q)) for q in (us[i], us[i - 1]))
            tan.quadTo((a + b) / 2, (ya + yb) / 2 - 15, b, yb)
        tan.close()
        fill(g, tan, ['#ffffff', v, shade(v, -.10), shade(v, -.32)], (cx - rx * .5, cy - ry), (cx + rx * .75, cy + 10), [0, .35, .7, 1])
        tex(g, tan, 'min', .7, .14)
        with g.clip(tan):
            for i in range(n):
                a, b = us[i], us[i + 1]
                ya, yb = (cy + 12 * math.sqrt(max(0, 1 - q * q)) for q in (a, b))
                g.c.drawPath(S([(cx + rx * a, ya), (cx + rx * a * .94, cy - ry * .5), (cx + rx * a * .55, cy - ry * .84), (cx, cy - ry * .97), (cx + rx * (a * .7 + b * .3) * .5, cy - ry * .78), (cx + rx * (a * .72 + b * .28) * .9, cy - ry * .4), (cx + rx * (a * .7 + b * .3), yb - 6)]), g.paint(shade(v, -.5), .20))
            for u in us[1:-1]:
                g.curve([(cx + rx * u, cy + 16), (cx + rx * u * .96, cy - ry * .45), (cx + rx * u * .58, cy - ry * .82), (cx, cy - ry * .97)], 2.4, shade(v, -.45), .75)
        g.c.drawPath(tan, g.stroke_paint(shade(v, -.62), 3.2))
        ob(g, O(cx, cy - ry * .965, 13, 5), [shade(v, -.3), shade(v, -.5)], 2)

    if the == 'roi':
        contact(g, 0, 0, 80 - min(40, cao * .1), 9, .4 * clamp(1 - cao / 900))
        with g.at(0, -cao):
            with g.at(0, -560, rot=lac):                                            # cả hệ đung đưa quanh đỉnh dù
                mui(0, 130, 212, 178, (0, 420))
                thung(0, 560)
                for x, y in ((-25, 478), (17, 478)):            # hai dây chính xuống thẳng đai thùng
                    ddu([(0, 418), (x, y)], 6.)
                    moc(x, y)
                moc(0, 418)
        return
    if the == 'dat':
        contact(g, 10, 0, 130, 9, .42)
        r = 5 * math.sin(g.t * 1.5) * gio
        p = S([(40, 2), (54, -32), (92, -50 - r), (128, -36), (166, -46 + r), (204, -22), (236, -4), (228, 6), (130, 10), (60, 8)])
        ob(g, p, ['#ffffff', v, shade(v, -.28)], 3, kind='min', a=.2)
        for pts in ([(64, 0), (96, -28), (110, -44)], [(110, 4), (140, -18), (166, -40)], [(160, 6), (186, -10), (204, -20)]):
            nep(g, pts, 3.4, v, -.4)
        thung(-34, 0, 3)
        for x, q in ((-54, 66), (-12, 88), (-12, 112)):         # dây chùng từ đai thùng sang mép dù
            ddu([(x, -82), (lerp(x, q, .45), -92), (lerp(x, q, .75), -60), (q, -30)], 4.4)
        for x in (-54, -12):
            moc(x, -82)
        if chon > .02:
            c = '#7d6447'
            h = 96 * chon
            ob(g, S([(-150, 8), (-118, -h * .55), (-60, -h * 1.02), (0, -h * .9), (60, -h * .7), (130, -h * .36), (240, 8), (40, 13)]), [shade(c, .16), shade(c, -.3)], 2.8, kind='dat', a=.6)
        return
    # cây mít: thân ngắn mập, lá dày, quả gai mọc từ thân
    c = '#6f5a43'
    contact(g, 0, 0, 70, 10, .42)
    with g.at(0, 0, rot=.4 * math.sin(g.t * .8) * gio):
        for pts, a, b in (([(0, 2), (-6, -130), (-2, -250)], 46, 30), ([(-3, -200), (-52, -290), (-110, -350)], 24, 11), ([(-2, -230), (38, -320), (96, -386)], 24, 11), ([(-2, -240), (-8, -330), (-4, -430)], 24, 10)):
            ob(g, tube(pts, a, b), [shade(c, .2), shade(c, -.36)], 3, kind='go', a=.4)
        ob(g, L([(-40, 5), (-30, -6), (-23, -34), (20, -34), (29, -8), (42, 5), (20, 2), (8, 7), (-8, 2), (-22, 7)]), [shade(c, .04), shade(c, -.36)], 2.6, kind='go')
        for x, y, rx, ry, k in ((-108, -372, 96, 66, 0), (104, -404, 100, 70, 1), (-6, -470, 118, 78, 2)):
            foliage(g, x, y, rx, ry, ('#4d7046', '#55794c', '#5d8352')[k], f'mít{k}', 110, 17)
        for x, y, s in ((-24, -120, 1.), (22, -176, .86), (-20, -214, .72)):
            with g.at(x, y, scale=s):
                g.line([(0, -26), (0, -16)], 5, shade(c, -.3))
                q = S([(-17, -10), (0, -19), (17, -10), (21, 12), (12, 33), (-9, 34), (-21, 14)])
                ob(g, q, ['#b3b552', '#7f8a35', '#4f5a22'], 2.6, (-20, 0), (20, 0))
                with g.clip(q):
                    for i in range(7):
                        dots(g, [(-22, -14 + i * 8), (22, -14 + i * 8)], 2.8, 6, '#565f22', .8, phase=3 * (i % 2))
        # dù trùm lên tán, dây rủ, thùng treo
        r = 4 * math.sin(g.t * 1.3) * gio
        q = S([(-150, -396), (-108, -470), (-40, -536), (36, -548), (108, -506), (168, -424 + r), (150, -372), (112, -412), (84, -350 + r), (40, -420), (2, -372), (-36, -424), (-74, -358 - r), (-100, -410), (-138, -350)])
        ob(g, q, ['#ffffff', v, shade(v, -.30)], 3.2, (-90, -540), (120, -350), kind='min', a=.2)
        with g.clip(q):
            for pts in ([(20, -548), (-50, -470), (-96, -412)], [(22, -548), (-4, -470), (-34, -424)], [(24, -548), (36, -480), (42, -420)], [(28, -548), (80, -480), (112, -414)], [(26, -548), (120, -470), (160, -390)]):
                nep(g, pts, 4, v, -.4, .7)
    with g.at(92, -372, rot=lac):
        for q in (-26, -4, 22):
            ddu([(q, 0), (q * .4, 70), (0, 132)], 4.6)
        thung(0, 272)
        for x, y in ((-25, 190), (17, 190)):
            ddu([(0, 130), (x, y)], 6.)
            moc(x, y)
        moc(0, 130)


@asset('HC-PRP-116', 'Chuỗi nút dây đếm ngày', era='WW3', basis='hư cấu, gợi lối thắt nút đếm ngày của nhiều vùng; sợi gai se tay; phóng 1,8 lần', w=130, h=190, held=True)
def nut_day(g, chi='cam', dem=1., moi=0., held=True):
    """'cam': cuộn dây nhiều vòng móc ở ngón tay, đuôi rủ thẳng, gốc ở chỗ móc; 'vong': dây quấn mấy vòng quanh cổ tay, gốc ở tâm cổ tay (vẽ đè lên cẳng tay). dem: 0..1 phần nút đã lần qua, nút đã lần ngả sáng; moi: 0..1 nút đang thắt ở đuôi dây được siết lại."""
    c = '#c2a064'

    def mot(x, y, a, sang, s=1.):
        with g.at(x, y, rot=a, scale=s):
            cc = '#ffdf94' if sang else shade(c, -.10)
            ob(g, S([(-4.6, 0), (-2.4, -5.4), (2.4, -5.4), (4.6, 0), (2.4, 5.4), (-2.4, 5.4)]), [shade(cc, .3), shade(cc, -.3)], 1.6, ink='#4a3619')
            g.curve([(-2.4, 3.6), (0, -.6), (2.6, -3.6)], 1.4, '#5f4622', .9)

    def chay(pts, buoc, tu, den, w=2.8):
        """Dây mảnh theo đường cong, nút cách đều; tu..den: vị trí trong cả chuỗi để tô phần đã đếm."""
        g.curve(pts, w + 2.2, '#4a3619')
        g.curve(pts, w, c)
        m = skia.PathMeasure(S(pts, False), False)
        n = max(1, int(m.getLength() / buoc))
        for i in range(n):
            p, t = m.getPosTan((i + .5) / n * m.getLength())
            k = lerp(tu, den, (i + .5) / n)
            mot(p.x(), p.y(), math.degrees(math.atan2(t.y(), t.x())), k < dem)

    if chi == 'vong':
        with thang(g, 0, held):
            for i in range(4):
                chay([(-17, -16 + i * 11), (-9, -10 + i * 11), (0, -8 + i * 11), (9, -10 + i * 11), (17, -16 + i * 11)], 11, i / 5, (i + 1) / 5)
            sw = 3 * math.sin(g.t * 1.4)
            chay([(14, 20), (20 + sw * .3, 40), (16 + sw, 76)], 13, .8, 1.)
        return
    with thang(g, 1.6 * math.sin(g.t * 1.2), held):
        for i, (rx, h, dx, le) in enumerate(((43, 92, 7, 6), (33, 116, -11, -4), (22, 78, 14, 9))):      # ba vòng lồng nhau, to nhỏ khác nhau
            chay([(0, -2), (-rx * .7 + dx, h * .22), (-rx + dx, h * .58), (dx - le, h), (rx + dx, h * .62), (rx * .72 + dx, h * .24), (0, -2)], 17, i * .27, (i + 1) * .27)
        sw = 4 * math.sin(g.t * 1.2 - .8)
        chay([(2, 0), (-22, 40), (-34 + sw * .3, 96), (-28 + sw, 158)], 17, .81, 1.)
        k = 1 - ease(clamp(moi))
        x, y = -28 + sw, 160
        if moi > .01:                                                             # vòng nút đang siết
            pts = [(x, y), (x + 15 * k + 3, y + 8), (x + 2, y + 17 * k + 6), (x - 12 * k - 3, y + 6), (x + 3, y + 1), (x + 5, y + 24)]
            g.curve(pts, 5.4, '#4a3619')
            g.curve(pts, 3.2, shade(c, .15))
        else:
            for q in (-4, 0, 5):
                g.curve([(x, y - 2), (x + q * .7, y + 9), (x + q * 1.6, y + 17)], 1.8, shade(c, -.3))


# ================================================================ Phòng trực đêm
@asset('HC-PRP-117', 'Đồng hồ treo tường kim giây kêu to', era='WW3', basis='đồng hồ công sở vành thép thập niên 1970–1980; phòng trực hư cấu; mặt số chỉ là vạch, bốn mốc chính có số', w=226, h=354)
def dong_ho(g, gio=2., phut=15., giay=None, keu=.7, chet=False, vach=True, cao=226., r=82.):
    """Gốc ở sàn, tâm mặt đồng hồ cao `cao`; vach: mảng cột tường ốp gỗ sau lưng (False: chỉ đồng hồ, treo lên tường của bối cảnh).
    gio, phut: giờ chỉ; giay=None: kim giây tự nhảy từng nấc theo thời gian phim, hoặc đặt cố định 0..60; keu: 0..1 vạch tiếng tích tắc quanh vành; chet: đứng hẳn."""
    if vach:
        contact(g, 0, 0, 74, 7, .38)
        ob(g, R(-58, -338, 116, 236, 2), ['#b9c0b4', '#929d92'], 2.8, kind='dat', a=.3)      # cột tường hẹp hơn mặt đồng hồ
        ob(g, R(-70, -352, 140, 18, 2), ['#c6ccc0', '#99a498'], 2.6, kind='dat', a=.3)
        ob(g, R(-58, -104, 116, 104, 1), ['#77654c', '#54452f'], 2.8, kind='go', a=.5)
        for q in (-20, 20):
            g.line([(q, -96), (q, -10)], 2.6, '#3b2f20', .7)
        ob(g, R(-64, -110, 128, 13, 2), ['#93805f', '#66553b'], 2.4, kind='go', rot=90)
        ob(g, R(-64, -13, 128, 13, 1), ['#66553b', '#40351f'], 2.4)
    s = g.t if giay is None else giay
    n = math.floor(s)
    f = s - n
    nay = 1 - math.exp(-f * 22) * math.cos(f * 46) if giay is None else f            # nhảy nấc, hơi rung khi dừng
    kim = 0. if chet else (n - 1 + nay if giay is None else s)
    rung = 0. if chet or giay is not None else 1.4 * math.exp(-f * 16) * math.sin(f * 90)
    with g.at(0, -cao + rung):
        soft(g, O(8, 11, r * 1.08, r * 1.08), a=.4, blur=9)
        ob(g, O(0, 0, r * 1.12, r * 1.12), ['#cfd4d4', '#7f888b', '#3f474b'], 3.4, (-r * .7, -r), (r * .7, r))
        ob(g, O(0, 0, r, r), ['#e9e6d6', '#fbf9ee', '#e3dfcc'], 2.6, (-r, -r), (r, r))
        for i in range(60):
            a = i / 60 * TAU
            k = .82 if i % 5 else .74
            g.line([(r * .92 * math.sin(a), -r * .92 * math.cos(a)), (r * k * math.sin(a), -r * k * math.cos(a))], 5 if i % 15 == 0 else 3.6 if i % 5 == 0 else 1.4, '#26292c')
        for t_, q in ((12, 0), (3, 90), (6, 180), (9, 270)):
            a = math.radians(q)
            so(g, t_, r * .54 * math.sin(a), -r * .54 * math.cos(a), r * .36, '#26292c')
        for a, ln, w, b in (((gio % 12 + phut / 60) / 12 * TAU, .46, 9, .10), (phut / 60 * TAU, .72, 6.4, .12)):
            u, v = math.sin(a), -math.cos(a)
            g.line([(-u * r * b + 2, -v * r * b + 3), (u * r * ln + 2, v * r * ln + 3)], w, '#000000', .18)
            g.line([(-u * r * b, -v * r * b), (u * r * ln, v * r * ln)], w, '#1f2224')
        a = kim / 60 * TAU
        u, v = math.sin(a), -math.cos(a)
        g.line([(-u * r * .24, -v * r * .24), (u * r * .84, v * r * .84)], 3.2, '#c2321f')
        g.ellipse(-u * r * .24, -v * r * .24, 5.4, 5.4, '#c2321f', outline=False, shade_k=0)
        g.ellipse(0, 0, 6.6, 6.6, '#c2321f', width=1.6)
        with g.clip(O(0, 0, r, r)):
            g.poly([(-r, r * .1), (-r * .1, -r), (r * .24, -r), (-r, r * .52)], '#ffffff', outline=False, shade_k=0, alpha=.22)
        if keu > .02 and not chet:
            k = math.exp(-f * 5) if giay is None else .7
            for i in range(10):
                b = i / 10 * TAU + .31
                q0, q1 = r * (1.20 + .10 * (1 - k)), r * (1.20 + .10 * (1 - k) + (.16 if i % 2 else .10) * keu)
                g.line([(q0 * math.cos(b), q0 * math.sin(b)), (q1 * math.cos(b), q1 * math.sin(b))], 4.4, '#2c2f30', keu * (.25 + .6 * k))


@asset('HC-PRP-118', 'Bát cháo, cây lau nhà và ổ cắm số ba', era='WW3', basis='đồ dùng phòng trực đêm hư cấu, kiểu công sở cuối thế kỷ 20: khay, bát sành, cây lau sợi, xô tôn, ổ cắm hai chấu trên len tường', w=420, h=372)
def chao_lau_o(g, chi='ca', cam='lau', do=0., nong=1., uot=1., held=True):
    """'ca': len tường có ba ổ cắm, cây lau dựng trong xô, ghế đẩu đặt khay cháo. 'chao': khay cháo bưng tay, gốc ở mép khay; 'lau': cây lau, gốc ở giữa cán; 'o': riêng ổ số ba, gốc giữa đáy tấm ổ.
    cam: 'am' phích ấm nước còn cắm, 'lau' đã thay bằng phích máy lau, '' trống; do: 0..1 khay nghiêng, cháo tràn; nong: hơi nóng."""
    def bat(x, y):
        def dem(g):
            for q in ((-11, 0), (3, 4), (12, -2), (-3, -4), (18, 3)):
                g.ellipse(q[0], q[1], 4, 1.8, ('#5f9a4a', '#7fb25e')[int(abs(q[0])) % 2], outline=False, shade_k=0)      # hành lá
            for q in ((-18, 3), (8, -4), (-6, 4)):
                g.ellipse(q[0], q[1], 1.5, 1.2, '#3a2f28', outline=False, shade_k=0)                   # tiêu
        bat_tron(g, x, y, 36, 36, '#e4e2d8', ('#fdf8ea', '#e2d6b4'), .92 - .5 * do, kind='min', a=.2, dem=dem)
        g.curve([(x - 27, y - 22), (x, y - 13), (x + 27, y - 22)], 3, '#4a6f9a', .9)
        net(g, [(x + 12, y - 42), (x + 34, y - 62), (x + 44, y - 70)], 4.4, '#b9c0c2', 2.2)
        if nong > .02:
            steam(g, x, y - 48, 88, 30, a=.34 * nong)

    def khay():
        with g.at(0, 0, rot=16 * do + .8 * math.sin(g.t * 1.9)):
            if do > .1:
                ob(g, S([(20, -14), (52, -12), (74, 2), (82, 26 + 40 * do), (70, 34 + 46 * do), (62, 20), (40, 2)]), ['#fdf8ea', '#dccfa8'], 2)
            bat(2 + 8 * do, -7)
            ob(g, L([(-62, -10), (62, -10), (54, 2), (-54, 2)]), ['#b4583a', '#74301f'], 2.6)
            ob(g, R(-66, -14, 132, 7, 3), ['#d47a58', '#94442c'], 2.2)

    def lau(H0, H1):
        """Cán từ y=H0 (đầu trên) tới y=H1 (đầu sợi)."""
        rod(g, (0, H0), (0, H1), 8, '#c99a5c')
        for q in (.12, .5):
            g.line([(-4, lerp(H0, H1, q)), (4, lerp(H0, H1, q))], 2, '#7d5a30')
        r = rnd('sợi lau')
        for i in range(17):
            u = i / 16 * 2 - 1
            sw = 2.4 * math.sin(g.t * 1.3 + i)
            pts = [(u * 13, H1 + 4), (u * 27 + sw * .4, H1 + 26), (u * 34 + sw, H1 + 52 + r.uniform(-5, 6) * (1 - abs(u) * .4))]
            g.curve(pts, 8.6, '#4f4c42')
        r = rnd('sợi lau')
        for i in range(17):
            u = i / 16 * 2 - 1
            sw = 2.4 * math.sin(g.t * 1.3 + i)
            cc = mix(('#e6e0cc', '#cfc8b0', '#f1ecdc')[i % 3], '#8f9a98', .45 * uot * (i % 2))
            pts = [(u * 13, H1 + 4), (u * 27 + sw * .4, H1 + 26), (u * 34 + sw, H1 + 52 + r.uniform(-5, 6) * (1 - abs(u) * .4))]
            g.curve(pts, 5.8, cc)
        ob(g, R(-19, H1 - 8, 38, 16, 4), ['#7d9aa8', '#47616e'], 2.4)

    def o_cam(x, y, n, to=1., phich=''):
        with g.at(x, y, scale=to):
            ob(g, R(-19, -46, 38, 46, 4), ['#f4f1e6', '#cfcab8'], 2.4)
            for q in (-6.5, 6.5):
                g.ellipse(q, -17, 3.2, 3.2, '#2a2826', outline=False, shade_k=0)
            so(g, n, 0, -34, 15, '#a8322a' if n == 3 else '#5b5a54')
            if phich:
                cc = '#2f3a40' if phich == 'am' else '#c98a2e'
                ob(g, R(-12, -25, 24, 17, 4), [shade(cc, .3), shade(cc, -.3)], 2.2)
                g.line([(-7, -17), (7, -17)], 2, shade(cc, -.5))

    if chi == 'chao':
        with thang(g, 0, held):
            with g.at(56, 4):
                khay()
        return
    if chi == 'lau':
        with thang(g, 0, held):
            lau(-150, 158)
        return
    if chi == 'o':
        o_cam(0, 0, 3, 2.2, cam)
        return
    contact(g, 0, 0, 190, 8, .4)
    ob(g, R(-192, -106, 384, 106, 1), ['#a9b3ab', '#87928b'], 2.8, kind='dat', a=.28)
    ob(g, R(-192, -22, 384, 22, 1), ['#66553b', '#40351f'], 2.6, kind='go', rot=90)
    ob(g, R(-195, -114, 390, 11, 2), ['#93805f', '#66553b'], 2.4, kind='go', rot=90)
    for i, x in enumerate((-160, -108, -44)):
        o_cam(x, -34 if i < 2 else -30, i + 1, 1. if i < 2 else 1.34, cam if i == 2 else '')
    if cam:                                                                        # dây phích bò dưới sàn
        cc = '#2f3a40' if cam == 'am' else '#c98a2e'
        net(g, [(-44, -44), (-40, -12), (-8, 4), (30, 6), (52, -6)], 4.4, cc, 2.4)
        if cam == 'lau':                                                          # phích vừa rút nằm lăn
            net(g, [(-86, 6), (-120, 12), (-160, 8)], 4, '#2f3a40', 2.2)
            ob(g, R(-92, -2, 22, 13, 4), ['#4d5a62', '#22292e'], 2)
    contact(g, 62, 4, 50, 7, .42)
    with g.at(66, -4, rot=5):
        lau(-354, -74)
    sat = '#8fa0a4'
    cyl(g, L([(22, -72), (108, -72), (98, 6), (32, 6)]), sat, 2.8, kind='xuoc')
    g.curve([(25, -50), (65, -44), (105, -50)], 2.6, shade(sat, -.4))
    ob(g, R(18, -78, 94, 9, 4), [shade(sat, .5), shade(sat, -.1)], 2.4)
    net(g, [(20, -72), (34, -30), (66, -18), (96, -30), (110, -72)], 3.4, shade(sat, -.2), 2.2)
    go = '#a57a4a'
    contact(g, 156, 4, 40, 6, .42)
    for q in (130, 180):
        ob(g, L([(q - 5, -66), (q + 5, -66), (q + (7 if q > 150 else -1), 6), (q + (-1 if q > 150 else -9), 6)]), [shade(go, .1), shade(go, -.36)], 2.4, kind='go')
    ob(g, R(108, -76, 94, 13, 4), [shade(go, .3), shade(go, -.16)], 2.6, kind='go', rot=90)
    with g.at(155, -77, scale=.78):
        khay()


# ================================================================ Đoàn tàu trắng
def _tre(g, x, y, s, key, vay=True):
    """Đầu một đứa trẻ sau ô kính, có khi áp bàn tay lên kính."""
    r = rnd(f'trẻ{key}')
    da = r.choice(('#e2b48c', '#c98f66', '#eec7a0', '#b97f58'))
    toc = r.choice(('#2b211c', '#4a3226', '#6d4a2c', '#1f1a1a'))
    ao = r.choice(('#c0604a', '#5f8f9f', '#d0a040', '#7d9a5a', '#a06a94'))
    y += 1.4 * s * math.sin(g.t * 2 + key)
    g.poly([(x - 15 * s, y + 30 * s), (x - 12 * s, y + 14 * s), (x + 12 * s, y + 14 * s), (x + 15 * s, y + 30 * s)], ao, outline=False, shade_k=0)
    g.ellipse(x, y, 12 * s, 13 * s, da, width=max(1., 1.8 * s), shade_k=.1)
    g.poly([(x - 12.6 * s, y - 1 * s), (x - 11 * s, y - 11 * s), (x, y - 16 * s), (x + 11 * s, y - 11 * s), (x + 12.6 * s, y - 1 * s), (x + 6 * s, y - 7 * s), (x - 5 * s, y - 7 * s)], toc, outline=False, smooth=True, shade_k=0)
    for q in (-1, 1):
        g.ellipse(x + q * 4.4 * s, y + 1 * s, 1.5 * s, 1.9 * s, '#1c1512', outline=False, shade_k=0)
    if vay and r.random() < .6:
        w = 5 * math.sin(g.t * 6 + key * 1.7)
        q = r.choice((-1, 1))
        g.line([(x + q * 12 * s, y + 26 * s), (x + q * 15 * s + w * s * .3, y + 16 * s)], 5.4 * s, da)
        g.ellipse(x + q * 15 * s + w * s * .3, y + 11 * s, 4.6 * s, 5.4 * s, da, width=max(.8, 1.3 * s), shade_k=0)


@asset('HC-PRP-119', 'Đoàn tàu trắng bảy toa', era='WW3', basis='hư cấu: tàu khách thân tròn kiểu thập niên 1960–1980 sơn trắng toàn thân, hai xứ thỏa thuận cho chạy vòng; không phù hiệu; biển nơi đến chỉ là vạch', w=930, h=470, look='trung_tinh')
def tau_trang(g, kieu='xa', son='trang', toa=7, di=0., tre=1., mo=0., den_=1., bien=False):
    """kieu='xa': cả đoàn nhìn chếch, đầu máy gần nhất bên phải, bảy toa lùi về xa, gốc ở đất dưới mũi tàu lùi vào giữa hình; 'ngang': `toa` toa nhìn thẳng cạnh, mỗi toa 780, đúng cỡ người, gốc giữa đoàn.
    son: 'trang' hoặc 'xanh' (sơn lại sau hòa bình, bật kèm bien=True); di: quãng chạy (px); tre: 0..1 trẻ con bên cửa sổ; mo: 0..1 cửa bậc lên xuống giữa toa ('ngang'); den_: đèn trong toa."""
    c = '#eef0ec' if son == 'trang' else '#5d8f6b'
    soc = '#7fb0c4' if son == 'trang' else '#e9dcae'
    noc = shade(c, -.24)
    gam = '#3b4044'
    if kieu == 'ngang':
        n = int(clamp(toa, 1, 7))
        LT = 780.
        for i in range(n):
            x0 = (i - n / 2) * LT + 12
            x1 = x0 + LT - 24
            nhun = 1.3 * math.sin(di / 60 + i * 1.4) if di else 0
            contact(g, (x0 + x1) / 2, 2, LT * .47, 9, .4)
            for bx in (x0 + 120, x1 - 120):                                        # giá chuyển hai trục
                ob(g, R(bx - 78, -62, 156, 30, 6), [shade(gam, .3), shade(gam, -.3)], 2.6)
                for q in (-46, 46):
                    banh_lop(g, bx + q, -31, 31, di / 31, '#8b9196', 8, 'dia', lop='#4c5156')
            if i < n - 1:                                                          # nối toa: màn xếp
                ob(g, R(x1 - 4, -400, 32, 330, 3), ['#4d5358', '#2b2f33'], 2.6)
                for q in range(4):
                    g.line([(x1 + 3 + q * 7, -392), (x1 + 3 + q * 7, -78)], 2, '#23272a', .8)
            with g.at(0, nhun):
                ob(g, R(x0 + 40, -74, x1 - x0 - 80, 26, 3), [shade(gam, .1), shade(gam, -.4)], 2.4)
                than = R(x0, -420, x1 - x0, 356, 26)
                ob(g, than, [shade(c, .3), c, shade(c, -.22)], 4, kind='xuoc', a=.12)
                with g.clip(than):
                    g.rect(x0, -424, x1 - x0, 48, noc, outline=False, shade_k=0)
                    g.line([(x0, -376), (x1, -376)], 3, shade(c, -.5), .8)
                    g.rect(x0, -186, x1 - x0, 22, soc, outline=False, shade_k=0)
                    g.line([(x0, -156), (x1, -156)], 3, soc)
                    for q in range(1, 13):
                        g.line([(x0 + q * (x1 - x0) / 13, -376), (x0 + q * (x1 - x0) / 13, -66)], 1.2, shade(c, -.3), .35)
                    fill(g, R(x0, -130, x1 - x0, 70), [('#6d6250', 0.), ('#6d6250', .3)])
                xs = [x0 + 60 + q * 94 for q in range(3)] + [x1 - 60 - 66 - q * 94 for q in range(3)]
                for j, wx in enumerate(xs):
                    p = R(wx, -344, 66, 118, 10)
                    o_kinh(g, p, .8 * den_, 3.4, shade(c, -.6))
                    if tre > 0 and rnd(f'cửa{i}{j}').random() < .25 + .75 * tre:
                        with g.clip(p):
                            _tre(g, wx + 33, -262, 1.55, i * 7 + j)
                    g.line([(wx + 2, -312), (wx + 64, -312)], 3, shade(c, -.5))
                cx = (x0 + x1) / 2                                                 # cửa giữa và bậc
                ob(g, R(cx - 40, -348, 80, 284, 6), ['#ffe0a0' if den_ > .4 else '#57636a', '#c9954a' if den_ > .4 else '#333c41'], 3)
                w = 80 * (1 - ease(clamp(mo)))
                if w > 3:
                    ob(g, R(cx - 40, -348, w, 284, 4), [shade(c, .2), shade(c, -.24)], 3)
                    if w > 40:
                        o_kinh(g, R(cx - 40 + w * .2, -328, w * .6, 96, 6), .8 * den_, 2.6, shade(c, -.6))
                        g.line([(cx - 40 + w * .84, -206), (cx - 40 + w * .84, -176)], 5, '#7a8288')
                for q in range(3):
                    ob(g, R(cx - 38, -58 + q * 19, 76, 8, 2), ['#9aa1a5', '#5b6165'], 2.2)
                for s_ in (-1, 1):
                    rod(g, (cx + s_ * 48, -236), (cx + s_ * 48, -120), 5, '#c9a24a')
                if bien:
                    ob(g, R(cx - 62, -404, 124, 30, 4), ['#f7f2dc', '#d8cfae'], 2.4)
                    g.line([(cx - 48, -389), (cx - 8, -389)], 6, '#2c3a34')
                    g.line([(cx + 8, -389), (cx + 46, -389)], 6, '#2c3a34')
        return
    # nhìn chếch: mặt bên tụ về phía trái, mũi tàu bên phải
    D, vx, vy, X0, dx = 760., -640., -168., 330., -40.
    n = int(clamp(toa, 1, 7))

    def P(d, Y, X=0.):
        s = 1 / (1 + d / D)
        return dx + vx + (X0 + X - vx) * s, vy + (-Y - vy) * s

    q4 = lambda d0, d1, Y0, Y1: L([P(d0, Y1), P(d1, Y1), P(d1, Y0), P(d0, Y0)])
    LM, LT, H = 300., 330., 420.
    soft(g, L([P(0, -8, 170), P(LM + n * LT, -8, 0), P(LM + n * LT, 8, -60), P(0, 18, -30)]), a=.42, blur=9)
    for Y, w in ((0, 5.5),):                                                       # ray
        for X in (-14, 150):
            pts = [P(d, Y, X) for d in (0, 300, 800, 1600, LM + n * LT)]
            for a, b in zip(pts, pts[1:]):
                g.line([a, b], w * .8, '#5b5650')
    for i in range(n, -1, -1):                                                     # từ xa về gần; 0 là đầu máy
        d0 = 0 if i == 0 else LM + (i - 1) * LT + 14
        d1 = LM if i == 0 else LM + i * LT
        s = 1 / (1 + (d0 + d1) / 2 / D)
        nh = 1.6 * math.sin(di / 60 + i) * s if di else 0
        with g.at(0, nh):
            ob(g, q4(d0 + 14, d1 - 10, 34, 74), ['#33383c', '#1e2225'], 2 * s + .6)
            for f in (.16, .30, .70, .84):                                         # bánh
                d = lerp(d0, d1, f)
                x, y = P(d, 27)
                z = 27 / (1 + d / D)
                ob(g, O(x, y, z * .52, z), ['#7a8085', '#34393d'], 1.2 + s)
                a = di / 27 + f
                g.line([(x - z * .4 * math.cos(a), y - z * .8 * math.sin(a)), (x + z * .4 * math.cos(a), y + z * .8 * math.sin(a))], 1.6 * s + .6, '#22262a')
            if i:                                                                  # khe nối phía trước toa
                ob(g, q4(d0 - 15, d0 + 2, 74, H - 46), ['#4d5358', '#2b2f33'], 1.6)
            p = q4(d0, d1, 62, H - 34)
            ob(g, p, [shade(c, .3), c, shade(c, -.20)], 2.4 * s + 1.2)
            noc_ = L([P(d0, H - 34), P(d1, H - 34), P(d1 - 6, H), P(d0 + 6, H)])
            ob(g, noc_, [shade(noc, .1), shade(noc, -.1)], 2 * s + 1)
            g.c.drawPath(q4(d0, d1, 172, 196), g.paint(soc))
            g.line([P(d0, 158), P(d1, 158)], 2.6 * s, soc)
            if i == 0:                                                             # đầu máy: khe gió, cửa buồng lái
                ob(g, q4(26, 92, 214, 334), ['#4d5f6a', '#26323a'], 2.4)
                g.poly([P(34, 320), P(56, 320), P(48, 226), P(34, 226)], '#ffffff', outline=False, shade_k=0, alpha=.25)
                for k in range(6):
                    g.line([P(130, 236 + k * 17), P(270, 236 + k * 17)], 3.4, shade(c, -.46), .85)
            else:
                m = 5
                for k in range(m):
                    a, b = lerp(d0, d1, .07 + k * .178), lerp(d0, d1, .07 + k * .178 + .125)
                    w = q4(a, b, 226, 340)
                    o_kinh(g, w, .8 * den_, 1.4 * s + .8, shade(c, -.6))
                    if tre > 0 and s > .3 and rnd(f'xa{i}{k}').random() < .2 + .8 * tre:
                        with g.clip(w):
                            _tre(g, *P((a + b) / 2, 262), 1.7 * s, i * 5 + k, s > .5)
    # mặt trước đầu máy
    W = 176.
    A = lambda u, Y: (P(0, 0)[0] + u * W, -Y + (6 + (Y - 168) * -.045) * u)
    mat = S([A(0, 62), A(0, 200), A(0, H - 34), A(.10, H - 6), A(.5, H + 8), A(.9, H - 12), A(1, H - 44), A(1.02, 200), A(1, 66), A(.5, 56)])
    ob(g, L([A(.04, 72), A(.98, 72), A(.94, 26), A(.10, 26)]), ['#4a5055', '#23272a'], 2.6)
    ob(g, mat, [shade(c, .36), c, shade(c, -.26)], 3.4)
    with g.clip(mat):
        g.poly([A(-.1, 196), A(1.1, 196), A(1.1, 172), A(-.1, 172)], soc, outline=False, shade_k=0)
        g.poly([A(-.1, 160), A(1.1, 160), A(1.1, 155), A(-.1, 155)], soc, outline=False, shade_k=0)
        g.poly([A(-.05, 480), A(1.1, 480), A(1.1, H - 30), A(-.05, H - 24)], noc, outline=False, shade_k=0)
    for u0, u1 in ((.09, .47), (.53, .91)):
        o_kinh(g, S([A(u0, 226), A(u0, 330), A(u0 + .05, 346), A(u1 - .05, 346), A(u1, 330), A(u1, 226), A((u0 + u1) / 2, 222)]), .3 * den_, 3, shade(c, -.6), toi=('#5f7a88', '#26343c'))
    for u in (.18, .82):
        x, y = A(u, 118)
        ob(g, O(x, y, 15, 15), ['#fff6d6', '#e2bb62'] if den_ > .1 else ['#dfe5e6', '#8b979b'], 2.6)
        if den_ > .1:
            keep, g.tint = g.tint, None
            g.glow(x, y, 58, '#ffe7ac', .5 * den_)
            g.tint = keep
    x, y = A(.5, H - 22)
    ob(g, O(x, y, 11, 9), ['#fff6d6', '#e2bb62'], 2.2)
    if bien:
        ob(g, L([A(.24, 146), A(.76, 146), A(.76, 108), A(.24, 108)]), ['#f7f2dc', '#d8cfae'], 2.4)
        g.line([A(.32, 127), A(.48, 127)], 7, '#2c3a34')
        g.line([A(.56, 127), A(.68, 127)], 7, '#2c3a34')
    for u in (.26, .74):                                                           # đệm chống va
        x, y = A(u, 52)
        ob(g, O(x, y, 13, 13), ['#8b9196', '#43494d'], 2.4)


@asset('HC-PRP-120', 'Bảng phấn đếm cầu trên vách toa', era='WW3', basis='hư cấu: vách ốp gỗ trong toa ngủ trẻ em, bảng sơn xanh đen, phấn màu; hình vẽ trẻ con: ngôi nhà mái đỏ, người vẫy tay, hàng giày', w=480, h=418)
def bang_phan(g, cau=20, nha=1., vay=1., giay_=1., xoa=0., vach=True):
    """Gốc ở sàn dưới vách. cau: số vạch đếm cầu (0..35, từng nhóm năm); nha, vay, giay_: 0..1 nét vẽ ngôi nhà mái đỏ, hàng người vẫy, hàng giày hiện dần; xoa: 0..1 vệt tay lau ngang bảng; vach: có mảng vách toa phía sau."""
    if vach:
        contact(g, 0, 0, 228, 8, .42)
        for x, w, h, c_ in ((-196, 96, 46, '#b0574a'), (-92, 74, 62, '#5f7f9f'), (8, 112, 38, '#c9a04a'), (150, 62, 54, '#6f8f5a')):      # hành lý nhỏ trên giá
            p = S([(x + 4, -352), (x - 2, -352 - h * .55), (x + w * .18, -350 - h), (x + w * .8, -354 - h), (x + w + 2, -352 - h * .5), (x + w - 4, -352)])
            ob(g, p, [shade(c_, .24), c_, shade(c_, -.34)], 2.6, kind='min')
            for q in (.33, .67):
                g.line([(x + w * q, -350), (x + w * q, -352 - h * .92)], 4.4, shade(c_, -.5))
                g.line([(x + w * q, -350), (x + w * q, -352 - h * .92)], 2.2, shade(c_, .4))
        ob(g, R(-208, -340, 416, 270, 4), ['#d9d2bc', '#b3a98c'], 3, kind='go', a=.24)
        for q in (-170, 0, 170):                                                    # tay đỡ và thanh lưới giá hành lý
            net(g, [(q, -318), (q + 4, -336), (q + 14, -352)], 6, '#8d9599', 2.4)
        for y in (-354, -345):
            ob(g, R(-226, y, 452, 7, 3), ['#c2c9cb', '#7c858a'], 2.2)
        for q in range(-5, 6):
            g.line([(q * 37.8, -336), (q * 37.8, -74)], 1.8, '#8d8467', .55)
        for q in (-214, -72, 72, 214):                                              # ghế băng dưới bảng: chân sắt, nệm
            net(g, [(q, -44), (q * .985, -4)], 9, '#6e7579', 2.6)
            ob(g, R(q * .985 - 13, -7, 26, 7, 2), ['#8d9599', '#4c5357'], 2)
        ob(g, R(-238, -72, 476, 26, 9), ['#5b93a0', '#33565f'], 3, kind='min')
        for q in range(-5, 6):
            g.line([(q * 42, -66), (q * 42, -52)], 2, '#24424a', .7)
        ob(g, R(-232, -48, 464, 8, 2), ['#8d9599', '#4c5357'], 2.2)
        for i in range(6):                                                         # giày trẻ con xếp hàng dưới ghế
            x, c_ = (-190, -156, -40, -6, 112, 146)[i], ('#b0574a', '#b0574a', '#5f7f9f', '#5f7f9f', '#c9a04a', '#c9a04a')[i]
            ob(g, S([(x, -1), (x, -17), (x + 11, -18), (x + 15, -9), (x + 27, -7), (x + 28, -1)]), [shade(c_, .2), shade(c_, -.3)], 2)
            g.line([(x, -1), (x + 28, -1)], 3, '#efe6d2')
    ob(g, R(-190, -322, 380, 226, 5), ['#a5774a', '#6b4a2c'], 3, kind='go', rot=90, a=.4)
    b = R(-177, -309, 354, 200, 2)
    ob(g, b, ['#2c4640', '#1f3430'], 2.6, kind='dat', a=.2)
    phan = lambda pts, w, c, a=.92: (g.curve(pts, w, c, a), g.curve([(x + .8, y + .6) for x, y in pts], w * .4, '#ffffff', a * .3))
    keep, g.tint = g.tint, None
    with g.clip(b):
        r = rnd('phấn nhòe')
        for _ in range(9):
            soft(g, O(r.uniform(-170, 170), r.uniform(-300, -116), r.uniform(26, 60), r.uniform(8, 20)), '#c9d6cf', .09, 8)
        n = int(clamp(cau, 0, 35))
        for i in range(n):                                                         # vạch đếm cầu, nhóm năm, vạch thứ năm gạch chéo
            k, j = divmod(i, 5)
            x, y = -160 + (k % 4) * 42, -296 + (k // 4) * 38
            if j < 4:
                phan([(x + j * 7.4, y + r.uniform(-2, 2)), (x + j * 7.4 + r.uniform(-1, 1), y + 25)], 3.6, '#f2efe2')
            else:
                phan([(x - 5, y + 21), (x + 28, y + 4)], 3.6, '#f2c46a')
        if nha > .02:                                                              # ngôi nhà mái đỏ
            with g.at(92, -170, alpha=clamp(nha)):
                g.poly([(-60, -44), (0, -96), (62, -44)], '#cf4a38', outline=False, shade_k=0, alpha=.78)
                for i in range(9):
                    g.line([(-50 + i * 12, -46), (-26 + i * 9, -46 - 20 - 7 * (i % 3))], 2.4, '#f0826c', .7)
                phan([(-60, -44), (0, -96), (62, -44), (-60, -44)], 3.8, '#e8604c')
                phan([(-46, -42), (-46, 24)], 3.8, '#f2efe2')
                phan([(48, -42), (48, 24)], 3.8, '#f2efe2')
                phan([(-52, 24), (54, 25)], 3.8, '#f2efe2')
                for a in ([(-10, 24), (-10, -12), (14, -12), (14, 24)], [(-36, -28), (-20, -28), (-20, -10), (-36, -10), (-36, -28)], [(24, -28), (40, -28), (40, -10), (24, -10), (24, -28)]):
                    g.line(a, 3, '#f2d98a', .9)
                phan([(30, -74), (30, -92), (40, -92), (40, -66)], 3, '#f2efe2')
                t_ = 3 * math.sin(g.t * 1.2)
                phan([(35, -98), (42 + t_, -108), (34, -116), (44 + t_, -126)], 3, '#cfd9d6', .7)
        m = int(round(7 * clamp(vay)))
        for i in range(m):                                                         # hàng người que vẫy tay
            x, y = -154 + i * 24, -158 + 3 * (i % 2)
            c = ('#f2efe2', '#8fd0e0', '#f2c46a', '#f0a0a0')[i % 4]
            g.c.drawPath(O(x, y - 27, 6, 6.4), g.stroke_paint(c, 2.8))
            w = 5 * math.sin(g.t * 5 + i)
            g.line([(x, y - 20), (x, y)], 2.8, c)
            g.line([(x - 6, y + 13), (x, y), (x + 6, y + 13)], 2.8, c)
            g.line([(x - 9, y - 6), (x, y - 14), (x + 9 + w * .4, y - 28)], 2.8, c)
        m = int(round(8 * clamp(giay_)))
        for i in range(m):                                                         # hàng giày
            x, y = -158 + i * 21, -120
            c = '#f2efe2' if i != 5 else '#8fd0e0'
            g.line([(x, y - 9), (x, y), (x + 13, y), (x + 13, y - 3), (x + 6, y - 5), (x + 6, y - 9), (x, y - 9)], 2.4, c, .95)
        if xoa > .02:
            for i in range(4):
                y = -270 + i * 38
                fill(g, S([(-180, y), (-180 + 360 * xoa, y - 14), (-172 + 360 * xoa, y + 18), (-180, y + 24)]), [('#45615a', .92), ('#5b776f', .86)], blur=5)
    g.tint = keep
    g.c.drawPath(b, g.stroke_paint('#101b19', 2.6))
    ob(g, R(-180, -106, 360, 9, 2), ['#c79a64', '#8a6038'], 2.2)                     # máng phấn
    for x, c in ((-120, '#f7f4ea'), (-96, '#e8604c'), (-70, '#f2c46a'), (20, '#8fd0e0')):
        ob(g, R(x, -112, 18, 6, 3), [shade(c, .2), shade(c, -.2)], 1.4)
    ob(g, S([(92, -106), (96, -118), (118, -121), (140, -117), (146, -106)]), ['#8fa3b4', '#5f7384'], 2, kind='min')      # giẻ lau


# ================================================================ Bến cảng Sậy
@asset('HC-PRP-121', 'Cuốn sổ nợ dày, trang đầu bị xé', era='WW3', basis='hư cấu; sổ kế toán cảng khổ lớn gáy da, mép giấy ố; chữ «Lâm» theo kịch bản, còn lại là vạch', w=330, h=190)
def so_lam(g, khop=0., ghi=.3, chi='ca', held=True):
    """Gốc ở sàn dưới két cá kê sổ. khop: 0 trang đầu chỉ còn mẩu rách ở gáy có chữ Lâm … 1 mảnh trang bị xé trượt vào khớp mép; ghi: 0..1 số dòng lời hứa đã ghi trên trang sau. chi='trang': riêng mảnh trang bị xé cầm tay, gốc giữa mép dưới; 'so': sổ không két."""
    r = rnd('mép xé')
    W, H, X = 128., 138., .36
    xe = [(X + r.uniform(-.055, .055), i / 13) for i in range(14)]                  # đường xé (u, v)

    def manh_xe(q, day_du=True):
        """Mảnh trang bị xé: phần bên phải đường xé."""
        p = L([q(u, v) for u, v in xe] + [q(1, 1), q(1, 0)])
        ob(g, p, ['#f0e2bd', '#dcc897'], 2.2, kind='dat', a=.25)
        with g.clip(p):
            for i in range(9):
                v = .2 + i * .083
                g.line([q(.02, v + .03), q(.98, v + .03)], 1.2, '#94a5a0', .6)
                g.line([q(.36, v), q(.36 + (.5, .42, .55, .3, .48, .52, .2, .4, .5)[i], v)], 3, '#33405c', .85)
            g.line([q(.46, .1), q(.88, .1)], 5, '#33405c', .9)
        g.line([q(u, v) for u, v in xe], 3.4, '#fffaf0')
        g.line([q(u + .006, v) for u, v in xe], 1.4, '#b8a273')

    if chi == 'trang':
        with thang(g, 1.5 * math.sin(g.t * 1.4), held):
            manh_xe(quad((-W * .75, -H * .92), (W * .45, -H * .92), (W * .45, 0), (-W * .75, 0)))
        return
    y0 = 0.
    if chi == 'ca':
        y0 = -58.
        k = '#6f8f94'                                                             # két cá bằng gỗ sơn, dây thừng
        contact(g, 0, 0, 152, 8, .42)
        ob(g, L([(-146, -58), (146, -58), (132, -72), (-132, -72)]), [shade(k, -.3), shade(k, -.1)], 2.4)
        for y in (-58, -38, -18):
            ob(g, R(-148, y, 296, 17, 2), [shade(k, .2), shade(k, -.18)], 2.4, kind='go', rot=90, a=.5)
        for x in (-138, 126):
            ob(g, R(x, -60, 13, 60, 1), [shade(k, .02), shade(k, -.34)], 2.2, kind='go')
        day(g, [(-148, -40), (-166, -26), (-158, -12), (-146, -18)], 5, '#c2a46a')
    with g.at(0, y0 - 6):
        bia = '#3f5a4c'
        soft(g, O(0, 4, 140, 7), a=.45, blur=5)
        ob(g, L([(-W - 9, 4), (W + 9, 4), (W - 6, -H * .84), (-W + 6, -H * .84)]), [shade(bia, .14), shade(bia, -.36)], 3, kind='min')
        # chồng giấy dày: mép dưới thấy từng lớp, bên phải dày hơn vì sổ mở ở đầu
        for i in range(10, 0, -1):
            ob(g, L([(0, 2 - i * 1.5), (W + 5 - i * .4, 1 - i * 1.5), (W - 10, -H * .82 - i * 1.5), (0, -H * .82 - i * 1.5)]), ['#eadfc0' if i % 2 else '#c9b78c', '#b5a273'], 1.)
        ob(g, L([(-W, 1), (0, 1), (0, -H * .82), (-W + 14, -H * .80)]), ['#a9512f', '#7c3a22'], 2.4)      # tờ lót bìa vân mây
        with g.clip(L([(-W, 1), (0, 1), (0, -H * .82), (-W + 14, -H * .80)])):
            z = rnd('vân lót')
            for i in range(26):
                x, y = z.uniform(-W, 0), z.uniform(-H, 0)
                g.c.drawPath(O(x, y, z.uniform(5, 13), z.uniform(3, 7), z.uniform(-40, 40)), g.stroke_paint(z.choice(('#e2b070', '#3f5a6a', '#efd9b0')), 1.8, .8))
        T = -15.
        q = quad((0, -H * .82 + T), (W - 10, -H * .82 + T), (W + 3, T + 1), (0, T + 2))
        tr = L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])
        ob(g, tr, ['#e9dbb4', '#f5ebcd', '#e2d2a6'], 2.4, q(0, 0), q(1, 0), kind='dat', a=.15)
        z = rnd('lời hứa')
        m = int(round(11 * clamp(ghi)))
        for i in range(11):
            v = .10 + i * .078
            g.line([q(.02, v + .03), q(.97, v + .03)], 1.2, '#94a5a0', .7)
            if i < m:
                u, e = .45, z.uniform(.65, .94)
                while u < e:
                    w = min(e, u + z.uniform(.06, .15))
                    g.line([q(u, v), q(w, v)], 3, '#33405c', .85)
                    u = w + .03
        # mẩu rách còn dính ở gáy
        goc = [q(0, 0)] + [q(u, v) for u, v in xe] + [q(0, 1)]
        soft(g, L([(x + 4, y + 3) for x, y in goc]), a=.35, blur=3)
        ob(g, L(goc), ['#dccb9c', '#f0e2bd'], 2.2, q(0, 0), q(.3, 0), kind='dat', a=.25)
        g.line([q(u, v) for u, v in xe], 3.4, '#fffaf0')
        x, y = q(.165, .52)
        with g.at(x, y, rot=-3):
            g.text('Lâm', 0, 0, 21, '#33405c', 1., 'Regular', 'center')
            g.curve([(-14, 7), (0, 5), (14, 8)], 1.8, '#33405c', .8)
        k = ease(clamp(khop))
        if k > .01:
            with g.at(lerp(92, 0, k), lerp(-46, 0, k), rot=lerp(16, 0, k)):
                manh_xe(q)
            if k > .98:                                                           # vệt hồ dán
                for v in (.2, .5, .8):
                    x, y = q(X, v)
                    ob(g, R(x - 9, y - 5, 18, 10, 1), ['#fbf3da', '#dfd2ab'], 1.3)
        soft(g, L([(-7, 4), (7, 4), (7, -H * .82 - 14), (-7, -H * .82 - 4)]), '#2a1a10', .4, 4)


@asset('HC-PRP-122', 'Ghế danh dự đan bằng dây lưới', era='WW3', basis='hư cấu; khung gỗ trôi biển, mặt và lưng đan mắt lưới đánh cá, phao gỗ bần, dây đèn lễ của một thị trấn chài', w=240, h=300)
def ghe_luoi(g, den_=1., khan=0.):
    """Gốc ở sàn giữa ghế. den_: 0..1 dây đèn trên lưng ghế; khan: 0..1 tấm vải lễ còn trùm ghế."""
    w = '#a99a83'
    luoi = '#4f8a86'
    contact(g, 0, 0, 96, 10, .44)

    def go(pts, a, b=None, k=0.):
        ob(g, tube(pts, a, b or a), [shade(w, .26 + k), shade(w, -.32 + k)], 2.8, kind='go', a=.4)

    def dan(q, nu, nv, ww=3.4):
        """Mắt lưới hình thoi trong tứ giác, nút ở giao điểm."""
        with g.clip(L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])):
            for vien, c, z in ((1, '#1f3d3b', ww + 2.2), (0, luoi, ww)):
                for i in range(-nv, nu + 1):
                    for a, b in ((i / nu, (i + nv) / nu), ((i + nv) / nu, i / nu)):
                        pts = [q(lerp(a, b, t), t) for t in (0, .5, 1)]
                        g.line(pts, z, c)
            for i in range(nu * 2 + 1):
                for j in range(nv + 1):
                    if (i + j) % 2 == 0:
                        g.ellipse(*q(i / nu / 2 * 1., j / nv), 2.8, 2.8, '#a9d6cc', outline=False, shade_k=0)

    go([(-66, -96), (-64, -40), (-58, -8)], 13, 11, -.2)                              # chân sau
    go([(82, -96), (80, -40), (74, -8)], 13, 11, -.2)
    q = quad((-74, -258), (90, -262), (80, -112), (-64, -110))
    fill(g, L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), [('#2b2a22', .20), ('#2b2a22', .08)])
    dan(q, 6, 6)
    go([(-64, -92), (-70, -180), (-82, -280)], 16, 11)                                # trụ lưng cong ra như sừng
    go([(80, -92), (86, -182), (100, -284)], 16, 11)
    go([(-82, -258), (6, -276), (98, -262)], 15, 13)
    go([(-64, -112), (80, -114)], 11)
    s = quad((-62, -112), (78, -112), (56, -84), (-92, -84))
    fill(g, L([s(0, 0), s(1, 0), s(1, 1), s(0, 1)]), [('#2b2a22', .5), ('#2b2a22', .3)])
    dan(s, 7, 2, 3)
    go([(-96, -84), (58, -84)], 15)                                                 # thanh trước, chân trước, tay ghế
    go([(-64, -112), (-94, -86)], 12)
    go([(78, -112), (58, -86)], 12)
    go([(-92, -140), (-94, -70), (-92, 0)], 15, 13)
    go([(56, -140), (58, -70), (56, 0)], 15, 13)
    go([(-70, -158), (-84, -150), (-106, -138)], 13, 15)
    go([(86, -158), (76, -150), (48, -138)], 13, 15)
    go([(-92, -34), (56, -34)], 9)
    for x, y in ((-92, -84), (57, -84), (-80, -258), (98, -262), (-64, -112), (80, -112)):      # mối buộc thừng
        for k in (-4, 0, 4):
            g.line([(x - 9, y + k + 3), (x + 9, y + k - 3)], 4, '#5a4526')
            g.line([(x - 9, y + k + 3), (x + 9, y + k - 3)], 2.4, '#d9bd84')
    for i, x in enumerate((-60, -18, 26, 62)):                                       # phao bần viền dưới
        ob(g, O(x - 8, -66, 9, 7), ['#d98a4a' if i % 2 else '#c9b48a', '#8c5226' if i % 2 else '#8a7450'], 2)
    pts = [(-84, -280), (-52, -248), (-20, -262), (12, -246), (46, -264), (78, -248), (102, -284)]
    g.curve(pts, 2.6, '#2e3a36')
    m = skia.PathMeasure(S(pts, False), False)
    for i in range(9):
        p, _ = m.getPosTan((i + .5) / 9 * m.getLength())
        cc = ('#ffd070', '#ff9a6a', '#9fe0c0')[i % 3]
        x, y = p.x(), p.y() + 8
        g.line([(p.x(), p.y()), (x, y - 4)], 3, '#2e3a36')
        g.ellipse(x, y, 5, 6.2, mix('#8a8778', cc, clamp(den_)), width=1.6, shade_k=0)
        if den_ > .05:
            keep, g.tint = g.tint, None
            g.glow(x, y, 25, cc, .75 * den_ * (.86 + .14 * math.sin(g.t * 3 + i * 1.9)))
            g.tint = keep
    if khan > .02:
        k = '#d8d2c2'
        y1 = lerp(-270, -14, ease(khan))
        p = S([(-92, -286), (8, -298), (110, -290), (112, lerp(-290, -150, khan)), (104, y1), (60, y1 + 8), (4, y1 - 2), (-56, y1 + 8), (-112, y1), (-104, lerp(-286, -150, khan))])
        ob(g, p, [shade(k, .4), k, shade(k, -.3)], 3, kind='min')
        for x in (-70, -24, 28, 76):
            nep(g, [(x * .8, -280), (x, (y1 - 280) / 2), (x * 1.06, y1)], 4, k)


@asset('HC-PRP-123', 'Chiếc phà nhỏ hai đầu', era='WW3', basis='phà sông/đảo nhỏ hai đầu giống nhau (double-ended ferry) giữa thế kỷ 20, buồng lái giữa, cầu ván hai mũi; thị trấn và màu sơn hư cấu, không tên hiệu', w=860, h=400)
def pha(g, cau=(0., 0.), khach=0, khoi=.6, di=0., nuoc=True, den_=.5):
    """Thu nhỏ còn khoảng 0,55 so với người (dùng cho cảnh trung và xa; phóng 1,8 khi người đứng cạnh). Gốc ở mặt nước giữa thân. cau: (trái, phải) 0 dựng … 1 hạ xuống bến; khach: số người đứng boong (0..9); khoi: khói ống; di: quãng chạy, đổi dấu thì sóng mũi đổi đầu."""
    b = 3 * math.sin(g.t * 1.1)
    if nuoc:
        song(g, -430, 430, 4, 24, '#4f7f8c', 'nước phà')
    with g.at(0, b, rot=.5 * math.sin(g.t * .9 + 1)):
        c, tr = '#3f7f78', '#efe9d8'
        for i, s in enumerate((-1, 1)):                                            # cầu ván hai đầu
            a = lerp(-66, 14, ease(clamp(cau[i])))
            with g.at(s * 330, -50, scale=1):
                g.c.save()
                g.c.scale(s, 1)
                g.c.rotate(a)
                ob(g, L([(0, -7), (92, -5), (98, 1), (92, 5), (0, 6)]), ['#a8794a', '#6b4a2c'], 2.8, kind='go', rot=90)
                for q in range(4):
                    g.line([(16 + q * 20, -6), (16 + q * 20, 4)], 2.4, '#4b3420')
                g.c.restore()
            net(g, [(s * 330, -112), (s * (330 + 88 * math.cos(math.radians(a))), -50 + 88 * math.sin(math.radians(a)))], 2.6, '#4d5256', 1.6, smooth=False)
        than = S([(-344, -58), (-352, -48), (-322, -10), (-280, 10), (-120, 16), (0, 17), (120, 16), (280, 10), (322, -10), (352, -48), (344, -58), (0, -48)])
        ob(g, than, [shade(c, .24), c, shade(c, -.4)], 3.6, (0, -58), (0, 16), kind='xuoc', a=.3)
        with g.clip(than):
            g.poly([(-360, 0), (360, 0), (360, 30), (-360, 30)], '#8f3f30', outline=False, shade_k=0)
            g.line([(-360, -1), (360, -1)], 3, '#f0e6cc', .9)
            g.curve([(-350, -44), (0, -36), (350, -44)], 5, '#f0e6cc', .95)
            r = rnd('gỉ phà')
            for _ in range(16):
                x = r.uniform(-320, 320)
                g.line([(x, -34), (x + r.uniform(-2, 2), -34 + r.uniform(8, 26))], r.uniform(2, 5), '#8a4c26', .35)
        for x in range(-280, 300, 70):                                             # lốp chống va
            g.c.drawPath(O(x, -24, 14, 14), g.stroke_paint('#17171a', 9))
            g.c.drawPath(O(x, -24, 14, 14), g.stroke_paint('#3a3a3e', 5))
            g.line([(x, -38), (x, -52)], 2.6, '#c2a46a')
        ob(g, L([(-338, -58), (338, -58), (326, -66), (-326, -66)]), ['#b89a6e', '#86683f'], 2.6, kind='go', rot=90)
        # nhà boong
        ob(g, R(-168, -166, 336, 102, 5), [shade(tr, .1), shade(tr, -.18)], 3)
        g.rect(-168, -84, 336, 20, c, width=2, shade_k=0)
        for i in range(8):
            x = -152 + i * 39
            if i in (3, 4):
                continue
            o_kinh(g, R(x, -150, 30, 38, 6), den_, 2.4, '#33504c')
        ob(g, R(-34, -152, 68, 88, 4), ['#8a5a34', '#5c3a20'], 2.6, kind='go')
        for q in (-17, 17):
            o_kinh(g, R(q - 10, -142, 20, 30, 3), den_, 2, '#33504c')
        for i in range(int(clamp(khach, 0, 9))):                                   # khách: bóng áo đơn giản đứng lan can
            x = (-300, 300, -262, 262, -226, 226, -200, 200, -318)[i]
            cc = ('#a8523f', '#5f7f9f', '#c9a04a', '#6f8f5a', '#8a6a94')[i % 5]
            ob(g, S([(x - 13, -64), (x - 12, -104), (x, -114), (x + 12, -104), (x + 13, -64)]), [shade(cc, .15), shade(cc, -.3)], 2)
            ob(g, O(x, -126, 10, 11.5), ['#e2b48c', '#c08f68'], 2)
            g.poly([(x - 10, -127), (x - 8, -136), (x, -139), (x + 8, -136), (x + 10, -127)], '#33271f', outline=False, smooth=True, shade_k=0)
        for s in (-1, 1):                                                          # lan can
            for y in (-100, -82):
                g.line([(s * 172, y), (s * 326, y)], 3.4, '#33504c')
                g.line([(s * 172, y), (s * 326, y)], 1.8, tr)
            for q in range(6):
                x = s * (176 + q * 30)
                g.line([(x, -66), (x, -101)], 4.2, '#33504c')
                g.line([(x, -66), (x, -101)], 2.2, tr)
        ob(g, L([(-184, -166), (184, -166), (174, -180), (-174, -180)]), [shade(c, .2), shade(c, -.2)], 2.8)      # mái boong
        # buồng lái giữa, cửa kính bốn phía, nhìn như nhau từ hai đầu
        ob(g, L([(-64, -180), (64, -180), (58, -258), (-58, -258)]), [shade(tr, .16), shade(tr, -.18)], 3)
        for x0, x1 in ((-52, -20), (-15, 15), (20, 52)):
            o_kinh(g, L([(x0, -202), (x1, -202), (x1 * .96, -246), (x0 * .96, -246)]), den_, 2.4, '#33504c')
        ob(g, L([(-74, -258), (74, -258), (62, -272), (-62, -272)]), [shade(c, .2), shade(c, -.2)], 2.8)
        for s in (-1, 1):                                                          # phao cứu sinh, xuồng con
            g.c.drawPath(O(s * 116, -200, 14, 14), g.stroke_paint('#2b2a28', 9.4))
            g.c.drawPath(O(s * 116, -200, 14, 14), g.stroke_paint('#e8804a', 6.6))
            g.line([(s * 116, -182), (s * 116, -178)], 3, '#33504c')
        cyl(g, L([(76, -180), (100, -180), (98, -262), (78, -262)]), '#d8c48a', 2.8)
        g.poly([(76.6, -232), (99.6, -232), (99, -246), (77.4, -246)], '#3b3f42', width=2, shade_k=0)
        if khoi > .02:
            smoke(g, 88, -268, 110, 20, a=.34 * khoi, wind=-50 if di >= 0 else 50)
        rod(g, (0, -272), (0, -356), 5, '#c9b58a')
        g.ellipse(0, -330, 5, 6, '#ffe9b0', width=1.8)
        net(g, [(-34, -300), (0, -318), (34, -300)], 3.4, '#c9b58a', 2)
        lac_ = 5 * math.sin(g.t * 3)
        ob(g, S([(2, -354), (24, -350 + lac_ * .4), (46, -354 + lac_), (45, -338 + lac_), (22, -335 + lac_ * .4), (2, -339)]), ['#e9dfc4', '#c7b98f'], 2)      # cờ đuôi vải mộc trơn
        for s in (-1, 1):
            g.line([(0, -352), (s * 326, -100)], 1.8, '#5b5f60', .8)
    if nuoc:                                                                       # nước liếm mạn, sóng mũi
        g.curve([(-330, 12), (-180, 18 + b * .4), (0, 14), (180, 18 - b * .4), (330, 12)], 5, '#cfe4e6', .55)
        k = clamp(abs(di) / 40)
        if k > .02:
            s = 1 if di > 0 else -1
            for i in range(3):
                f = (g.t * .8 + i / 3) % 1
                g.curve([(s * (344 - f * 60), 8 + f * 6), (s * (366 - f * 40), -6 + f * 10), (s * (388 - f * 20), 8 + f * 9)], 4, '#e9f3f3', .7 * k * (1 - f))


# ================================================================ Đàn thú dùng chung
@asset('HC-PRP-124', 'Ngựa nhỏ đứng, đi, phi và gặm cỏ, có yên hoặc thồ', era='MED', basis='ngựa thảo nguyên Mông Cổ vai cao 130–140 cm, bờm rậm, yên gỗ hai đầu cao, bàn đạp vòng; mau=\'trang\': ngựa trắng Camargue thế kỷ 20', w=430, h=372)
def ngua_nho(g, di=0., phi=0., cui=0., mau='hung', yen='yen', cuong=True, key=0):
    """Đầu về +x, gốc ở đất dưới bụng. di: quãng đi (px), bước khớp đất; phi: 1 phi nước đại (đẩy di chừng 900–1200 px/giây, đi bước 150–190); cui: 0..1 gặm cỏ.
    mau: 'hung', 'den', 'xam', 'trang'; yen: '' trần, 'yen', 'sach' thồ hai chồng sách. Người cưỡi: hông đặt ở (0, -282)."""
    c, b = {'hung': ('#a06a3e', '#2d221d'), 'den': ('#4a3f3c', '#1d1918'), 'xam': ('#9a9790', '#4d4a48'), 'trang': ('#e6e0d2', '#c9c0ac')}[mau]
    ngua(g, di, phi, cui, c, b, yen, key, chan_trang=mau == 'hung', cuong=cuong)


@asset('HC-PRP-125', 'Trâu nước đứng, đi, gặm cỏ và nằm nhai', era='MED', basis='trâu đầm lầy đồng bằng Bắc Bộ, sừng lưỡi liềm vắt ra sau, vệt trắng dưới họng, dây sẹo mũi; dùng được từ Trung cổ tới thế kỷ 20', w=460, h=314)
def trau_nuoc(g, di=0., nam=0., cui=0., thung=True, nghe_=False, key=0):
    """Đầu về +x, gốc ở đất dưới bụng. di: quãng đi (px, chừng 70–100 px/giây); nam: 0..1 nằm xuống nhai lại; cui: gặm cỏ; nghe_: nghé, nhỏ bằng 0,6 và sừng ngắn hơn hẳn không vẽ riêng. Trẻ chăn ngồi ở (-10, -240) khi đứng, (-10, -138) khi nằm."""
    if nghe_:
        with g.at(0, 0, scale=.6):
            trau(g, di / .6, nam, cui, '#77685c', key, False)
        return
    trau(g, di, nam, cui, key=key, thung=thung)


@asset('HC-PRP-126', 'Chó vện đứng, đi, chạy, ngồi và cuộn ngủ', era='CQ', basis='chó ta/chó cỏ Đông Á lông vện, đuôi lưỡi liềm, tai dựng, vai cao chừng 50 cm; dùng chung mọi thời kỳ', w=240, h=182)
def cho_ven(g, the='dung', di=0., chay=0., vay=.7, nghe=0., sua=0., mau='ven', key=0):
    """Đầu về +x, gốc ở đất. the: 'dung', 'ngoi', 'nam'. di: quãng đi (px); chay: 1 chạy; vay: vẫy đuôi; nghe: nghiêng đầu −1..1; sua: há miệng. mau: 'ven', 'vang', 'den'."""
    c, v = {'ven': ('#a9743f', '#3a281c'), 'vang': ('#d0a05a', '#c08e4a'), 'den': ('#4a4340', '#38322f')}[mau]
    cho_ta(g, the, di, chay, vay, nghe, sua, c, v, key)


@asset('HC-PRP-127', 'Mèo mướp ngồi, đi tới, đi lùi và nằm cuộn', era='MED', basis='mèo nhà lông mướp xám nâu, vằn chữ M trên trán; phóng 1,35 lần cho cỡ điện thoại; dùng chung mọi thời kỳ', w=170, h=146)
def meo(g, the='ngoi', di=0., duoi=.6, keu=0., mau='xam', key=0):
    """Đầu về +x, mặt quay ba phần tư, gốc ở sàn. the: 'ngoi', 'di' (di âm: đi lùi), 'nam'. duoi: ve đuôi; keu: 0..1 kêu. mau: 'xam', 'vang'."""
    c, v = {'xam': ('#a89878', '#4a4034'), 'vang': ('#d59a54', '#9a5c26')}[mau]
    meo_muop(g, the, di, duoi, keu, c=c, van=v, key=key)


@asset('HC-PRP-128', 'Gà trống, gà mái dẫn con và ổ trứng', era='MED', basis='gà ri chân nhỏ, trống đuôi cong ánh xanh, mái màu rơm; ổ rơm trong sọt tre; dùng chung mọi thời kỳ', w=360, h=136)
def dan_ga(g, chi='ca', mo=None, di=0., con=3, trung=4, key=0):
    """'ca': trống, mái, gà con và ổ trứng; 'trong','mai','o': từng món, gốc ở đất. mo: 0..1 cúi mổ (None: tự mổ từng nhịp); di: quãng đi (px); con: số gà con (0..5); trung: số trứng trong ổ (0..6)."""
    tu = lambda p: clamp(1.6 * math.sin(g.t * 1.7 + p) - .5) if mo is None else mo

    def o_(x):
        with g.at(x, 0):
            contact(g, 0, 1, 42, 5, .4)
            rom(g, 0, -20, 74, 24, 'ổ gà sau', '#d6b466', 20)
            for i in range(int(clamp(trung, 0, 6))):
                q = (-20, 0, 20, -10, 11, 0)[i]
                h = -26 if i < 3 else -31
                ob(g, S([(q - 9, h + 2), (q - 6, h - 9), (q, h - 13), (q + 6, h - 9), (q + 9, h + 2), (q, h + 7)]), ['#fbf2df', '#dcc3a0'], 1.8)
            p = L([(-42, -24), (42, -24), (33, 1), (-33, 1)])
            ob(g, p, ['#c99a55', '#8a6030'], 2.3)
            with g.clip(p):
                for i in range(4):
                    dash(g, [(-44, -20 + i * 7), (44, -20 + i * 7)], 4.6, 8, 5, shade('#c99a55', .24 if i % 2 else -.04))
            rom(g, 0, -20, 80, 12, 'ổ gà trước', '#e2c47a', 12)

    if chi == 'trong':
        ga(g, True, tu(0) if mo is not None else 0., di, key)
    elif chi == 'mai':
        ga(g, False, tu(key + 1.), di, key)
    elif chi == 'o':
        o_(0)
    else:
        with g.at(-66, 0):
            ga(g, True, 0. if mo is None else mo, di, key)
        with g.at(38, 0):
            ga(g, False, tu(2.2), di, key + 1)
        o_(134)
        for i in range(int(clamp(con, 0, 5))):
            ga_con(g, (84, 62, 0, -18, 104)[i], (6, 9, 8, 5, 8)[i], i)


@asset('HC-PRP-129', 'Lợn ủi ván đường, lật ra mảnh vỏ bạch dương', era='MED', basis='lợn nhà Trung cổ lưng gồ, bờm dựng, mõm dài; đường lát gỗ bổ đôi ở Novgorod và mảnh vỏ bạch dương khắc chữ nằm trong bùn; chữ là vạch', w=420, h=176)
def lon_ui(g, di=0., ui=.8, van=.6, manh_=1., duong=True, key=0):
    """Đầu về +x, gốc ở đất dưới bụng. ui: 0 đi thong thả … 1 chúi mõm ủi; van: 0..1 tấm ván trước mõm bị hất lên; manh_: mảnh vỏ bạch dương lộ dưới ván; duong=False: chỉ con lợn (đi được theo di)."""
    if duong:
        g_ = '#8a6a48'
        soft(g, L([(-210, 8), (210, 8), (210, 16), (-210, 16)]), a=.4, blur=6)
        ob(g, L([(-206, 0), (206, 0), (212, 15), (-212, 15)]), ['#5b4430', '#3a2a1e'], 2.4, kind='dat')
        for i in range(8):
            x = -204 + i * 51
            if i in (6,):                                                          # chỗ ván bật: hố bùn
                ob(g, R(x, -7, 52, 14, 2), ['#3f2d1f', '#251a12'], 2)
                if manh_ > .02:
                    with g.at(x + 26, 0, rot=-9, alpha=clamp(manh_)):
                        ob(g, L([(-23, -3), (-10, -8), (13, -9), (23, -5), (20, 3), (-19, 4)]), ['#f0dfb8', '#c9ae7a'], 1.8)
                        for q in range(6):
                            g.line([(-15 + q * 6, -4), (-13 + q * 6, 1)], 1.5, '#4a3322')
                continue
            ob(g, R(x, -8, 49, 13, 3), [shade(g_, .16 - .1 * (i % 2)), shade(g_, -.28)], 2.3, kind='go', rot=90)
            g.line([(x + 6, 5), (x + 44, 5)], 2, '#2a1d14', .8)
        with g.at(154, -4, rot=-34 * ease(clamp(van)) - 2 * math.sin(g.t * 6.5) * ui * van):
            ob(g, R(0, -10, 56, 13, 3), [shade(g_, .3), shade(g_, -.2)], 2.4, kind='go', rot=90)
            for q in (6, 26, 44):
                g.line([(q, 2), (q + 3, 7 + 3 * math.sin(q))], 3, '#3a2a1e', .8)
        r = rnd('bùn hất')
        if ui * van > .1:
            for i in range(7):
                f = (g.t * 1.05 + r.random()) % 1
                a = r.uniform(-2.4, -.9)
                g.ellipse(146 + 62 * f * math.cos(a), -8 + 74 * f * math.sin(a) + 78 * f * f, 3.6 * (1 - f * .5), 3, '#4a3626', outline=False, shade_k=0, alpha=.9 * (1 - f))
    with g.at(-14 if duong else 0, -7 if duong else 0):
        lon(g, di, ui, key=key)


@asset('HC-PRP-130', 'Con vẹt trên giá đậu tự chế', era='WW3', basis='vẹt đuôi dài xanh lục mỏ đỏ Đông Nam Á; phóng 1,5 lần; giá đậu bằng ống nước và quai xô trong ga trú ẩn, hư cấu', w=150, h=330)
def con_vet(g, noi=0., nghieng=.3, xoe=0., chi='ca', doi=0.):
    """'ca': vẹt đứng trên giá ống nước, có vòng đu và cóng hạt, gốc ở chân giá; 'vet': riêng con vẹt, gốc ở bàn chân (đặt lên vai, lên cành). noi: 0..1 mỏ mấp máy theo tiếng; nghieng: −1..1; xoe: xòe cánh; doi: 0..1 cóng hạt cạn."""
    if chi == 'vet':
        vet(g, noi, nghieng, xoe)
        return
    k = '#8d9a9c'
    contact(g, 0, 0, 58, 7, .42)
    for s in (-1, 1):
        ob(g, tube([(0, -26), (s * 26, -14), (s * 54, -2)], 11, 10), [shade(k, .22), shade(k, -.36)], 2.5)
    ob(g, tube([(0, -10), (0, -120), (0, -196)], 13, 13), [shade(k, .4), k, shade(k, -.44)], 2.7, (-7, 0), (7, 0))
    ob(g, R(-11, -34, 22, 17, 4), ['#c98a3a', '#8a5a1e'], 2.4)
    ob(g, R(-11, -206, 22, 18, 4), ['#c98a3a', '#8a5a1e'], 2.4)
    ob(g, tube([(-60, -206), (0, -206), (64, -206)], 11, 11), ['#b08a5c', '#6f5232'], 2.6, kind='go')      # thanh đậu bằng cán gỗ
    sw = 5 * math.sin(g.t * 1.2)
    for a, b, x0, x1 in ((7, '#2a2d2e', 0, 0), (4, '#c2c8c9', 0, 0)):                     # vòng đu từ quai xô
        g.curve([(-52, -208), (-50, -290), (0, -322), (50, -290), (52, -208)], a, b)
    ob(g, L([(42, -200), (66, -200), (62, -178), (46, -178)]), ['#d3a04a', '#8f6426'], 2.3)
    if doi < .95:
        g.ellipse(54, -200, 11, 4 * (1 - doi) + 1, '#e9cf8a', width=1.6, shade_k=0)
        r = rnd('hạt')
        for _ in range(int(8 * (1 - doi))):
            g.ellipse(54 + r.uniform(-8, 8), -202 + r.uniform(-2, 1), 2, 1.5, '#8a6a34', outline=False, shade_k=0)
    day(g, [(-46, -202), (-50 + sw * .3, -186), (-46 + sw, -168)], 3.4, '#c2453a', xoan=False)
    ob(g, O(-46 + sw, -162, 7, 7), ['#e4c47a', '#8f6a2c'], 2)                          # lục lạc
    with g.at(-6, -214):
        vet(g, noi, nghieng, xoe)
