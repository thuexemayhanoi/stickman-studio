"""Đạo cụ HC-PRP-071..100: Thế chiến I (Carnia, Flanders, Berlin, Samoa, Bandō) và Thế chiến II (Bắc Kỳ, Camargue, Leningrad, trại washi, Thượng Hải, Na Uy, Piraeus).

Quy ước: gốc (0, 0) ở điểm chạm sàn giữa vật, y âm là lên trên; người lớn cao khoảng 330, nên 2 đơn vị ≈ 1 cm.
Vật cầm tay (held=True): gốc ở lòng bàn tay, thân vật tự buông theo trọng lực qua `thang`. Nhiều mã có tham số `chi`: chỉ vẽ một món trong bộ để nhân vật cầm.
Chữ viết tay chỉ là vạch; ngoại lệ đúng nội dung phim: chữ rời trên biển hiệu, chữ số trên bao và thẻ, đầu cột sổ cái. Vật nhỏ được phóng 1,3–1,8 lần, ghi trong docstring.
"""
from ...core.registry import asset
from .kit_a_prpa import *


# ================================================================ Carnia 1916
_QUAI_DEO = [(44, -138), (60, -152), (80, -148), (90, -124), (86, -94), (66, -74), (40, -70)]        # quai vòng qua vai, nhìn ngang


@asset('HC-PRP-071', 'Gùi đan gerla có quai da', era='WW1', basis='gùi nan gerla của nữ phu gùi (portatrici) vùng Carnia, Ý, 1915–1917; sức chở 30–40 kg', w=138, h=210)
def gui_gerla(g, hang=('banh', 'len', 'thu'), khan=False, deo=False, tuyet=0., nang=0., lop='ca'):
    """Mặc định đứng trên đất, gốc ở đáy, mặt lưng có quai da quay về +x. deo=True: gốc ở vai người đeo (gùi nằm phía sau, −x, miệng ngang vai, quai vòng trước vai); vẽ lop='sau' (gùi) trước người rồi lop='truoc' (quai) sau người.
    hang: món trong gùi ('banh', 'len', 'thu', 'chan'), () là gùi rỗng; khan: phủ vải dầu buộc dây; tuyet: 0..1 tuyết đọng; nang: nhún theo bước (px)."""
    c = '#b88a4e'
    g.c.save()
    if deo:
        g.c.translate(-62, 146 + nang)
        g.c.rotate(-3)
        if lop == 'truoc':
            net(g, _QUAI_DEO, 9, '#7a4a2c', 3.4)
            g.c.restore()
            return
    else:
        contact(g, 0, 0, 44, 6, .42)
    rt, rb, h = 64., 27., 158.
    e = 14.

    def R_(v):
        return lerp(rb, rt, v ** .82)
    ob(g, O(0, -h, rt, e), [shade(c, -.55), shade(c, -.35)], 2.6)
    # hàng nhô khỏi miệng
    if khan:
        v = '#5d5a48'
        ob(g, S([(-64, -h + 4), (-58, -h - 22), (-22, -h - 44), (20, -h - 42), (56, -h - 20), (64, -h + 4), (30, -h + 16), (-30, -h + 16)]), [shade(v, .24), shade(v, -.24)], 2.6, kind='min', a=.35)
        nep(g, [(-40, -h - 26), (-34, -h - 6), (-40, -h + 10)], 3, v)
        nep(g, [(14, -h - 40), (18, -h - 14), (10, -h + 12)], 3, v)
    else:
        with g.clip(cut(skia.Path().addRect(skia.Rect.MakeLTRB(-120, -h - 120, 120, -h + 6)))):
            if 'chan' in hang:
                vai(g, [(-52, -h + 10), (-56, -h - 26), (-20, -h - 34), (6, -h - 24), (4, -h + 10)], '#7d7f86', 2.4)
                g.line([(-54, -h - 12), (4, -h - 10)], 5, '#d8d2c2', .9)
            if 'thu' in hang:
                for i, (x, rot) in enumerate(((22, 9), (30, 17), (15, 3))):
                    with g.at(x, -h - 14, rot=rot):
                        ob(g, R(-19, -34, 38, 50, 1), ['#f3e8c9', '#cdb98a'], 2)
                        g.line([(-14, -22), (12, -22)], 2, MUC, .7)
                        g.line([(-14, -14), (4, -14)], 2, MUC, .7)
                        g.rect(7, -32, 9, 11, '#a8322a', outline=False, shade_k=0)
                with g.at(24, -h - 12, rot=9):
                    g.line([(-22, 0), (24, 0)], 4.4, '#7a5a3a')
            if 'banh' in hang:
                for x, y, r in ((-30, -h - 13, 27), (4, -h - 8, 24)):
                    b = '#b87a3e'
                    ob(g, O(x, y, r, r * .82), [shade(b, .30), shade(b, -.34)], 2.6, kind='dat', a=.4)
                    for q in (-8, 0, 8):
                        g.curve([(x + q - 5, y - r * .5), (x + q, y - r * .26), (x + q + 5, y - r * .5)], 3, '#efd6a4', .9)
            if 'len' in hang:
                x, y, r = 44, -h - 7, 17
                l = '#8a3b3a'
                ob(g, O(x, y, r, r), [shade(l, .28), shade(l, -.28)], 2.4)
                with g.clip(O(x, y, r, r)):
                    for q in range(-3, 4):
                        g.curve([(x - 18, y + q * 6), (x, y + q * 6 - 7), (x + 18, y + q * 6 + 2)], 1.8, shade(l, .5), .7)
                        g.curve([(x + q * 6, y - 18), (x + q * 6 + 6, y), (x + q * 6, y + 18)], 1.8, shade(l, -.5), .5)
    p = skia.Path()
    p.moveTo(-rt, -h)
    p.quadTo(-rt * .86, -h * .42, -rb, -4)
    p.quadTo(0, 8, rb, -4)
    p.quadTo(rt * .86, -h * .42, rt, -h)
    p.arcTo(skia.Rect.MakeLTRB(-rt, -h - e, rt, -h + e), 0, 180, False)
    p.close()
    cyl(g, p, c, 2.8, hi=.28, lo=-.46)
    with g.clip(p):                                                                # nan đan lóng mốt
        n = 13
        for j in range(12):
            y = -h + 16 + j * (h - 20) / 11
            v = clamp(-y / h)
            r = R_(v)
            for i in range(n):
                a0, a1 = -math.pi / 2 + math.pi * i / n, -math.pi / 2 + math.pi * (i + 1) / n
                if (i + j) % 2:
                    continue
                x0, x1 = r * math.sin(a0), r * math.sin(a1)
                g.line([(x0, y + e * .8 * math.cos(a0)), (x1, y + e * .8 * math.cos(a1))], 6.6, shade(c, -.60), .9)
                g.line([(x0, y + e * .8 * math.cos(a0) - .8), (x1, y + e * .8 * math.cos(a1) - .8)], 4.2, shade(c, .24), .95)
        for i in range(1, n):                                                      # nan dọc
            a = -math.pi / 2 + math.pi * i / n
            g.curve([(rt * math.sin(a), -h + e * math.cos(a)), (R_(.45) * math.sin(a), -h * .45 + e * .8 * math.cos(a)), (rb * math.sin(a), e * .3 * math.cos(a))], 2.2, shade(c, -.5), .65)
    q = skia.Path()
    q.addArc(skia.Rect.MakeLTRB(-rt, -h - e, rt, -h + e), 0, 180)
    g.c.drawPath(q, g.stroke_paint(shade(c, -.68), 11))
    g.c.drawPath(q, g.stroke_paint(shade(c, .12), 7.4))
    dots(g, [(-rt + 4, -h + 4), (-rt * .5, -h + e * .87), (0, -h + e), (rt * .5, -h + e * .87), (rt - 4, -h + 4)], 3, 9, shade(c, -.45), .8)
    da = '#7a4a2c'                                                                 # quai da
    if deo:
        if lop == 'ca':
            net(g, _QUAI_DEO, 9, da, 3.4)
    else:                                                                          # mặt lưng: hai vòng quai như ba lô, chùng xuống
        ob(g, R(-34, -h + 20, 68, 13, 3), [shade(da, .2), shade(da, -.24)], 2.4)
        for k in (-1, 1):
            soft(g, S([(k * 12, -h + 34), (k * 40, -h + 60), (k * 40, -56), (k * 18, -30), (k * 30, -58), (k * 30, -h + 62)]), '#1c130c', .34, 5)
            net(g, [(k * 21, -h + 28), (k * 42, -h + 52), (k * 47, -72), (k * 37, -38), (k * 17, -22)], 11, shade(da, .04 * k), 3.2)
            g.curve([(k * 23, -h + 32), (k * 41, -h + 54), (k * 45, -72)], 1.6, shade(da, .5), .6)
            ob(g, R(k * 46 - 9, -78, 18, 15, 2), ['#e0bd6c', '#80632f'], 2.2)
            g.line([(k * 46, -76), (k * 46, -65)], 2.4, '#4a3718')
        dots(g, [(-28, -h + 26.5), (28, -h + 26.5)], 2.2, 5, '#e0bd6c')
    if tuyet:
        ob(g, S([(-62, -h + 2), (-44, -h - 9 - 10 * tuyet), (0, -h - 6 - 12 * tuyet), (46, -h - 8 - 8 * tuyet), (62, -h + 2), (20, -h + 10), (-24, -h + 9)]), ['#ffffff', '#d5dde4'], 2, a=0)
    g.c.restore()


def _bia_go(g, x, y, s=1., key='bia', ngay=0., rot=0., tuyet=0., mai=True, coc=True, moi=0.):
    """Một tấm bia gỗ: cọc, ván tên, mái che hai tấm; chân ở (x, y), cao 150·s. Tên là vạch đậm; dòng ngày để trống trong khung kẻ. ngay: 0..1 ngày được viết vào."""
    c = mix('#b08a5e', '#d8b886', moi)
    with g.at(x, y, rot=rot, scale=s):
        if coc:
            ob(g, L([(-7, 4), (7, 4), (7, -128), (-7, -128)]), [shade(c, -.05), shade(c, -.38)], 2.4, kind='go', a=.45)
        ob(g, R(-52, -112, 104, 62, 2), [shade(c, .32), shade(c, -.06)], 2.8, kind='go', rot=90, a=.5)
        q = quad((-52, -112), (52, -112), (52, -50), (-52, -50))
        r = rnd(key)
        for v, w, dai in ((.20, 5., r.uniform(.66, .82)), (.44, 5., r.uniform(.5, .8))):          # tên và họ
            u = .5 - dai / 2
            while u < .5 + dai / 2 - .04:
                d = r.uniform(.05, .12)
                g.line([q(u, v), q(min(u + d, .5 + dai / 2), v)], w, '#2a1d17', .95)
                u += d + .045
        g.c.drawPath(L([q(.16, .66), q(.84, .66), q(.84, .90), q(.16, .90)]), g.stroke_paint('#5b4029', 1.8, .8))        # ô ngày còn trống
        if ngay:
            for u in (.24, .44, .64):
                if u - .2 < .68 * ngay:
                    g.line([q(u, .78), q(u + .11, .78)], 4.2, '#2a1d17', .95)
        if mai:                                                                    # mái che kiểu vùng núi
            for k in (-1, 1):
                ob(g, L([(0, -146), (k * 64, -112), (k * 60, -104), (0, -135)]), [shade(c, .06), shade(c, -.34)], 2.6, kind='go', rot=90 - k * 28, a=.45)
            if tuyet:
                ob(g, S([(-60, -114), (-30, -134 - 7 * tuyet), (0, -150 - 10 * tuyet), (30, -134 - 7 * tuyet), (60, -114), (28, -128), (0, -143), (-28, -128)]), ['#ffffff', '#d5dde4'], 2, a=0)
        for u in (.06, .94):
            g.ellipse(*q(u, .12), 2.2, 2.2, '#3a3a3e', outline=False, shade_k=0)


@asset('HC-PRP-072', 'Kiện gỗ dài niêm phong sáp đỏ', era='WW1', basis='hòm gỗ thông hậu cần quân đội Ý 1916, chằng thừng, đòn khiêng; niêm sáp đỏ in hình trừu tượng', w=432, h=116)
def kien_go(g, treo=False, vo=0., he=0., mo=0., don=True, lac=1.):
    """Mặc định đặt đất, đòn xỏ sẵn trong quai thừng, gốc ở sàn giữa kiện. treo=True: gốc ở giữa đòn trên vai hai người khiêng (hai vai ở x = ±176), kiện đung đưa bên dưới.
    vo: 0 niêm nguyên … 1 sáp nứt đôi; he: 0..1 nắp vênh một khe, thấy gỗ viết chữ bên trong; mo: 0..1 nắp gỡ hẳn, lộ chồng bia gỗ."""
    c = '#a8865a'
    w, h, d, e = 296., 62., 46., 26.
    g.c.save()
    if treo:
        rod(g, (-206, 0), (206, 0), 12, '#8a6440')
        for x in (-206, 206):
            g.ellipse(x, 0, 5, 6.6, '#d2a873')
        g.c.rotate(1.6 * lac * math.sin(g.t * 1.7))
        g.c.translate(-14, 176)
    else:
        contact(g, 10, 0, 176, 9, .42)
    x0 = -w / 2
    T, U, V = hop(g, x0, 0, w, h, d, e, c, 2.8)
    for v in (.34, .67):                                                           # ván ghép
        g.line([T(0, v), T(1, v), V(1, v)], 2, shade(c, -.55), .8)
    for u in (.09, .91):                                                           # nẹp hai đầu
        ob(g, L(manh(T, u - .035, -.02, u + .035, 1.)), [shade(c, .2), shade(c, -.16)], 2.4, kind='go', a=.4)
        dots(g, [T(u, .16), T(u, .9)], 4, 20, '#4a4038')
    k = ease(clamp(mo))
    if mo > .02 or he > .02:
        ob(g, L(manh(U, .02, .05, .98, .95)), ['#33231a', '#5b4029'], 2)
        for i in range(4):                                                         # chồng bia nằm trong hòm
            u0 = .06 + i * .23
            ob(g, L(manh(U, u0, .16 + .05 * (i % 2), u0 + .21, .86)), ['#e2c394', '#b8935e'], 2.2, kind='go', rot=90)
            qq = quad(U(u0, .16), U(u0 + .21, .16), U(u0 + .21, .86), U(u0, .86))
            g.line([qq(.14, .34), qq(.8, .34)], 3.4, '#2a1d17', .9)
            g.line([qq(.2, .6), qq(.66, .6)], 3.4, '#2a1d17', .9)
    venh = 9 * ease(clamp(he))
    with g.at(-30 * k, -34 * k - 2, rot=-9 * k):
        with g.at(x0 - 3, -h, rot=0):
            g.c.save()
            g.c.rotate(-venh * .42)
            N = 10.
            ob(g, L([(0, -N), (w + 6, -N), (w + 6, 0), (0, 0)]), [shade(c, .28), shade(c, .0)], 2.6, kind='go', rot=90, a=.45)
            ob(g, L([(w + 6, -N), (w + 6 + d, -e - N), (w + 6 + d, -e), (w + 6, 0)]), [shade(c, -.1), shade(c, -.34)], 2.4)
            nap = L([(0, -N), (w + 6, -N), (w + 6 + d, -e - N), (d, -e - N)])
            ob(g, nap, [shade(c, .40), shade(c, .14)], 2.8, kind='go', rot=90, a=.5)
            for q in (.36, .68):
                g.line([(d * q, -N - e * q), (w + 6 + d * q, -N - e * q)], 1.8, shade(c, -.5), .7)
            g.c.restore()
    thung = '#b58c52'
    if mo < .3:                                                                    # thừng buộc và niêm sáp
        for u in (.24, .76):
            a = T(u, 0)
            pts = [(a[0] + d, -h - e - 12), (a[0], -h - 13), (a[0], -1)]
            day(g, [pts[0], ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2), pts[1]], 6.4, thung)
            day(g, [pts[1], (a[0] - .6, -h * .5), pts[2]], 6.4, thung)
        for u in (.24, .76):
            x, y = T(u, .30)
            if vo < .5:
                for q in (-7, 7):
                    g.poly([(x + q - 4, y + 4), (x + q + 5, y + 4), (x + q + q * .5 + 3, y + 30), (x + q + q * .5 - 5, y + 27)], '#e9dcc0', width=1.6)
                trien(g, x, y, 17, '#b3261e', 1)
            else:
                for q, rot in ((-1, -16), (1, 14)):
                    with g.at(x + q * 5, y + (4 if q > 0 else 0), rot=rot):
                        with g.clip(L([(0, -30), (q * 30, -30), (q * 30, 30), (-q * 4, 30), (q * 5, 8), (-q * 4, -6)])):
                            trien(g, 0, 0, 17, '#b3261e', 1)
                g.line([(x - 3, y - 15), (x + 4, y - 4), (x - 4, y + 5), (x + 3, y + 16)], 2.8, '#2a0d0a')
    if treo:
        for u in (.24, .76):
            a = T(u, 0)
            day(g, [(a[0] + d * .5, -h - 24), (a[0] + d * .45, -h - 66), ((a[0] + d * .45) * .96 + 8, -176)], 7, thung)
            nut(g, (a[0] + d * .45) * .96 + 8, -172, .9, thung, tua=False)
    elif don and mo < .3:
        for u in (.24, .76):
            a = T(u, 0)
            net(g, [(a[0] + d * .3, -h - 20), (a[0] + d * .3 - 9, -h - 46), (a[0] + d * .3 + 9, -h - 46), (a[0] + d * .3 + 2, -h - 20)], 6, thung, 3)
        rod(g, (-206, -h - 36), (214, -h - 42), 11, '#8a6440')
        g.ellipse(214, -h - 42, 4.6, 6.4, '#d2a873')
    g.c.restore()


@asset('HC-PRP-073', 'Tấm bia gỗ viết tên, chừa trống ngày', era='WW1', basis='bia mộ gỗ quân đội có mái che ở nghĩa trang núi Timau, Carnia, 1916; tên là vạch, dòng ngày để trống', w=402, h=200)
def bia_go(g, so_=5, chong=3, ngay=0., tuyet=0., chi='ca'):
    """'ca': một tấm lớn cắm trước, hàng bia lùi dần phía sau và chồng bia chưa dựng bên phải, gốc ở đất dưới tấm lớn. 'mot': riêng một tấm nằm trong tay, gốc giữa ván (không cọc).
    so_: tổng số tấm đã cắm (1..9); chong: số tấm còn nằm chồng; ngay: 0..1 dòng ngày được viết vào; tuyet: 0..1 tuyết phủ mái và mô đất."""
    if chi == 'mot':
        _bia_go(g, 0, 62, .92, 'bia 0', ngay, 0, 0, mai=False, coc=False, moi=.5)
        return
    for i in range(min(8, int(so_) - 1) - 1, -1, -1):
        s = (.78, .74, .56, .54, .52, .42, .40, .39)[i]
        x = (-118, 88, -56, 34, 150, -150, -14, 92)[i]
        y = (-14, -18, -38, -40, -36, -54, -56, -54)[i]
        contact(g, x, y, 40 * s, 5 * s, .3)
        _bia_go(g, x, y, s, f'bia {i + 1}', 0., (-2, 1.5, 1, -1.5, 2, 1, 0, -1)[i], tuyet)
        mo_dat(g, x, y + 2, 30 * s, 9 * s, '#e9eef2' if tuyet > .5 else '#6d5a44', f'mô bia{i}', 3)
    contact(g, 0, 0, 64, 7, .38)
    _bia_go(g, 0, 0, 1.36, 'bia 0', ngay, -1, tuyet, moi=.35)
    mo_dat(g, 0, 5, 50, 17, '#e9eef2' if tuyet > .5 else '#6d5a44', 'mô bia lớn', 9)
    if chong:
        contact(g, 164, 6, 62, 6, .36)
        for i in range(int(chong)):
            with g.at(164 + (i % 2) * 5, 4 - i * 13, rot=(-2, 2, -1, 1)[i % 4]):
                ob(g, L([(-56, 0), (54, 0), (62, -8), (-46, -8)]), ['#d8b886', '#b8935e'], 2.2, kind='go', rot=90)
                ob(g, R(-56, 0, 110, 7, 1), ['#b8935e', '#7d5e3a'], 2.2, kind='go', rot=90)


# ================================================================ Flanders 1919
@asset('HC-PRP-074', 'Bình đồng làm từ vỏ đạn, bốn mặt khắc chữ', era='WW1', basis='bình đồng thủ công (trench art) do phu thợ Hoa ở Flanders 1919 chạm từ ống đồng phế thải; phóng 1,7 lần; hoa văn và chữ là vạch', w=118, h=228)
def binh_dong(g, xoay=0., hoa='nhua', cau=4, vong=0., boc=False, moi=0.):
    """Gốc ở đáy. xoay: 0..4 vòng bốn mặt (0 cành lê, 1–3 ba câu chữ, mặt cuối trống nếu cau<4); hoa: 'nhua' hoa giả bạc màu, 'le' cành hoa lê, None; vong: 0..1 bình nhấc sang bên để lộ vòng gỗ sáng dưới đáy; boc: bọc vải gửi đi; moi: đồng mới sáng."""
    c = mix('#b0813a', '#d9a84a', clamp(moi))
    if vong:
        g.ellipse(0, -1, 40, 9, '#e0bd8a', outline=False, shade_k=0, alpha=.85 * clamp(vong))
        g.c.drawPath(O(0, -1, 40, 9), g.stroke_paint('#7a5a38', 1.8, .7 * clamp(vong)))
        g.c.translate(98 * ease(clamp(vong)), 0)
    contact(g, 0, 0, 42, 6, .42)
    if boc:
        v = '#b9a78a'
        p = S([(-44, 0), (-50, -40), (-40, -90), (-20, -118), (-8, -124), (-22, -146), (0, -136), (22, -148), (8, -124), (22, -116), (42, -88), (50, -38), (44, 0), (0, 7)])
        ob(g, p, [shade(v, .24), shade(v, -.26)], 2.8, kind='min', a=.4)
        for q in (-24, 4, 26):
            nep(g, [(q * .3, -118), (q, -70), (q * 1.1, -6)], 3, v)
        for q in (0, 5):
            g.line([(-15, -121 + q), (15, -120 + q)], 5, '#4a3622')
            g.line([(-15, -121 + q), (15, -120 + q)], 2.8, '#c9a468')
        ob(g, L([(-24, -78), (26, -82), (28, -44), (-22, -40)]), ['#f3e8c9', '#cdb98a'], 2)
        dong_chu(g, quad((-24, -78), (26, -82), (28, -44), (-22, -40)), 3, 'địa chỉ', 2.4, MUC, .85, .12, .88, .24, .76)
        return
    if hoa:
        sw = 1.4 * math.sin(g.t * .9)
        for i, (x, y) in enumerate(((-34, -196), (-8, -212), (22, -204), (42, -178), (-46, -168), (6, -178))):
            if hoa == 'le':
                net(g, [(0, -112), (x * .4, -146), (x + sw, y)], 3.6, '#5b4632', 2.2)
            else:
                g.curve([(0, -112), (x * .4, -146), (x + sw, y)], 4, '#3f5a44')
        for i, (x, y) in enumerate(((-34, -196), (-8, -212), (22, -204), (42, -178), (-46, -168), (6, -178))):
            cc = '#fbf4ee' if hoa == 'le' else ('#c9a3a0', '#b9b2a0', '#c2ab84')[i % 3]
            r = 12. if hoa == 'le' else 14.
            for a in range(5):
                t = a * TAU / 5 + i
                g.ellipse(x + sw + r * .62 * math.cos(t), y + r * .62 * math.sin(t), r * .56, r * .5, cc, outline=shade(cc, -.55), width=1.6, shade_k=.05)
            g.ellipse(x + sw, y, r * .32, r * .32, '#d9b45e' if hoa != 'le' else '#a8504a', outline=False, shade_k=0)
        for x, y, rot in ((-26, -146, 30), (28, -150, -34), (-6, -156, 8)):
            g.poly([(x, y + 12), (x - 9, y), (x + rot * .3, y - 15), (x + 9, y + 1)], '#6f8a5a' if hoa == 'le' else '#6b7a68', smooth=True, width=1.8)
    than = S([(-36, 0), (-39, -8), (-36, -20), (-33, -36), (-32, -86), (-34, -98), (-27, -106), (-30, -116), (-39, -124), (0, -128), (39, -124), (30, -116), (27, -106), (34, -98), (32, -86), (33, -36), (36, -20), (39, -8), (36, 0), (0, 5)])
    ob(g, O(0, -124, 38, 7), [shade(c, -.62), shade(c, -.4)], 2.2)
    cyl(g, than, c, 2.8, hi=.46, lo=-.52)
    with g.clip(than):
        mieng = O(0, -124, 32, 5)
        g.c.drawPath(mieng, g.paint(shade(c, -.68)))
        for yy in (-24, -92):
            g.curve([(-36, yy), (0, yy + 6), (36, yy)], 3, shade(c, -.55), .9)
            g.curve([(-36, yy - 3), (0, yy + 3), (36, yy - 3)], 1.6, shade(c, .6), .8)
        for i in range(9):                                                         # gờ múi cổ và chân
            x = -30 + i * 7.5
            g.line([(x, -8), (x * .92, -20)], 2, shade(c, -.5), .7)
            g.line([(x * .9, -98), (x * .82, -106)], 2, shade(c, -.5), .7)
        for m in range(4):                                                         # bốn mặt khắc quay quanh trục
            a = (m - xoay) * math.pi / 2
            if math.cos(a) < .05:
                continue
            x, w = 32 * math.sin(a), 21 * math.cos(a)
            q = quad((x - w, -86), (x + w, -86), (x + w, -30), (x - w, -30))
            g.c.drawPath(L([q(0, 0), q(1, 0), q(1, 1), q(0, 1)]), g.stroke_paint(shade(c, -.5), 1.8, .8))
            if m == 0:                                                             # cành lê: một nhánh cong, lá và một quả to
                k = math.cos(a)
                g.curve([q(.10, .16), q(.44, .12), q(.70, .24), q(.92, .12)], 4, shade(c, -.68))
                g.curve([q(.10, .14), q(.44, .10), q(.70, .22), q(.92, .10)], 1.4, shade(c, .6))
                for u, v, r_ in ((.22, .30, 30), (.78, .42, -34), (.90, .30, 20), (.36, .02, -20)):
                    X, Y = q(u, v)
                    with g.at(X, Y, rot=r_):
                        g.poly([(0, -8), (4.6 * k, 0), (0, 8), (-4.6 * k, 0)], shade(c, .22), smooth=True, width=1.6, outline=shade(c, -.66))
                X, Y = q(.48, .60)
                g.curve([(X, Y - 14), (X + 2 * k, Y - 21), q(.52, .17)], 2.6, shade(c, -.66))
                g.poly([(X, Y - 15), (X + 5 * k, Y - 8), (X + 11 * k, Y + 4), (X + 9 * k, Y + 14), (X, Y + 17), (X - 9 * k, Y + 14), (X - 11 * k, Y + 4), (X - 5 * k, Y - 8)], shade(c, .34), smooth=True, width=2.2, outline=shade(c, -.68))
                g.curve([(X - 5 * k, Y + 2), (X - 4 * k, Y + 10)], 2.2, '#fff3cf', .7)
            elif m < cau or cau >= 4:
                cot_chu(g, q, 2, f'bình{m}', 2.8, shade(c, -.68), .95, .95, 5, .14, .86, .1, .92)
    g.curve([(-24, -110), (-27, -60), (-28, -12)], 4.4, '#fff3cf', .55)


@asset('HC-PRP-075', 'Bát xúp men xanh đặt dưới gốc cây', era='WW1', basis='bát sắt tráng men xanh sứt miệng của nông dân Flanders 1919 và gốc lê già đốn thấp; bát phóng 1,5 lần', w=352, h=382)
def bat_men(g, goc=True, day_=.85, hoi=1., nhim=0., mua=0., hoa=0.):
    """Gốc ở đất ngay dưới bát. goc=False: chỉ bát (để bưng, gốc ở đáy bát). day_: 0..1 mức xúp; hoi: 0..1 hơi nóng; nhim: 0..1 con nhím bò tới bên bát; mua: tờ lá rụng quanh gốc; hoa: 0..1 cây nở hoa lê."""
    if goc:
        c = '#6d5a48'
        contact(g, -56, -5, 118, 10, .36)
        g.c.save()
        g.c.translate(-58, -16)
        # cành phụ phía sau rồi thân
        for pts, w0, w1 in (([(14, -196), (58, -244), (74, -300), (110, -344)], 34, 7), ([(-10, -190), (-48, -236), (-92, -258), (-118, -308)], 36, 7), ([(70, -286), (52, -322), (58, -352)], 13, 4), ([(-84, -252), (-78, -300), (-60, -332)], 14, 4), ([(96, -326), (128, -322), (146, -334)], 9, 3), ([(-104, -278), (-136, -276), (-150, -290)], 10, 3)):
            ob(g, tube(pts, w0, w1), [shade(c, .12), shade(c, -.34)], 2.6, kind='go', a=.5)
        than = S([(-92, 12), (-62, -10), (-46, -40), (-42, -96), (-48, -150), (-34, -204), (0, -190), (30, -208), (42, -156), (34, -96), (42, -44), (60, -12), (104, 10), (52, 14), (22, 4), (-4, 16), (-40, 6)])
        cyl(g, than, c, 3, hi=.24, lo=-.5, kind='go', a=.7)
        with g.clip(than):
            for x0, x1, x2 in ((-30, -26, -44), (-10, -14, -8), (12, 8, 20), (28, 22, 44)):
                g.curve([(x0, -196), (x1, -100), (x2, 4)], 3.4, shade(c, -.55), .7)
                g.curve([(x0 + 3, -190), (x1 + 3, -100), (x2 + 3, 4)], 1.5, shade(c, .35), .5)
            g.ellipse(-8, -118, 13, 18, '#2c211b', outline=False, shade_k=0)
            g.c.drawPath(O(-8, -118, 17, 23), g.stroke_paint(shade(c, .22), 4, .8))
        z = rnd('lá lê')
        for x, y in ((110, -344), (74, -300), (146, -334), (58, -352), (-118, -308), (-60, -332), (-150, -290), (-92, -262), (100, -322), (66, -272), (-78, -296)):
            for _ in range(4):
                a, b = x + z.uniform(-18, 18), y + z.uniform(-16, 14)
                rr = z.uniform(0, 180) + 5 * math.sin(g.t * 1.3 + a)
                if hoa > .3 and z.random() < hoa:
                    for q in range(5):
                        t = q * TAU / 5
                        g.ellipse(a + 5 * math.cos(t), b + 5 * math.sin(t), 4.6, 4.2, '#fdf6f0', outline='#a08a86', width=1.2, shade_k=0)
                    g.ellipse(a, b, 2.6, 2.6, '#c98a6a', outline=False, shade_k=0)
                else:
                    g.ellipse(a, b, 9, 5, ('#7d8a4a', '#94944a', '#64783e')[int(z.random() * 3)], outline='#33391f', width=1.6, shade_k=.1, rot=rr)
        g.c.restore()
        for i in range(int(6 + 8 * mua)):
            q = rnd(f'lá rụng{i}')
            g.ellipse(q.uniform(-170, 130), q.uniform(-6, 14), 8, 3.6, q.choice(('#a08a3a', '#8a6a34', '#7d8a4a')), outline='#4a3a1c', width=1.4, shade_k=0, rot=q.uniform(-30, 30))
        grass(g, -170, -108, 4, 20, '#66703f', 'cỏ gốc lê', 16)
        grass(g, 58, 100, 4, 16, '#66703f', 'cỏ gốc lê 2', 9)
    contact(g, 0, 0, 40, 6, .44)
    x = '#3f6f94'

    def rau(q):
        for a, b, cc in ((-18, 1, '#c96a34'), (8, 3, '#d9b45e'), (22, -1, '#c96a34'), (-4, -3, '#7d9a4a')):
            q.ellipse(a, b, 5, 3, cc, outline=shade(cc, -.5), width=1.2, shade_k=0)
    bat_tron(g, 0, 0, 50, 40, x, ('#e0b96a', '#b07a34') if day_ > .04 else None, day_, det=.25, kind=None, dem=rau if day_ > .4 else None, chan_=.5)
    e = 12.5
    q = skia.Path()
    q.addArc(skia.Rect.MakeLTRB(-50, -40 - e, 50, -40 + e), 0, 180)
    g.c.drawPath(q, g.stroke_paint('#1d2a38', 5.4))
    g.poly([(18, -30), (22, -42), (38, -39), (36, -28), (27, -24)], '#2b2420', outline=False, smooth=True, shade_k=0)     # chỗ sứt men lộ sắt
    g.poly([(-36, -10), (-30, -17), (-24, -10), (-30, -5)], '#2b2420', outline=False, smooth=True, shade_k=0)
    g.curve([(-40, -30), (-38, -18), (-28, -7)], 4, '#c9e2f0', .6)
    if hoi and day_ > .3:
        steam(g, 0, -50, 84, 15, a=.6 * hoi, n=7, key='xúp', sway=10)
    if nhim > .02:                                                                 # nhím: mũi hếch vào bát
        k = ease(clamp(nhim))
        X = lerp(250, 118, k)
        b = 1.6 * abs(math.sin(g.t * 5)) if nhim < .98 else .8 * math.sin(g.t * 2.2)
        contact(g, X, 4, 34, 4, .36)
        with g.at(X, 5 - b, scale=1.35):
            for s in (-14, 12):
                g.ellipse(s, -2, 6, 3.6, '#4a3a30')
            ob(g, S([(-26, -6), (-42, -14), (-47, -12), (-41, -5), (-24, -1)]), ['#d2b08a', '#9c7a58'], 2)
            g.ellipse(-47, -13, 3, 2.6, '#1c1512', outline=False, shade_k=0)
            g.ellipse(-33, -14, 2.2, 2.4, '#1c1512', outline=False, shade_k=0)
            pts = []
            for i in range(17):
                t = math.pi * (1 - i / 16) * .98 + .06
                r = 34 if i % 2 else 27
                pts.append((r * math.cos(t) + 2, -4 - r * .82 * math.sin(t)))
            ob(g, L([*pts, (30, 0), (-24, 0)]), ['#7d6650', '#3f3128'], 2.4)
            for i in range(14):
                t = rnd(f'gai{i}')
                a, r = t.uniform(.3, 2.8), t.uniform(8, 22)
                xx, yy = r * math.cos(a), -5 - r * .8 * math.sin(a)
                g.line([(xx, yy), (xx * 1.22 + 2, yy * 1.18 - 4)], 2, '#d9c4a0', .8)


# ================================================================ Berlin 1916–1917
_NET = {  # chữ khối: các nét trong ô 0..1 × 0..1
    'K': [[(0, 0), (0, 1)], [(1, 0), (.06, .56)], [(.32, .42), (1, 1)]], 'O': 'tron', 'L': [[(0, 0), (0, 1), (.92, 1)]], 'N': [[(0, 1), (0, 0), (1, 1), (1, 0)]], 'I': [[(.5, 0), (.5, 1)]],
    'A': [[(0, 1), (.5, 0), (1, 1)], [(.2, .66), (.8, .66)]], 'W': [[(0, 0), (.24, 1), (.5, .22), (.76, 1), (1, 0)]], 'R': [[(0, 1), (0, 0), (.62, 0), (.96, .14), (.96, .40), (.62, .54), (0, .54)], [(.46, .54), (1, 1)]],
    'E': [[(1, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.8, .5)]], 'V': [[(0, 0), (.5, 1), (1, 0)]], 'G': [[(1, .16), (.76, 0), (.24, 0), (0, .2), (0, .8), (.24, 1), (.8, 1), (1, .82), (1, .54), (.56, .54)]]}


def _chu_khoi(g, ch, x, y, w, h, c='#c79a4a', bong=False, day_=9.):
    """Chữ gỗ rời, góc dưới trái (x, y). bong=True: chỉ vệt sáng chữ để lại trên ván."""
    net_ = _NET[ch]
    if ch == 'I':
        x -= w * .1

    def ve(ww, cc, a=1., dx=0., dy=0.):
        p = g.stroke_paint(cc, ww, a, cap='butt')
        p.setStrokeJoin(skia.Paint.kMiter_Join)
        if net_ == 'tron':
            g.c.drawPath(O(x + w / 2 + dx, y - h / 2 + dy, w / 2, h / 2), p)
        else:
            for n in net_:
                g.c.drawPath(L([(x + u * w + dx, y - h + v * h + dy) for u, v in n], False), p)
    if bong:
        ve(day_, '#ead7ae', .95)
        return
    for i in (4, 3, 2, 1):
        ve(day_ + 2, shade(c, -.68), 1., i * .9, i * .9)
    ve(day_ + 3.4, shade(c, -.74))
    ve(day_, shade(c, .04))
    ve(day_ * .34, shade(c, .5), .8, -day_ * .16, -day_ * .16)


@asset('HC-PRP-076', 'Biển gỗ chữ rời KOLONIALWAREN VOGEL mất dần từng chữ', era='WW1', basis='biển hiệu cửa hàng thực phẩm nhập (Kolonialwaren) kiểu Berlin 1900–1917, chữ gỗ đóng rời; tên chủ hiệu là hư cấu', w=656, h=484)
def bien_chu(g, con=13, vogel=5, roi=None, gia=True, chi=None):
    """Biển trên hai cột ốp mặt tiền, gốc ở sàn giữa cửa. con: số chữ còn lại của dòng trên tính từ trái (13 đủ, 12 KOLONIALWARE, 8 KOLONIAL, 4 KOLO, 2 KO, 0 hết); vogel: 0..5 chữ dòng dưới.
    Chữ đã mất để lại hình sáng trên ván. roi=(chỉ số, 0..1): chữ đang rơi. gia=False: chỉ tấm biển, gốc ở mép dưới. chi='R': riêng một chữ gỗ để cầm, gốc giữa chữ."""
    if chi:
        _chu_khoi(g, chi, -19, 24, 38, 48, day_=11)
        return
    go_ = '#3f5a4c'
    W, H = 632., 116.
    y0 = 0.
    if gia:
        contact(g, 0, 2, 320, 8, .28)
        for x in (-284, 284):                                                      # cột ốp gỗ sơn
            ob(g, R(x - 27, -330, 54, 330, 2), [shade(go_, .10), shade(go_, -.24)], 2.8, kind='go', a=.4)
            ob(g, R(x - 15, -300, 30, 210, 2), [shade(go_, -.18), shade(go_, .02)], 2)
            ob(g, R(x - 15, -76, 30, 52, 2), [shade(go_, -.18), shade(go_, .02)], 2)
            ob(g, R(x - 33, -20, 66, 20, 2), [shade(go_, .2), shade(go_, -.3)], 2.6)
            ob(g, L([(x - 38, -330), (x + 38, -330), (x + 30, -312), (x - 30, -312)]), [shade(go_, .3), shade(go_, -.1)], 2.6)
        y0 = -330.
    van = '#6d4a34'
    ob(g, L([(-W / 2 - 12, y0 - H), (W / 2 + 12, y0 - H), (W / 2 + 4, y0 - H - 12), (-W / 2 - 4, y0 - H - 12)]), [shade(go_, .34), shade(go_, .05)], 2.8)
    p = R(-W / 2, y0 - H, W, H, 2)
    ob(g, p, [shade(van, .10), shade(van, -.22)], 3, kind='go', rot=90, a=.55)
    for v in (.34, .68):
        g.line([(-W / 2, y0 - H * v), (W / 2, y0 - H * v)], 1.8, shade(van, -.5), .7)
    g.c.drawPath(R(-W / 2 + 7, y0 - H + 7, W - 14, H - 14, 2), g.stroke_paint('#c79a4a', 2.6, .9))

    def chu(s, n, x, y, w, h, step, dau, day_):
        for i, ch in enumerate(s):
            X = x + i * step
            j = dau + i
            if i < n and not (roi and roi[0] == j and roi[1] > 0):
                _chu_khoi(g, ch, X, y, w, h, day_=day_)
                continue
            _chu_khoi(g, ch, X, y, w, h, bong=True, day_=day_)
            for u, v in ((.1, .1), (.9, .9)):
                g.ellipse(X + u * w, y - h + v * h, 1.8, 1.8, '#2a1c14', outline=False, shade_k=0)
            if roi and roi[0] == j and roi[1] > 0:
                k = clamp(roi[1])
                dy = (abs(y) - 8 if gia else 200) * k * k
                with g.at(X + w / 2, y - h / 2 + dy, rot=70 * k):
                    _chu_khoi(g, ch, -w / 2, h / 2, w, h, day_=day_)
    chu('KOLONIALWAREN', con, -W / 2 + 32, y0 - 58, 30, 38, 45, 0, 8.4)
    chu('VOGEL', vogel, -96, y0 - 18, 24, 27, 42, 13, 6.4)
    if gia:                                                                        # đèn cổ ngỗng hai bên
        for s in (-1, 1):
            net(g, [(s * 250, y0 - H - 8), (s * 246, y0 - H - 34), (s * 214, y0 - H - 30), (s * 206, y0 - H - 14)], 4, '#4a4b50', 2.4)
            ob(g, L([(s * 206 - 13, y0 - H - 2), (s * 206 + 13, y0 - H - 2), (s * 206 + 6, y0 - H - 16), (s * 206 - 6, y0 - H - 16)]), ['#5d6066', '#2f3136'], 2.2)


@asset('HC-PRP-077', 'Lò gang nhỏ kê sát vách', era='WW1', basis='lò gang hai tầng nhỏ (Kanonenofen/Etagenofen) kê sát tường căn hộ Berlin mùa đông 1916–1917; tấm tôn chắn vách', w=342, h=318)
def lo_nho(g, lua_=1., cua=0., chu=None, am=True, vach=True, tro=0.):
    """Gốc ở sàn giữa lò, mảng vách và ống khói chui tường phía sau. lua_: 0 tắt … 1 cháy; cua: 0..1 mở cửa lò; chu: chữ gỗ đang cháy trong lò (ví dụ 'R'), thấy khi mở cửa; am: xoong nhỏ trên lò; vach=False: bỏ mảng vách; tro: 0..1 tro vương ra sàn."""
    k = clamp(lua_)
    f = k * (1 + .10 * math.sin(g.t * 8.7) + .06 * math.sin(g.t * 14.3 + 1))
    if vach:                                                                       # vách vữa bong lộ gạch, tấm tôn chắn nóng
        v = S([(-150, 0), (-146, -120), (-152, -220), (-128, -300), (-40, -314), (60, -306), (140, -312), (152, -210), (146, -90), (150, 0)])
        ob(g, v, ['#b9ac94', '#978a74'], 0, kind='dat', a=.2)
        g.c.drawPath(v, g.stroke_paint('#6d6250', 2.2, .8))
        with g.clip(S([(-148, -206), (-120, -226), (-96, -190), (-112, -150), (-150, -140)])):
            bricks(g, -156, -86, -236, -136, '#9c5a42', 26, 12, 'gạch vách lò')
        g.c.drawPath(S([(-148, -206), (-120, -226), (-96, -190), (-112, -150), (-150, -140)]), g.stroke_paint('#5f5444', 2.4))
        soft(g, O(38, -284, 56, 34), '#2a2220', .42, 16)                             # ám khói quanh lỗ ống
        ob(g, R(-82, -214, 164, 208, 3), ['#8d9294', '#6a6f73'], 2.4, kind='xuoc', a=.4)
        dots(g, [(-76, -208), (78, -208)], 4, 21, '#4a4d50')
        dots(g, [(-76, -12), (78, -12)], 4, 21, '#4a4d50')
        ob(g, R(-152, -16, 304, 16, 1), ['#7a5a42', '#573f2d'], 2.4, kind='go', rot=90)
    ob(g, L([(-92, 6), (92, 6), (76, -10), (-76, -10)]), ['#8b8477', '#6d675c'], 2.2, kind='xuoc', a=.35)
    contact(g, 0, -3, 62, 6, .40)
    iron = '#4d4e54'
    # ống khói: lên ngắn rồi bẻ vào tường
    cyl(g, R(22, -268, 30, 112, 2), '#66676c', 2.6, kind='xuoc', a=.4)
    ob(g, S([(20, -262), (20, -292), (34, -304), (54, -298), (56, -262)]), ['#77787d', '#494a50'], 2.6)
    ob(g, O(38, -285, 19, 15), ['#8a8b90', '#55565c'], 2.4)
    ob(g, O(38, -285, 12, 9), ['#4a4b50', '#2c2d31'], 2)
    ob(g, R(16, -206, 42, 11, 3), ['#7f8085', '#4d4e54'], 2.2)
    for s in (-1, 1):                                                              # chân cong
        ob(g, S([(s * 40, -30), (s * 58, -30), (s * 62, -14), (s * 70, 0), (s * 56, 0), (s * 48, -12)]), [shade(iron, .1), shade(iron, -.35)], 2.4)
    ob(g, R(-58, -98, 116, 70, 4), [shade(iron, .24), shade(iron, -.26)], 2.8, kind='min', a=.25)          # tầng dưới: buồng đốt
    ob(g, R(-46, -150, 92, 50, 4), [shade(iron, .20), shade(iron, -.2)], 2.8, kind='min', a=.25)            # tầng trên: hộc hâm
    ob(g, R(-64, -104, 128, 11, 3), [shade(iron, .36), shade(iron, -.1)], 2.4)
    ob(g, R(-53, -160, 106, 12, 3), [shade(iron, .36), shade(iron, -.1)], 2.4)
    ob(g, R(-64, -34, 128, 10, 3), [shade(iron, .2), shade(iron, -.3)], 2.4)
    for x in (-24, 0, 24):                                                         # hộc hâm: cửa trổ hoa văn
        g.c.drawPath(O(x, -124, 8, 12), g.paint('#211d1e'))
        g.c.drawPath(O(x, -124, 8, 12), g.stroke_paint(shade(iron, .4), 2))
    # cửa buồng đốt
    ob(g, R(-34, -88, 68, 46, 4), ['#1c1517', '#33201a'], 2.4)
    if k:
        with g.clip(R(-32, -86, 64, 42, 3)):
            lua(g, 0, -44, 58, 40 * f, min(1., f))
            if chu and cua > .3:
                with g.at(0, -52, rot=-12):
                    _chu_khoi(g, chu, -13, 14, 24, 28, '#5b3a24', day_=6.4)
                lua(g, 4, -42, 46, 22 * f, .8 * min(1., f), 2.)
    m = ease(clamp(cua))
    if m < .97:
        wd = 68 * (1 - m)
        q = R(-34, -88, wd, 46, 4)
        ob(g, q, [shade(iron, .30), shade(iron, -.14)], 2.6)
        if m < .3:
            for x in (-18, 0, 18):
                g.rect(x - 4, -74, 8, 18, mix('#26201e', '#ff9a3a', min(1, f)), outline=False, shade_k=0, r=3)
            g.ellipse(26, -64, 4, 4, '#b08a55')
    if m > .3:                                                                     # cánh cửa mở hẳn sang trái
        ob(g, L([(-34, -88), (-34 - 46 * m, -96), (-34 - 46 * m, -36), (-34, -42)]), [shade(iron, .2), shade(iron, -.3)], 2.6)
        g.ellipse(-34 - 38 * m, -66, 4, 4, '#b08a55')
    ob(g, R(-22, -28, 44, 12, 2), [shade(iron, .3), shade(iron, -.2)], 2.2)
    if k:
        g.glow(0, -66, 96, '#ff8a2e', .34 * f)
        g.glow(0, 2, 150, '#ff8a2e', .24 * f, sy=.16)
    if am:
        c = '#8a9a9c'
        ob(g, L([(-40, -188), (6, -188), (3, -161), (-37, -161)]), [shade(c, .2), shade(c, -.3)], 2.4)
        ob(g, O(-17, -188, 23, 5), [shade(c, -.4), shade(c, -.1)], 2.2)
        net(g, [(5, -182), (22, -184), (40, -186)], 5, '#4a4b50', 2.4)
        if k > .3:
            steam(g, -17, -192, 60, 11, a=.5 * k, n=6, key='xoong', sway=8)
    if tro:
        g.poly([(-40, 8), (-20, 0), (22, 1), (46, 9), (10, 14), (-22, 13)], '#a39d95', outline=False, smooth=True, shade_k=0, alpha=.9 * clamp(tro))


def _cu_cai(g, x, y, r, i=0, rot=0., la=True):
    """Củ cải Thụy Điển (Steckrübe): đầu tím, thân vàng nhạt, rễ con; tâm (x, y)."""
    with g.at(x, y, rot=rot):
        if la:
            for a, l in ((-24, .62), (-4, .8), (20, .66)):
                t = math.radians(a - 90)
                g.line([(0, -r * .8), (r * l * math.cos(t), -r * .8 + r * l * math.sin(t))], r * .16, '#33421f')
                g.line([(0, -r * .8), (r * l * math.cos(t), -r * .8 + r * l * math.sin(t))], r * .09, '#8a9a4a')
        p = S([(0, -r * .92), (r * .66, -r * .74), (r * .98, -r * .12), (r * .74, r * .56), (r * .24, r * .88), (0, r * 1.12), (-r * .24, r * .88), (-r * .74, r * .56), (-r * .98, -r * .12), (-r * .66, -r * .74)])
        ob(g, p, ['#7d4a68', '#a5708a', '#dcb870', '#a5803e'], 2.8, (0, -r * .9), (0, r))
        with g.clip(p):
            tex(g, p, 'dat', .6, .35, 'Overlay')
            g.poly([(-r * .5, -r * .5), (-r * .2, -r * .62), (-r * .3, r * .3), (-r * .6, r * .2)], '#fff2d6', outline=False, smooth=True, shade_k=0, alpha=.28)
            for q in (-.36, -.2):
                g.curve([(-r, r * q), (0, r * (q + .10)), (r, r * q)], 2, '#5b3049', .5)
            for q in range(4):
                z = rnd(f'rễ{i}{q}')
                a, b = r * z.uniform(-.6, .6), r * z.uniform(.3, .7)
                g.line([(a, b), (a + r * .16, b + 2)], 1.8, '#7a5a2c', .7)


@asset('HC-PRP-078', 'Củ cải to đẩy trên xe cút kít', era='WW1', basis='củ cải Thụy Điển (Steckrübe) thay khoai mùa đông 1916–1917 ở Berlin; xe cút kít gỗ một bánh; củ phóng to có chủ ý của phim', w=366, h=246)
def xe_cu_cai(g, di=0., nang=0., day_=1., hoa=0.):
    """Bánh trước ở +x, càng đẩy về −x. di: quãng lăn (px); nang: 0 xe tựa chân … 1 nhấc càng lên đẩy (tay cầm lên ngang hông); day_: 0..1 số củ, 0 là xe rỗng; hoa: 0..1 hoa giấy rơi vào xe."""
    c = '#8a6844'
    r = 44.
    ax = 128.
    contact(g, -20, 0, 150, 8, .38)
    with g.at(ax, -r):
        g.c.rotate(-14 * ease(clamp(nang)) * -1)
        rot = math.degrees(di / r)
        g.c.translate(-ax, r)
        # chân chống
        for x, z in ((-62, -.25), (-48, 0.)):
            q = timber(g, [(x, -66), (x - 14, 0)], 11, 9, c=shade(c, z))
            g.c.drawPath(q, g.stroke_paint(shade(c, -.72), 2.2))
        q = timber(g, [(ax + 6, -r - 12), (-176, -92)], 10, 11, c=shade(c, -.3))      # càng xa
        g.c.drawPath(q, g.stroke_paint(shade(c, -.75), 2.2))
        # lòng xe hình thang
        ob(g, L([(-96, -148), (76, -140), (52, -66), (-66, -72)]), [shade(c, -.34), shade(c, -.5)], 2.4, kind='go', rot=90)
        n = int(round(5 * clamp(day_)))
        cho = ((-2, -146, 60, 6), (-68, -140, 34, -22), (54, -136, 31, 24), (-40, -176, 26, -40), (44, -176, 24, 34))
        for i in (4, 3, 1, 2, 0):
            if i < n:
                x, y, rr, a = cho[i]
                _cu_cai(g, x, y, rr, i, a, i < 3)
        ob(g, L([(-104, -132), (84, -124), (58, -60), (-72, -66)]), [shade(c, .22), shade(c, -.18)], 3, kind='go', rot=90, a=.5)
        g.line([(-90, -100), (71, -93)], 2.4, shade(c, -.6), .85)
        for x0, x1 in ((-82, -62), (62, 44)):
            timber(g, [(x0, -128), (x1, -64)], 9, c=shade(c, -.1))
        dots(g, [(-78, -118), (-64, -72)], 4, 20, '#33261c')
        dots(g, [(58, -112), (48, -70)], 4, 20, '#33261c')
        wheel(g, ax, -r, r, c, 8, rim=.17, hub=.22, rot=rot, iron='#4a433e')
        q = tube([(ax + 10, -r), (40, -66), (-60, -78), (-186, -96)], 11, 12)
        ob(g, q, [shade(c, .16), shade(c, -.2)], 2.6, kind='go', a=.4)
        g.line([(-166, -93), (-188, -96)], 13, '#33241a')
        g.line([(-166, -93), (-188, -96)], 9, '#a87a4a')
    if hoa:
        for i in range(int(16 * hoa)):
            z = rnd(f'hoa giấy{i}')
            u = (g.t * .28 + z.random()) % 1
            x = z.uniform(-120, 120) + 16 * math.sin(g.t * 1.7 + i)
            y = lerp(-330, -4 if abs(x) > 95 else -140, u)
            g.ellipse(x, y, 6, 3 + 2.4 * abs(math.sin(g.t * 4 + i)), z.choice(('#d86a4a', '#e2b052', '#e9e0cc', '#6a8aa5')), outline='#4a3a30', width=1.2, shade_k=0, rot=60 * math.sin(g.t * 2 + i))


# ================================================================ Samoa 1918
def _paopao(g, dai, key, cheo=True, lop='ca', bat=0., tuoi=0.):
    """Một thuyền độc mộc một phao, gốc ở mặt nước (hoặc cát) dưới giữa phao, mũi về +x; dai: chiều dài thân. lop: 'ca', 'sau' (lòng và mạn xa), 'truoc' (mạn gần, cần phao, phao) để đặt người ngồi vào giữa."""
    c = mix('#7d5a3c', '#a87c50', tuoi)
    h = 20 + .078 * dai
    y0 = -h * .46
    tren = [(-.50 * dai, y0 - h * 1.12), (-.40 * dai, y0 - h * .98), (-.2 * dai, y0 - h * .92), (.2 * dai, y0 - h * .94), (.40 * dai, y0 - h * 1.06), (.50 * dai, y0 - h * 1.34)]
    if lop in ('ca', 'sau'):
        ob(g, S([(-.40 * dai, y0 - h * .98), (-.2 * dai, y0 - h * 1.14), (.2 * dai, y0 - h * 1.16), (.40 * dai, y0 - h * 1.06), (.2 * dai, y0 - h * .74), (-.2 * dai, y0 - h * .72)]), [shade(c, -.62), shade(c, -.40)], 2.6)
        for u in (-.12, .14):                                                      # thanh ngồi
            ob(g, L([(u * dai - 7, y0 - h * 1.12), (u * dai + 7, y0 - h * 1.12), (u * dai + 9, y0 - h * .84), (u * dai - 5, y0 - h * .84)]), [shade(c, .24), shade(c, -.1)], 2)
    if lop in ('ca', 'truoc'):
        than = S([*tren, (.455 * dai, y0 - h * .70), (.34 * dai, y0 - h * .16), (.16 * dai, y0 + 1), (-.18 * dai, y0 + 1), (-.35 * dai, y0 - h * .18), (-.46 * dai, y0 - h * .66)])
        than = cut(than, S([(-.395 * dai, y0 - h * .985), (-.2 * dai, y0 - h * 1.14), (.2 * dai, y0 - h * 1.16), (.395 * dai, y0 - h * 1.065), (.2 * dai, y0 - h * .86), (-.2 * dai, y0 - h * .84)]))
        ob(g, than, [shade(c, .16), shade(c, -.36)], 3, (0, y0 - h), (0, y0), kind='go', rot=90, a=.6)
        with g.clip(than):
            for v, k in ((.62, .5), (.40, .42), (.2, .3)):
                g.curve([(-k * dai, y0 - h * (v + .14)), (0, y0 - h * v), (k * dai, y0 - h * (v + .18))], 2, shade(c, -.52), .6)
            for k in (-1, 1):                                                      # nắp mũi và lái
                g.line([(k * .40 * dai, y0 - h * 1.2), (k * .385 * dai, y0 - h * .5)], 3, shade(c, -.6), .9)
        g.curve([(-.39 * dai, y0 - h * .93), (-.2 * dai, y0 - h * .84), (.2 * dai, y0 - h * .86), (.39 * dai, y0 - h * 1.0)], 3, shade(c, .42), .75)
        if cheo:                                                                   # mái chèo lá gác lên be
            a, b = (-.26 * dai, y0 - h * 1.62), (.05 * dai, y0 - h * .92)
            rod(g, a, b, max(4.4, h * .11), '#c49a62')
            with g.at(*a, rot=math.degrees(math.atan2(a[1] - b[1], a[0] - b[0]))):
                ob(g, S([(-4, 0), (h * .2, -h * .17), (h * .72, -h * .19), (h * 1.12, 0), (h * .72, h * .19), (h * .2, h * .17)]), ['#d8b27a', '#94683c'], 2.4, kind='go', rot=90, a=.4)
        yp = -h * .10
        for u in (-.17, .15):                                                      # hai cần nối phao, bắt chéo cọc buộc
            x = u * dai
            can = [(x + 6, y0 - h * 1.18), (x + 2, y0 - h * .92), (x - h * .16, y0 - h * .60), (x - h * .34, yp - h * .16)]
            net(g, can, max(5, h * .13), '#b58a55', 3)
            net(g, [(x - h * .34 - 6, yp - h * .34), (x - h * .34 + 3, yp)], max(3, h * .07), '#8a6440', 2.4)
            for q in (0, 1, 2):
                g.line([(x + 6 - q * 1.6 - h * .10, y0 - h * (1.0 - q * .055)), (x + 6 - q * 1.6 + h * .10, y0 - h * (1.02 - q * .055))], 3, '#ddc58c')
        ph = tube([(-.33 * dai, yp + h * .03), (-.1 * dai, yp + h * .05), (.18 * dai, yp + h * .03), (.33 * dai, yp - h * .14)], h * .28, h * .16)
        ob(g, ph, [shade('#a88458', .22), shade('#a88458', -.4)], 2.8, (0, yp - h * .12), (0, yp + h * .2), kind='go', rot=90, a=.4)
        for u in (-.17, .15):
            x = u * dai - h * .34
            for q in (-3, 0, 3):
                g.line([(x + q, yp - h * .08), (x + q + 1, yp + h * .17)], 2.4, '#ddc58c')


@asset('HC-PRP-079', 'Thuyền độc mộc có phao, ba cỡ', era='WW1', basis='paopao, thuyền độc mộc Samoa một phao buộc dây dừa, đầu thế kỷ 20; ba cỡ người lớn, vừa và trẻ em', w=330, h=130)
def thuyen_paopao(g, co=1, nuoc=0., lac=1., cheo=True, lop='ca'):
    """co: 1 nhỏ (300, mặc định), 2 vừa (450), 3 lớn (620): một chiếc, gốc ở mặt nước giữa phao; 0 cả ba nằm thành hàng trên cùng một mặt cát, rộng 1450, gốc ở giữa hàng. nuoc: 0 trên cạn … 1 nổi, có vạt nước và lắc theo sóng; lop: 'sau' rồi 'truoc' để kẹp người ngồi giữa hai lớp."""
    if not co:
        for dai, x, y, k in ((620, -400, 0, 'a'), (450, 170, 0, 'b'), (300, 570, 0, 'c')):
            contact(g, x - 10, y, dai * .36, 8, .36)
            contact(g, x, y - (20 + .078 * dai) * .46, dai * .30, 7, .34)
            with g.at(x, y):
                _paopao(g, dai, k, cheo, tuoi=(0., .25, .55)['abc'.index(k)])
        return
    dai = (300, 450, 620)[int(co) - 1]
    k = clamp(nuoc)
    h = 20 + .078 * dai
    if k and lop in ('ca', 'sau'):
        song(g, -dai * .74, dai * .74, -h * .30, h * .80, '#3f6d7c', f'nước{co}', k)
        g.ellipse(0, -h * .44, dai * .36, h * .13, '#1c3a44', outline=False, shade_k=0, alpha=.5 * k)
    elif not k and lop in ('ca', 'sau'):
        contact(g, 0, 0, dai * .40, 8, .38)
    dy = 3.4 * k * lac * math.sin(g.t * 1.2)
    with g.at(0, dy, rot=1.5 * k * lac * math.sin(g.t * .9 + 1)):
        _paopao(g, dai, f'co{co}', cheo, lop, tuoi=(.55, .25, 0.)[int(co) - 1])
    if k and lop in ('ca', 'truoc'):
        for i in range(9):                                                         # nước vỗ mạn che chân thuyền và phao
            u = -.42 + i * .105
            q = math.sin(g.t * 1.6 + i * 1.7)
            g.curve([(u * dai - 26, 2 + q), (u * dai, -3 - q), (u * dai + 26, 2 + q)], 4, '#dfeef0', (.35 + .3 * q * q) * k)
            if 1 < i < 7:
                g.curve([(u * dai * .8 - 24, -h * .44 + 2 - q), (u * dai * .8, -h * .44 - 2 + q), (u * dai * .8 + 24, -h * .44 + 2 - q)], 3.4, '#dfeef0', (.3 + .3 * q * q) * k)


@asset('HC-PRP-080', 'Bè nhỏ thả dừa và bánh', era='WW1', basis='bè gỗ nhẹ (gỗ dâm bụt biển) buộc dây dừa, dừa khô và bánh gói lá chuối kiểu Samoa 1918; tiếp tế qua cách ly', w=266, h=78)
def be_dua(g, dua=2, banh=2, nuoc=1., lac=1., day_=False):
    """Gốc ở mặt nước giữa bè. dua: 0..2 trái dừa; banh: 0..2 gói bánh; nuoc: 0 đặt trên cát; day_: có dây kéo thả sang trái."""
    dua, banh = min(int(dua), 2), min(int(banh), 2)
    k = clamp(nuoc)
    if k:
        song(g, -166, 166, 4, 30, '#3f6d7c', 'nước bè', k)
    else:
        contact(g, 6, 2, 102, 7, .42)
    t = g.t
    with g.at(0, 2.4 * k * lac * math.sin(t * 1.5), rot=2.2 * k * lac * math.sin(t * 1.1 + .6)):
        c = '#b99a68'
        w, r, n = 178., 9.5, 6
        dx, dy = 9.2, -7.6
        for i in range(n - 1, -1, -1):                                             # cây bè xếp từ xa lại gần
            x, y = -w / 2 - 22 + i * dx, -r + i * dy
            lan_ngang(g, x + rnd(f'bè{i}').uniform(-5, 5), x + w + rnd(f'bè b{i}').uniform(-6, 7), y, r, shade(c, .06 - .03 * i + (.08 if i % 2 else 0)), 2.4, key=f'cây{i}')
        for u in (.17, .80):                                                       # hai đà ngang buộc dây
            a, b = (-w / 2 - 22 + u * w - 4, -r * 1.9), (-w / 2 - 22 + u * w + (n - 1) * dx + 4, -r * 2 + (n - 1) * dy)
            net(g, [a, b], 9, '#8a6440', 2.8)
            for q in range(n):
                xx, yy = lerp(a[0], b[0], (q + .4) / n), lerp(a[1], b[1], (q + .4) / n)
                g.line([(xx - 7, yy + 4), (xx + 6, yy - 5)], 3, '#e0cb94')
                g.line([(xx - 5, yy - 5), (xx + 6, yy + 5)], 3, '#e0cb94')
        ob(g, S([(-54, -26), (-30, -52), (40, -58), (76, -50), (58, -28), (0, -20)]), ['#6f8a4a', '#47602f'], 2.2)      # lá chuối lót
        g.curve([(-46, -30), (6, -40), (70, -50)], 2, '#a9c07a', .8)
        for i in range(int(banh)):                                                 # gói bánh bọc lá buộc lạt
            x, y = ((44, -47), (26, -34))[i]
            with g.at(x, y, rot=(-5, 7)[i]):
                p = S([(-27, 8), (-30, -8), (-23, -19), (22, -20), (29, -8), (26, 9), (0, 12)])
                ob(g, p, ['#93a860', '#5a7038'], 2.6)
                for q in (-14, 0, 14):
                    g.curve([(q - 3, -18), (q + 1, -4), (q - 1, 10)], 1.8, '#4a5f2c', .7)
                g.line([(-28, -4), (28, -5)], 3.4, '#e6d39c')
                g.line([(1, -20), (0, 11)], 3.4, '#e6d39c')
                nut(g, 1, -6, .5, '#e6d39c', tua=False)
                if i == 1 or banh == 1:                                            # mép gói hở thấy ruột bánh
                    ob(g, S([(18, -16), (32, -13), (34, 0), (24, 6), (17, -2)]), ['#f1dba8', '#c99a58'], 2.2, kind='dat', a=.4)
        for i in range(int(dua)):
            x, y, a = ((-40, -48, 1.4), (-8, -56, 4.))[i]
            with g.at(x + 1.5 * k * math.sin(t * 1.1 + a), y, rot=5 * k * math.sin(t * 1.1 + a) + (12, -20)[i]):
                d = ('#7d5a34', '#94703c')[i]
                p = S([(-23, 3), (-20, -14), (-4, -23), (15, -18), (25, -2), (19, 15), (2, 22), (-16, 17)])
                ob(g, p, [shade(d, .34), shade(d, -.40)], 2.8, kind='xuoc', a=.5)
                with g.clip(p):
                    for q in range(7):
                        g.curve([(-23, -14 + q * 5), (0, -20 + q * 6.4), (24, -13 + q * 5)], 1.5, shade(d, -.5 if q % 2 else .4), .55)
                g.ellipse(-21, 1, 5, 7, shade(d, -.35), width=1.8, shade_k=0)
        if day_:
            day(g, [(-108, -16), (-150, 2), (-210, 6)], 5)
    if k:
        for i in range(6):
            q = math.sin(t * 1.7 + i * 1.9)
            x = -112 + i * 44
            g.curve([(x - 22, 4 + q), (x, 0 - q), (x + 22, 4 + q)], 4, '#dfeef0', (.4 + .3 * q * q) * k)


# ================================================================ Bandō 1918
@asset('HC-PRP-081', 'Tấm gỗ thông khắc vạch chiều cao một đứa trẻ', era='WW1', basis='ván thông khung cửa nhà dân Tokushima, vạch cột đo chiều cao trẻ (sekurabe) khoảng 1896–1912; chữ là vạch', w=74, h=402)
def go_vach(g, nam=False, moi=0., bong=0., up=False, dinh=True, sang=0.):
    """Dựng đứng, gốc ở chân ván; chiều cao vạch theo đúng tỉ lệ người (3, 5, 8, 12, 19 tuổi). nam=True: nằm ngang, gốc giữa ván dưới đất. moi: 0..1 vạch mới khắc thêm phía trên; bong: 0..5 bóng đứa trẻ cao tới vạch thứ mấy (số lẻ là đang lớn); up: lật mặt vạch xuống dưới; sang: quầng đèn lia theo gỗ."""
    c = '#c9a06a'
    H, W, T_ = 394., 58., 15.
    muc = (184, 216, 248, 290, 326)
    if nam:
        g.c.save()
        contact(g, 6, 0, 200, 8, .4)
        g.c.translate(-H / 2, -28)
        g.c.concat(skia.Matrix().setAll(1, -.35, 0, 0, .64, 0, 0, 0, 1))
        g.c.rotate(90)
    else:
        contact(g, 4, 0, 54, 6, .42)
        if bong:                                                                   # bóng đứa trẻ in lên khoảng tường cạnh ván
            b = clamp(bong, 0, 5)
            i = int(min(4, b))
            m = (120, *muc)
            hh = lerp(m[i], m[i + 1], ease(b - i)) if b < 5 else muc[4]
            r = lerp(27, 26, hh / 330)
            x = 74
            with g.at(x, 0):
                p = skia.Path()
                p.addCircle(0, -hh + r, r)
                cc = '#2b211c'
                g.c.drawPath(p, g.paint(cc, .5, 1.6))
                n1, hip = -hh + r * 2, -hh * .42
                w = hh * .045
                for pts in ([(0, n1 - 4), (0, hip)], [(0, hip), (-hh * .07, 0)], [(0, hip), (hh * .07, 0)], [(0, n1 + hh * .05), (-hh * .10, n1 + hh * .20), (-hh * .08, n1 + hh * .32)], [(0, n1 + hh * .05), (hh * .10, n1 + hh * .19), (hh * .07, n1 + hh * .32)]):
                    g.line(pts, w * 1.5, cc, .5, 1.4)
    ob(g, L([(W / 2, -4), (W / 2 + T_, -11), (W / 2 + T_, -H - 7), (W / 2, -H)]), [shade(c, -.2), shade(c, -.42)], 2.6, kind='go', a=.4)
    ob(g, L([(-W / 2, -H), (W / 2, -H), (W / 2 + T_, -H - 7), (-W / 2 + T_, -H - 7)]), [shade(c, .32), shade(c, .1)], 2.4)
    mat = L([(-W / 2, 0), (W / 2, -4), (W / 2, -H), (W / 6, -H), (0, -H + 5), (-W / 2, -H)])
    ob(g, mat, [shade(c, .22), shade(c, -.10)], 3, kind='go', a=.8, scale=.8)
    with g.clip(mat):
        for x, w in ((-16, 2.2), (-3, 1.8), (11, 2), (21, 1.6)):                   # vân thông
            g.curve([(x, 0), (x + 5, -H * .3), (x - 3, -H * .62), (x + 2, -H)], w, shade(c, -.40), .55)
        for x, y, r in ((-12, -92, 6), (15, -152, 4.6), (12, -36, 5)):             # mắt thông
            g.ellipse(x, y, r, r * 1.5, '#8a5a30', outline=shade(c, -.6), width=1.8, shade_k=.1)
            g.c.drawPath(O(x, y, r * 1.9, r * 2.6), g.stroke_paint(shade(c, -.42), 1.6, .6))
    if dinh:
        for y in (-22, -H + 24):
            for x in (-20, 20):
                g.ellipse(x, y, 3, 3, '#4a3a30', outline=False, shade_k=0)
    if not up:
        for i, m in enumerate((*muc, 366)):
            k = 1. if i < 5 else ease(clamp(moi))
            if k <= .02:
                continue
            cc = '#2e1d14' if i < 5 else '#7a2f1c'
            x1 = lerp(-W / 2, W / 2 - 4, k) if i == 5 else W / 2 - 4
            g.line([(-W / 2 + 2, -m), (x1, -m - .8)], 5.4, cc)
            g.line([(-W / 2 + 2, -m + 3.4), (x1, -m + 2.8)], 1.8, shade(c, .6), .8)
            r = rnd(f'tuổi{i}')
            if k > .6:                                                             # tuổi ghi bằng que đếm: mỗi vạch thêm một que
                n = min(i, 4) + 1 if i < 5 else 1
                for q in range(n):
                    xx = -20 + q * 7.4
                    g.line([(xx + r.uniform(-.8, .8), -m + 9), (xx - 2 + r.uniform(-1, 1), -m + 20)], 3, cc, .92)
    if sang:
        keep, g.tint = g.tint, None
        g.glow(0, -lerp(150, 350, .5 + .5 * math.sin(g.t * .6)), 92, '#ffc56e', .5 * sang)
        g.tint = keep
    if nam:
        g.c.restore()


@asset('HC-PRP-082', 'Túi bùa omamori vải đỏ sờn', era='WW1', basis='túi bùa omamori vải dệt dây trắng của lính Nhật ở Thanh Đảo 1914; phóng 1,8 lần; không chữ thật', w=54, h=96, held=True)
def omamori(g, held=True, son=.6, mo=0., lac=1., cat=0.):
    """Lòng bàn tay nắm dây, túi buông xuống dưới. held=False: nằm trên mặt phẳng, gốc ở đáy túi. son: 0 mới … 1 sờn bạc; mo: 0..1 miệng túi nới, lộ mẩu giấy gấp; cat: 0..1 cát bám."""
    c = mix('#b3262a', '#94504a', clamp(son) * .8)
    with thang(g, 4 * lac * math.sin(g.t * 1.6) if held else 0, held):
        if held:
            x0, y0 = 0, 92
            for k in (-1, 1):
                net(g, [(0, 0), (k * 6, 14), (k * 4.4, 30), (0, 40)], 3.4, '#efe8d8', 2)
        else:
            contact(g, 0, 0, 28, 4, .4)
            x0, y0 = 0, 0
        g.c.translate(x0, y0)
        for k in (-1, 1):                                                          # hai tua dây
            net(g, [(0, -50), (k * 13, -44), (k * 17, -30 - 2 * math.sin(g.t * 1.6 + k))], 3, '#efe8d8', 2)
            g.line([(k * 17, -31), (k * 18.5, -23)], 5, '#d9cfba')
        if mo > .02:
            with g.at(0, -40 - 13 * ease(clamp(mo)), rot=4):
                ob(g, R(-11, -10, 22, 26, 1), ['#fbf5e4', '#d8c9a4'], 1.8)
                g.line([(-6, -3), (6, -3)], 1.8, MUC, .8)
        p = L([(-23, 0), (23, 0), (24, -34), (13, -48), (-13, -48), (-24, -34)])
        ob(g, p, [shade(c, .24), shade(c, -.26)], 2.8, kind='min', a=.45)
        with g.clip(p):
            for i in range(5):                                                     # hoa văn dệt sóng
                for j in range(4):
                    x, y = -24 + i * 12 + (6 if j % 2 else 0), -3 - j * 11
                    g.c.drawPath(O(x, y, 6, 6), g.stroke_paint('#d8a24a', 1.5, .5 - .26 * son))
            if son:
                r = rnd('sờn')
                for i in range(int(16 * son)):
                    x, y = r.choice((-22, 22)) + r.uniform(-4, 4), r.uniform(-46, 0)
                    g.line([(x, y), (x + r.uniform(-5, 5), y + r.uniform(-3, 3))], 1.8, '#e8c9b4', .8)
                g.poly([(-24, -6), (-14, -2), (-18, 3), (-26, 2)], '#e2bfa6', outline=False, smooth=True, shade_k=0, alpha=.8 * son)
                g.poly([(15, -33), (25, -37), (25, -24)], '#e2bfa6', outline=False, smooth=True, shade_k=0, alpha=.7 * son)
            if cat:
                r = rnd('cát')
                for i in range(int(34 * cat)):
                    g.ellipse(r.uniform(-22, 22), r.uniform(-26, 0), 1.5, 1.5, '#e6d3a0', outline=False, shade_k=0)
        ob(g, R(-8.6, -37, 17.2, 31, 1), ['#efe0bb', '#cdb47e'], 2)
        for y, w_ in ((-30, 4.6), (-21.5, 6.4), (-13, 4.6)):                          # ba quả trám dệt nối nhau thay cho chữ
            g.poly([(0, y - w_), (w_ * .8, y), (0, y + w_), (-w_ * .8, y)], '#8a3026', outline=False, shade_k=0)
            g.poly([(0, y - w_ * .4), (w_ * .3, y), (0, y + w_ * .4), (-w_ * .3, y)], '#efe0bb', outline=False, shade_k=0)
        g.line([(-15, -44), (15, -44)], 2, shade(c, -.5), .8)
        nut(g, 0, -47, .62, '#efe8d8', tua=False)
        for a, b in (((23, -12), (30, -8)), ((23, -8), (29, -3)), ((-23, -20), (-29, -17))):       # sợi tưa
            if son > .3:
                g.curve([a, ((a[0] + b[0]) / 2, b[1] - 1), ((a[0] + b[0] * 2) / 3, b[1] + 3)], 1.3, shade(c, .3))


def _net_kana(g, q, key, w=2.6, c=MUC, n=6, a=.95):
    """Nét tập viết của trẻ con: mỗi ô vài nét rời (gạch, móc, chấm) to nhỏ không đều, không cắt nhau để không thành chữ thật. q: (u, v) → điểm."""
    r = rnd(key)
    for i in range(n):
        col, row = i // 3, i % 3
        u, v = .74 - col * .44 + r.uniform(-.03, .03), .19 + row * .30 + r.uniform(-.02, .02)
        k = r.uniform(.85, 1.15)
        kieu = (i + int(r.random() * 3)) % 3
        g.line([q(u - .12 * k, v - .09), q(u + (.11 if kieu else .02) * k, v - .10 + r.uniform(-.02, .02))], w, c, a)
        if kieu == 0:
            g.curve([q(u + .10, v - .08), q(u + .13, v + .02), q(u + .02, v + .10 * k)], w, c, a)
        elif kieu == 1:
            g.curve([q(u - .10, v - .01), q(u - .12, v + .08), q(u + .02, v + .10), q(u + .11 * k, v + .05)], w, c, a)
        else:
            g.line([q(u - .10, v + .0), q(u - .06, v + .07)], w, c, a)
            g.line([q(u + .02, v - .01), q(u + .10, v + .09 * k)], w, c, a)


@asset('HC-PRP-083', 'Xấp giấy vụn viết chữ kana nguệch ngoạc', era='WW1', basis='giấy bao bì xé và vở cũ ở trại Bandō 1917–1918, hộp gỗ ghép mộng của thợ mộc; chữ là nét giả', w=284, h=138)
def giay_kana(g, day_=1., ra=.35, sua=0., nap=True, chi=None):
    """Gốc ở sàn giữa hộp. day_: 0..1 số mẩu gấp tư xếp đứng trong hộp; ra: 0..1 số mẩu trải ra trước hộp; sua: 0..1 nét sửa bút đỏ; nap: nắp hộp dựng phía sau. chi='manh': một mẩu mở trong tay (gốc ở mép dưới)."""
    def manh(x, y, w, h, key, rot=0., c='#e9dcbc', s=0.):
        r = rnd(key)
        with g.at(x, y, rot=rot):
            pts = [(-w / 2, 0), (-w * .1, r.uniform(-3, 2)), (w / 2, r.uniform(-3, 1)), (w / 2 + r.uniform(-3, 3), -h * .5), (w / 2 - r.uniform(0, 5), -h), (w * .1, -h + r.uniform(-4, 3)), (-w / 2 + r.uniform(-2, 4), -h + r.uniform(-2, 4))]
            ob(g, L(pts), [shade(c, .22), shade(c, -.12)], 2)
            g.line([(0, -h + 2), (0, -1)], 1.4, shade(c, -.36), .7)
            g.line([(-w / 2 + 2, -h * .5), (w / 2 - 2, -h * .5)], 1.4, shade(c, -.36), .7)
            q = quad((-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0))
            _net_kana(g, q, key, max(2., h * .045))
            if s:
                g.c.drawPath(O(*q(.30, .5), w * .17, h * .13), g.stroke_paint('#c2281f', max(2., h * .04), s))
                g.curve([q(.62, .82), q(.74, .92), q(.92, .74)], max(2., h * .04), '#c2281f', s)
    if chi:
        manh(0, 6, 62, 84, 'mẩu cầm', 0, '#ede0c0', sua)
        return
    c = '#c49a66'
    w, h, d, e = 176., 58., 58., 40.
    x0 = -w / 2 - 26
    contact(g, 2, 0, 116, 8, .4)
    if nap:                                                                        # nắp dựng tựa sau hộp
        ob(g, L([(x0 + d + 10, -e - 2), (x0 + w + d + 8, -e - 2), (x0 + w + d + 22, -e - 96), (x0 + d + 24, -e - 96)]), [shade(c, .04), shade(c, -.28)], 2.8, kind='go', rot=90, a=.5)
        g.line([(x0 + d + 18, -e - 48), (x0 + w + d + 15, -e - 48)], 2, shade(c, -.5), .7)
    T, U, V = hop(g, x0, 0, w, h, d, e, c, 2.8, mat=False)
    long_ = L([(x0 + 7, -h - 3), (x0 + w - 7, -h - 3), (x0 + w + d - 9, -h - e + 4), (x0 + d + 3, -h - e + 4)])
    ob(g, long_, ['#3a281b', '#5f4329'], 2.2)
    n = int(round(4 * 13 * clamp(day_)))
    with g.clip(skia.Path().addRect(skia.Rect.MakeLTRB(-300, -200, 300, -h + 4))):
        for j in range(4):                                                         # bốn hàng mẩu gấp tư dựng đứng
            v = .06 + j * .25
            for i in range(13):
                if (3 - j) * 13 + i >= n:
                    continue
                r = rnd(f'gấp{j}{i}')
                x, y = U(.055 + i * .073, v + .14)
                cc = r.choice(('#efe4c6', '#e2d2a8', '#f3ead2', '#d6c49a', '#e6dcc4'))
                hh = r.uniform(17, 22)
                ob(g, L([(x - 5, y + 6), (x + 7, y + 6), (x + 8 + r.uniform(-1, 1), y - hh), (x - 4, y - hh - r.uniform(0, 3))]), [shade(cc, .2), shade(cc, -.2)], 1.6)
                g.line([(x + 1.6, y + 4), (x + 2.4, y - hh)], 1.3, shade(cc, -.45), .8)
    ob(g, L([T(0, 0), T(1, 0), T(1, 1), T(0, 1)]), [shade(c, .14), shade(c, -.2)], 2.8, kind='go', rot=90, a=.45)
    for i in range(5):                                                             # mộng đuôi én hai góc
        y = -h + 6 + i * 11
        for k, x in ((1, x0), (-1, x0 + w)):
            g.poly([(x, y), (x + k * 11, y - 2), (x + k * 11, y + 7), (x, y + 5)], shade(c, -.34), width=1.4, shade_k=0)
    cho = ((-122, 13, -14, .9), (-74, 15, 7, 1.), (-20, 14, -5, 1.), (34, 16, 9, .95), (86, 13, -8, .9), (132, 12, 13, .85))
    for i in range(int(round(6 * clamp(ra) + .01))):
        x, y, r, s = cho[i]
        g.c.save()
        g.c.translate(x, y)
        g.c.concat(skia.Matrix().setAll(1, -.30, 0, 0, .60, 0, 0, 0, 1))
        g.ellipse(3, 3, 24, 4, '#1c130c', outline=False, shade_k=0, alpha=.3)
        manh(0, 0, 44 * s, 56 * s, f'mẩu{i}', r, ('#efe4c6', '#e2d2a8', '#f3ead2')[i % 3], sua)
        g.c.restore()


# ================================================================ Lautarchiv, Wünsdorf 1916
@asset('HC-PRP-084', 'Máy ghi đĩa sáp, loa sừng, đồng hồ bấm giây', era='WW1', basis='máy ghi âm cơ đĩa sáp và loa thu hình nón của Ủy ban ghi âm Phổ 1915–1918; tủ máy, giá đỡ và đồng hồ dựng khái quát, đồng hồ phóng 1,6 lần', w=400, h=360)
def may_sap(g, quay=1., dh=None, kim=1., vun=1., loa=True):
    """Gốc ở sàn giữa tủ máy; miệng loa hướng về −x, ngang mặt người đứng. quay: 0 đĩa đứng yên, 1 đang ghi; dh: giây trên đồng hồ (None: chạy theo g.t); kim: 1 hạ kim, 0 nhấc; vun: 0..1 phoi sáp; loa=False: tháo loa."""
    go_ = '#7a4e30'
    contact(g, 44, 0, 116, 9, .42)
    # tủ gỗ
    for x in (-34, 118):
        ob(g, L([(x - 9, -18), (x + 9, -18), (x + 6, 0), (x - 6, 0)]), [shade(go_, -.1), shade(go_, -.4)], 2.4)
    ob(g, R(-46, -138, 178, 122, 3), [shade(go_, .10), shade(go_, -.26)], 3, kind='go', a=.5)
    for x in (-34, 48):
        ob(g, R(x, -122, 72, 90, 2), [shade(go_, -.22), shade(go_, .02)], 2.4, kind='go', a=.4)
        g.c.drawPath(R(x + 8, -114, 56, 74, 2), g.stroke_paint(shade(go_, .3), 1.8, .8))
    g.ellipse(33, -78, 4, 4, '#d8b566', width=1.6)
    g.ellipse(53, -78, 4, 4, '#d8b566', width=1.6)
    ob(g, R(-56, -152, 198, 16, 3), [shade(go_, .30), shade(go_, -.06)], 2.8, kind='go', rot=90)
    # tay quay lên cót
    ob(g, O(133, -104, 6, 10), ['#8d8f94', '#4a4c52'], 2.2)
    net(g, [(134, -104), (160, -104), (160, -78)], 6, '#8d8f94', 2.8)
    g.line([(160, -80), (178, -80)], 11, '#2a1b13')
    g.line([(160, -80), (178, -80)], 8, '#8a5a34')
    # bệ máy, mâm và đĩa sáp dày
    ob(g, L([(-26, -152), (108, -152), (98, -168), (-16, -168)]), ['#6a6d74', '#3d3f45'], 2.8, kind='min')
    cyl(g, R(32, -180, 20, 13, 2), '#9a9ca2', 2.2)
    cyl(g, R(-24, -186, 132, 8, 3), '#7d7f86', 2.4)
    sap = '#d9a85a'
    p = skia.Path()
    p.moveTo(-18, -200)
    p.lineTo(-18, -188)
    p.arcTo(skia.Rect.MakeLTRB(-18, -200, 102, -176), 180, -180, False)
    p.lineTo(102, -200)
    p.close()
    cyl(g, p, sap, 2.6, hi=.3, lo=-.4)
    ob(g, O(42, -200, 60, 13), [shade(sap, .42), shade(sap, .08)], 2.6)
    rot = g.t * 78 / 60 * TAU * quay * .35
    for r in (.86, .74, .62, .5):
        g.c.drawPath(O(42, -200, 60 * r, 13 * r), g.stroke_paint(shade(sap, -.38), 1.4, .7))
    for q in (0, math.pi):                                                          # vệt sáng quay theo đĩa
        a = rot + q
        g.line([(42 + 18 * math.cos(a), -200 + 4 * math.sin(a)), (42 + 52 * math.cos(a), -200 + 11.4 * math.sin(a))], 4.4, '#fff3d0', .5)
    g.ellipse(42, -200, 9, 2.8, '#7a2f24', outline=False, shade_k=0)
    # giá đỡ loa và đầu ghi
    dn = 7 * (1 - clamp(kim))
    net(g, [(120, -152), (120, -252), (108, -266), (62, -258)], 8, '#6a6d74', 3)
    ob(g, R(109, -166, 22, 15, 2), ['#8d9097', '#4a4c52'], 2.4)
    tx, ty = 30, -238 - dn
    if loa:
        net(g, [(66, -258), (44, -250 - dn), (tx, ty)], 6, '#6a6d74', 2.8)
        a0, a1 = (tx + 4, ty - 12), (-172, -286)                                    # trục loa: họng rồi miệng
        dx, dy = a1[0] - a0[0], a1[1] - a0[1]
        ln = math.hypot(dx, dy)
        nx, ny = -dy / ln, dx / ln
        c = '#b98f4c'

        def D(u, r):
            return a0[0] + dx * u + nx * r, a0[1] + dy * u + ny * r
        up = [D(0, 6), D(.3, 13), D(.6, 27), D(.84, 47), D(1, 72)]
        lo = [D(1, -72), D(.84, -47), D(.6, -27), D(.3, -13), D(0, -6)]
        g.c.save()
        than = S([*up, *lo])
        ob(g, than, ['#e6c480', c, shade(c, -.52)], 3, D(.6, 54) if ny < 0 else D(.6, -54), D(.6, -54) if ny < 0 else D(.6, 54), kind='min', a=.2)
        with g.clip(than):
            for q in (-.62, -.24, .16, .56):                                       # múi tôn gò
                g.curve([D(0, 6 * q), D(.6, 27 * q), D(1, 72 * q)], 2, shade(c, -.5), .6)
            for u, r in ((.3, 14), (.6, 28)):
                g.line([D(u, r), D(u, -r)], 5, shade(c, -.36), .9)
                g.line([D(u - .012, r), D(u - .012, -r)], 1.8, shade(c, .5), .7)
        with g.at(*a1, rot=math.degrees(math.atan2(dy, dx))):                        # miệng loa bầu như miệng cá
            ob(g, O(0, 0, 30, 76), ['#e6c480', shade(c, -.2)], 3)
            ob(g, O(-1, 0, 23, 66), ['#2b1c10', '#6d4b22'], 2.4)
            with g.clip(O(-1, 0, 23, 66)):
                g.c.drawPath(O(13, 0, 17, 42), g.paint('#170e08', .8))
                g.curve([(-14, -44), (-4, -56), (10, -50)], 4, '#e6c480', .5)
        g.c.restore()
    # hộp màng rung, kim trên sáp
    ob(g, O(tx, ty, 12, 12), ['#d9dbe0', '#74777e'], 2.6)
    ob(g, O(tx, ty, 5, 5), ['#5b5e65', '#3a3c42'], 1.8)
    g.line([(tx - 2, ty + 10), (tx - 6, ty + 33)], 5.4, '#22242a')
    g.line([(tx - 2, ty + 10), (tx - 6, ty + 33)], 2.8, '#cfd2d8')
    if vun and kim > .5:                                                           # phoi sáp cuộn
        for i in range(int(6 * vun)):
            r = rnd(f'phoi{i}')
            x, y = tx - 12 - r.uniform(0, 26), -204 - r.uniform(0, 12) + (i % 2) * 4
            g.curve([(x, y), (x + 6, y - 6), (x + 11, y - 1), (x + 6, y + 3)], 2.2, '#f0cf8c')
    # đồng hồ bấm giây trên chân nhỏ, mặt quay ra người xem
    s = g.t if dh is None else dh
    x, y = 90, -290
    net(g, [(112, -262), (100, -268), (x + 3, y + 22)], 4, '#8d8f94', 2.4)
    ob(g, R(x - 4, y - 34, 8, 9, 2), ['#efd796', '#9a7430'], 2)
    ob(g, O(x, y - 38, 6, 5), ['#efd796', '#9a7430'], 2)
    ob(g, O(x, y, 27, 27), ['#efd796', '#a07a34'], 3)
    ob(g, O(x, y, 21, 21), ['#fbf6e8', '#dfd6bf'], 1.8)
    for i in range(12):
        a = i * TAU / 12
        g.line([(x + 15 * math.cos(a), y + 15 * math.sin(a)), (x + 19 * math.cos(a), y + 19 * math.sin(a))], 2.4 if i % 3 == 0 else 1.5, MUC)
    a = s / 60 * TAU - math.pi / 2
    g.line([(x - 5 * math.cos(a), y - 5 * math.sin(a)), (x + 16 * math.cos(a), y + 16 * math.sin(a))], 2.8, '#a8201c')
    g.ellipse(x, y, 2.8, 2.8, MUC, outline=False, shade_k=0)


@asset('HC-PRP-085', 'Mười bốn thẻ nhãn viết tay', era='WW1', basis='phiếu nhãn viết tay kèm đĩa của kho ghi âm Berlin 1916–1917, số thứ tự và dòng kẻ; chữ là vạch, chấm kim là chi tiết phim', w=418, h=158)
def the_nhan(g, xep=0., cham=0., keo=None, khay=True, chi=None):
    """Mười bốn thẻ bày hai hàng trên tấm gỗ mặt bàn nhìn chếch, gốc ở mép trước tấm gỗ. xep: 0 theo số 1..14 … 1 theo thứ tự nghe được (9 lên trước 1), thẻ trượt khi giá trị ở giữa; cham: 0..1 các chấm kim hiện ra dưới đèn xiên; keo=(số thẻ, 0..1): thẻ đang được nhấc; chi: số thẻ để cầm một chiếc (gốc ở mép dưới)."""
    def the(n, w, h):
        r = rnd(f'thẻ{n}')
        c = r.choice(('#efe4c8', '#e9dbb6', '#f2ead6', '#e4d6b4'))
        ob(g, L([(-w / 2, 0), (w / 2, 0), (w / 2, -h), (-w / 2 + 6, -h), (-w / 2, -h + 7)]), [shade(c, .16), shade(c, -.10)], 2)
        g.line([(-w / 2 + 4, -h * .72), (w / 2 - 4, -h * .72)], 1.6, '#a8322a', .8)
        so(g, n, 0, -h * .855, h * .27, '#2a1d17')
        for i, v in enumerate((.55, .38, .21)):
            u = -w / 2 + 6
            end = w / 2 - (5 if i < 2 else r.uniform(10, 22))
            while u < end - 4:
                d = min(r.uniform(5, 13), end - u)
                g.line([(u, -h * v), (u + d, -h * v + r.uniform(-1, 1))], max(2., h * .034), MUC, .82)
                u += d + 3.4
        if cham:
            for i in range([9, 1, 4, 2, 11, 3, 6, 5, 13, 7, 8, 12, 10, 14].index(n) + 1):      # số chấm = thứ tự nghe được, hai hàng bảy
                x, y = -w / 2 + 6 + (i % 7) * (w - 12) / 6, -5 - (i // 7) * 7
                g.ellipse(x, y, 2.6, 2.6, '#2a1d17', outline=False, shade_k=0, alpha=clamp(cham))
                g.glow(x, y, 8, '#ffd98a', .7 * cham)
    if chi:
        the(int(chi), 74, 92)
        return
    W, D_, S_ = 418., 158., 26.
    if khay:
        contact(g, 0, 0, 214, 7, .36)
        c = '#7a5236'
        ob(g, L([(-W / 2, -12), (W / 2, -12), (W / 2 - S_, -D_), (-W / 2 + S_, -D_)]), [shade(c, -.06), shade(c, .18)], 2.8, (0, -D_), (0, 0), kind='go', rot=90, a=.5)
        ob(g, L([(-W / 2, -12), (W / 2, -12), (W / 2, 0), (-W / 2, 0)]), [shade(c, .06), shade(c, -.3)], 2.8, kind='go', rot=90)
    A = list(range(1, 15))
    B = [9, 1, 4, 2, 11, 3, 6, 5, 13, 7, 8, 12, 10, 14]
    k = ease(clamp(xep))

    def cho(i):
        row, col = divmod(i, 7)
        return (col - 3) * (53 if row == 0 else 57), (-88 if row == 0 else -20), (.90 if row == 0 else 1.)
    ds = []
    for n in A:
        (x0, y0, s0), (x1, y1, s1) = cho(A.index(n)), cho(B.index(n))
        r = rnd(f'lệch{n}')
        z = 4 * k * (1 - k) if x0 != x1 or y0 != y1 else 0
        ds.append((lerp(y0, y1, k), n, lerp(x0, x1, k), lerp(s0, s1, k), r.uniform(-3, 3), z))
    for y, n, x, s, r, z in sorted(ds):
        if keo and keo[0] == n:
            z = max(z, clamp(keo[1]))
        g.c.save()
        g.c.translate(x, y - 16 * z)
        g.c.concat(skia.Matrix().setAll(s, -.07 * x / 200, 0, 0, s * .78, 0, 0, 0, 1))
        g.c.rotate(r)
        soft(g, L([(-22, 5 + 20 * z), (26, 5 + 20 * z), (26, -66 + 16 * z), (-20, -66 + 16 * z)]), '#140c08', .42, 3 + 3 * z)
        the(n, 47, 74)
        g.c.restore()


# ================================================================ Bắc hà 1945
def _bao_coi(g, x, y, n, w=112., h=62., rot=0., phai=0., la=False):
    """Bao cói nằm ngang, hai đầu túm khâu lạt; số viết vôi ở mặt trước. Gốc ở đáy giữa bao."""
    r = rnd(f'bao{n}')
    c = mix('#c2a468', '#a98a4e', r.random())
    with g.at(x, y, rot=rot):
        if la:                                                                     # lá chuối lót
            ob(g, S([(-w * .58, 4), (-w * .3, -8), (w * .2, -6), (w * .62, 3), (w * .2, 9), (-w * .3, 8)]), ['#7d9a4e', '#4f6b32'], 2.2)
            g.curve([(-w * .55, 3), (0, 1), (w * .58, 3)], 2, '#b3c987', .7)
        for k in (-1, 1):                                                          # tai bao túm lạt
            ob(g, L([(k * w * .46, -h * .62), (k * w * .60, -h * .80), (k * w * .565, -h * .52), (k * w * .61, -h * .26), (k * w * .46, -h * .34)]), [shade(c, .1), shade(c, -.36)], 2.2)
        p = S([(-w * .42, -2), (-w * .50, -h * .3), (-w * .48, -h * .70), (-w * .30, -h * .97), (0, -h * 1.02), (w * .30, -h * .96), (w * .48, -h * .70), (w * .50, -h * .3), (w * .42, -2), (0, 2)])
        ob(g, p, [shade(c, .30), c, shade(c, -.42)], 2.8, (0, -h), (0, 0))
        with g.clip(p):                                                            # sợi cói đan
            for i in range(-1, 15):
                xx = -w * .54 + i * w * .083
                g.curve([(xx, 2), (xx + 5, -h * .5), (xx, -h * 1.05)], 2.6, shade(c, -.34 if i % 2 else .34), .38)
            for i in range(8):
                yy = -4 - i * h * .13
                g.curve([(-w * .55, yy), (0, yy - 3), (w * .55, yy)], 2.4, shade(c, -.42), .42)
            for k in (-1, 1):
                g.curve([(k * w * .40, 2), (k * w * .435, -h * .5), (k * w * .40, -h)], 3, '#e8d7a6', .8)
        a = 1 - .78 * clamp(phai)
        so(g, n, 0, -h * .49, h * .74, '#fffdf4', a, r.uniform(-6, 6))
        with g.clip(p):
            for i in range(int(7 * a)):
                g.ellipse(r.uniform(-30, 30), r.uniform(-h * .8, -h * .1), 1.7, 1.7, '#fffdf4', outline=False, shade_k=0, alpha=.7 * a)


@asset('HC-PRP-086', 'Mười hai bao cói đánh số vôi trắng', era='WW2', basis='bao cói đựng gạo Nam Bộ chở ra Bắc trong nạn đói 1945, số quét vôi; dựng khái quát', w=564, h=174)
def bao_coi(g, con=12, phai=0., rong=True, chi=0, bui=0.):
    """Đống bao trên đất, gốc ở sàn giữa. con: số bao còn đầy (dùng theo thứ tự 1, 2, 3…; bao 12 thóc giống luôn nằm trên cùng, lót lá chuối); rong: bao đã hết gấp xếp bên phải; phai: 0..1 số vôi mờ; chi=n: chỉ một bao mang số n, gốc ở đáy bao."""
    if chi:
        contact(g, 0, 0, 58, 6, .42)
        _bao_coi(g, 0, 0, int(chi), phai=phai, la=int(chi) == 12)
        return
    con = int(clamp(con, 0, 12))
    b = 1
    while b + max(0, b - 1) + max(0, b - 2) < con:
        b += 1
    if con:
        contact(g, 0, 0, b * 53, 9, .44)
    n, hang = 13 - con, []
    for row, cap in enumerate((b, b - 1, b - 2)):
        for i in range(max(0, cap)):
            if n <= 12:
                hang.append((row, i - (cap - 1) / 2, n))
                n += 1
    for row, u, m in hang:
        r = rnd(f'xếp{m}')
        dau = m == 12
        _bao_coi(g, u * 107 + r.uniform(-3, 3), -row * 55 + (2 if row == 0 else 0), m, rot=r.uniform(-2, 2), phai=phai, la=dau)
    if rong and con < 12:
        x = b * 53 + 46 if con else 0
        k = 12 - con
        contact(g, x, 0, 44, 5, .4)
        for i in range(min(k, 11)):
            c = shade('#b3955a', rnd(f'rỗng{i}').uniform(-.12, .16))
            ob(g, S([(x - 40, -i * 7), (x + 38, -i * 7 + 1), (x + 42, -i * 7 - 6), (x + 36, -i * 7 - 10), (x - 38, -i * 7 - 10), (x - 43, -i * 7 - 5)]), [shade(c, .2), shade(c, -.3)], 2.2)
            g.line([(x - 34, -i * 7 - 5), (x + 34, -i * 7 - 4)], 1.8, shade(c, -.4), .6)


@asset('HC-PRP-087', 'Nồi gang lớn nấu cháo', era='WW2', basis='nồi gang đúc hai quai của bếp phát chẩn Việt Nam 1945, kê ba ông đồ rau đá trên cát, phên tre chắn gió', w=388, h=244)
def noi_gang(g, lua_=1., muc=.9, soi=1., muoi=True, phen=True, bat=4, vung=True):
    """Gốc ở cát giữa bếp. lua_: 0 tắt … 1 cháy; muc: 0..1 mực cháo; soi: 0..1 bọt trào trắng; muoi: gáo cán dài cắm trong nồi; phen: phên tre che gió phía sau; bat: số bát úp chồng bên trái; vung: vung tựa bên phải."""
    k = clamp(lua_)
    f = k * (1 + .1 * math.sin(g.t * 8.3) + .07 * math.sin(g.t * 13.1))
    if phen:
        c = '#b99a5e'
        contact(g, 20, -10, 170, 7, .3)
        for x, h in ((-128, 214), (18, 226), (164, 208)):
            rod(g, (x, -6), (x + (x - 18) * .04, -h), 7, '#9a7c46')
        with g.at(18, -14):
            p = L([(-150, 0), (150, 0), (155, -178), (-155, -184)])
            ob(g, p, [shade(c, .16), shade(c, -.26)], 2.8)
            with g.clip(p):
                for i in range(15):                                                # nan đan chéo to bản
                    for j in range(9):
                        x, y = -154 + i * 21.4, -2 - j * 21
                        if (i + j) % 2:
                            g.poly([(x, y), (x + 21, y), (x + 21, y - 20), (x, y - 20)], shade(c, .24), width=1.4, shade_k=0)
                        else:
                            g.poly([(x, y), (x + 21, y), (x + 21, y - 20), (x, y - 20)], shade(c, -.16), width=1.4, shade_k=0)
                            g.line([(x + 10, y), (x + 10, y - 20)], 1.4, shade(c, -.4), .6)
            for y in (-2, -92, -181):
                g.line([(-152, y), (152, y + (3 if y < -100 else 0))], 8, shade(c, -.62))
                g.line([(-152, y), (152, y + (3 if y < -100 else 0))], 5, shade(c, .10))
    contact(g, 0, 0, 118, 10, .46)
    g.poly([(-104, 8), (-70, -4), (0, -7), (74, -4), (108, 8), (50, 15), (-46, 15)], '#4a3f38', outline=False, smooth=True, shade_k=0, alpha=.75)
    da = '#8d8a82'
    ob(g, S([(-14, -2), (-20, -28), (-2, -44), (18, -40), (24, -14), (16, -2)]), [shade(da, -.2), shade(da, -.5)], 2.4, kind='dat', a=.4)
    for i, (x0, x1, y) in enumerate(((-96, 10, -8), (92, -14, -10), (-60, 34, -3), (66, -36, -2))):               # củi dạt
        ob(g, tube([(x0, y - 2), ((x0 + x1) / 2, y - 7), (x1, y - 4)], 13, 9), ['#a89478', '#5f4d3b'], 2.2, kind='go', rot=90)
        if k:
            g.glow(x1, y - 6, 22, '#ff7a2a', .6 * f)
    if k:
        lua(g, 0, -4, 126, 58 * f, min(1, f))
    for x, s in ((-74, 1), (74, -1)):
        ob(g, S([(x - 24, 4), (x - 28, -18), (x - 14, -46), (x + 10, -48), (x + 26, -22), (x + 24, 4)]), [shade(da, .2), shade(da, -.42)], 2.8, kind='dat', a=.5)
        if k:
            g.glow(x + 18 * s, -20, 26, '#ff8a2e', .32 * f)
    # nồi: đáy bầu, miệng loe, đai đúc nổi
    with g.at(0, -36):
        R0, h, e = 98., 108., 19.
        g.c.drawPath(O(0, -h, R0 + 6, e + 2), g.paint('#1f1e21'))
        c = '#46464b'
        chao = '#efe6d2'
        with g.clip(O(0, -h, R0, e)):
            g.c.drawPath(O(0, -h, R0, e), g.paint('#2a292c'))
            yy = lerp(30, 5, clamp(muc))
            fill(g, O(0, -h + yy, R0, e), ['#fffaf0', shade(chao, -.1)], (0, -h - e), (0, -h + e))
            if soi:
                for i in range(int(17 * soi)):
                    r = rnd(f'bọt{i}')
                    a, q = r.uniform(0, TAU), math.sqrt(r.random())
                    u = (g.t * r.uniform(.8, 1.6) + r.random()) % 1
                    rr = (4 + 9 * r.random()) * math.sin(math.pi * u)
                    g.ellipse(q * R0 * .84 * math.cos(a), -h + yy + q * e * .8 * math.sin(a), rr, rr * .5, '#ffffff', outline='#c9bca2', width=1.4, shade_k=0, alpha=.95)
        p = skia.Path()
        p.moveTo(-R0 - 6, -h)
        p.cubicTo(-R0 + 10, -h + 22, -R0 - 16, -h * .46, -R0 * .66, -h * .14)
        p.cubicTo(-R0 * .4, 7, R0 * .4, 7, R0 * .66, -h * .14)
        p.cubicTo(R0 + 16, -h * .46, R0 - 10, -h + 22, R0 + 6, -h)
        p.arcTo(skia.Rect.MakeLTRB(-R0 - 6, -h - e, R0 + 6, -h + e), 0, 180, False)
        p.close()
        cyl(g, p, c, 3.2, hi=.30, lo=-.5, kind='min', a=.35)
        with g.clip(p):
            for y, w_ in ((-64, 3.4), (-56, 2)):
                g.curve([(-104, y), (0, y + 17), (104, y)], w_, shade(c, .24), .7)
            if k:
                g.glow(0, 6, 92, '#ff7a2a', .5 * f, sy=.5)
            soft(g, O(0, 4, 88, 26), '#0f0d0e', .55, 12)                              # muội
        q = skia.Path()
        q.addArc(skia.Rect.MakeLTRB(-R0 - 6, -h - e, R0 + 6, -h + e), 0, 180)
        g.c.drawPath(q, g.stroke_paint(shade(c, .42), 3.4))
        for s in (-1, 1):                                                          # quai tai
            net(g, [(s * 96, -h + 28), (s * 122, -h + 24), (s * 124, -h + 48), (s * 99, -h + 52)], 8, shade(c, .12), 3)
        if soi > .6:                                                               # cháo trào vắt qua miệng
            ob(g, S([(-52, -h + 14), (-34, -h + 18), (-36, -h + 40 + 3 * math.sin(g.t * 2)), (-43, -h + 47 + 3 * math.sin(g.t * 2)), (-50, -h + 36)]), ['#fffaf0', '#d9cdb2'], 2)
        if muoi:
            a = 3 * math.sin(g.t * 1.3)
            rod(g, (30 + a * .4, -h + 6), (104 + a, -h - 94), 8, '#a87a48')
            g.ellipse(30 + a * .4, -h + 8, 20, 7, '#6b4a30', width=2.4)
            g.ellipse(30 + a * .4, -h + 7, 14, 4, '#fff6e2', outline=False, shade_k=0)
    if k or soi:
        steam(g, 0, -156, 110, 46, a=.34 * max(k, soi), n=9, key='cháo', sway=26)
    for i in range(int(bat)):                                                      # chồng bát sành úp
        x, y = -168, -i * 13
        if i == 0:
            contact(g, x, 0, 32, 4, .4)
        ob(g, S([(x - 30, y), (x - 24, y - 14), (x - 12, y - 21), (x + 12, y - 21), (x + 24, y - 14), (x + 30, y)]), ['#e6dfcc', '#a39a84'], 2.4, kind='dat', a=.3)
        g.curve([(x - 27, y - 5), (x, y - 2), (x + 27, y - 5)], 2.4, '#4a6a94', .8)
    if vung:
        with g.at(172, 0, rot=-14):
            contact(g, 2, 2, 34, 4, .4)
            ob(g, O(0, -50, 22, 50), ['#77777d', '#37373b'], 3, kind='min')
            g.c.drawPath(O(-2, -50, 15, 40), g.stroke_paint('#8f8f96', 2, .7))
            net(g, [(-8, -58), (-20, -56), (-20, -44), (-8, -42)], 6, '#55555b', 2.6)


# ================================================================ Camargue 1942
def _liem(g, s=1., c='#9aa0a6'):
    """Liềm gặt lúa: chuôi gỗ ngắn dọc trục x, gốc ở chỗ nắm."""
    with g.at(0, 0, scale=s):
        ob(g, S([(-26, -6), (-22, 7), (20, 6), (25, 0), (20, -6)]), ['#b98650', '#75502e'], 2.6, kind='go', rot=90)
        g.line([(20, -5), (20, 5)], 5, '#6a6d74')
        p = S([(22, -4), (46, -8), (74, -26), (90, -56), (88, -90), (70, -114), (42, -124), (68, -120), (92, -104), (106, -76), (106, -48), (92, -18), (64, 4), (24, 6)])
        ob(g, p, ['#cfd4d8', c, '#5d646b'], 2.6, (90, -100), (30, 4))
        g.curve([(46, -6), (74, -24), (89, -54), (87, -88)], 2, '#f2f5f6', .8)


def _bo_ma(g, h=150., key='mạ', sw=0.):
    """Bó mạ buộc lạt, gốc ở đáy rễ; h: chiều cao tới ngọn."""
    r = rnd(key)
    for i in range(22):
        x = r.uniform(-20, 20)
        g.curve([(x * .7, -30), (x + r.uniform(-4, 4), -12), (x * 1.2 + r.uniform(-6, 6), r.uniform(0, 5))], 2.4, r.choice(('#d9c79c', '#b89c6c', '#8a6e48')), .95)
    for lop in range(2):
        for i in range(30):
            u = r.uniform(-1, 1)
            hh = h * r.uniform(.72, 1.) * (1 - .12 * abs(u))
            c = r.choice(('#6f9a3e', '#8ab54c', '#5b8534', '#a3c65e'))
            tip = u * 58 + sw * (.6 + .4 * abs(u)) + r.uniform(-6, 6)
            pts = [(u * 16, -24), (u * 12, -52), (u * 34, -hh * .72), (tip, -hh + 10 * abs(u))]
            if lop == 0:
                g.curve(pts, 6.4, '#26361a')
            else:
                g.curve(pts, 3.8, c)
    ob(g, S([(-17, -44), (0, -40), (17, -44), (17, -56), (0, -52), (-17, -56)]), ['#e6d08c', '#a88a48'], 2.4)
    g.line([(-16, -48), (16, -48)], 1.8, '#7d6430', .8)
    nut(g, 8, -48, .6, '#e6d08c')


@asset('HC-PRP-088', 'Bó mạ, liềm, sào đo nước có vạch', era='WW2', basis='bó mạ cấy, liềm gặt và sào khắc vạch đo mực nước ruộng lúa Camargue 1941–1945 do lính thợ Đông Dương trồng', w=298, h=318)
def bo_ma(g, chi=None, nuoc=0., muc=.32, gio=1., dem=1):
    """Gốc ở đất dưới bó mạ. chi: 'ma' (nắm giữa bó), 'liem' (nắm chuôi, lưỡi về trước), 'sao' (nắm giữa sào) để cầm một món. nuoc: 0..1 vạt nước ruộng quanh chân sào; muc: 0..1 vạch ướt trên sào; dem: số bó phụ nằm bên."""
    sw = 5 * gio * math.sin(g.t * 1.1)

    def sao(h):
        c = '#d2b27a'
        ob(g, L([(-7, 0), (7, 0), (6, -h), (-6, -h)]), [shade(c, .16), shade(c, -.16)], 2.6, kind='go', a=.4)
        ob(g, L([(-5, 14), (5, 14), (7, 0), (-7, 0)]), ['#8d9097', '#4a4c52'], 2.2)
        n = int(h / 24)
        for i in range(1, n):
            y = -i * 24
            if i % 2:
                g.poly([(-6.6, y), (6.6, y), (6.6, y - 24), (-6.6, y - 24)], '#b8382c', width=1.6, shade_k=.1)
            g.line([(-7, y), (4 if i % 5 else 7, y)], 2.6, '#241a14')
        ym = -h * muc
        g.poly([(-6.4, 0), (6.4, 0), (6.4, ym), (-6.4, ym)], '#2b3a3a', outline=False, shade_k=0, alpha=.38)
        g.line([(-9, ym), (9, ym)], 3, '#e8f2f2', .85)
    if chi == 'liem':
        _liem(g, 1.)
        return
    if chi == 'ma':
        with thang(g, 12):
            g.c.translate(0, 50)
            _bo_ma(g, 140, 'mạ tay', sw)
        return
    if chi == 'sao':
        with thang(g, 0):
            g.c.translate(0, 190)
            sao(300)
        return
    if nuoc:
        song(g, -190, 190, -2, 30, '#6f8f86', 'nước ruộng', clamp(nuoc))
    else:
        contact(g, 0, 0, 40, 6, .42)
        contact(g, -84, -6, 16, 4, .42)
        contact(g, 74, 0, 58, 5, .36)
    with g.at(-84, -6, rot=-2):
        sao(312)
        if not nuoc:
            mo_dat(g, 0, 4, 17, 8, '#6a5a44', 'chân sào', 3)
    for i in range(int(dem)):                                                      # bó phụ nằm nghiêng
        with g.at(-34 + i * 40, -14, rot=-68, scale=.72):
            _bo_ma(g, 140, f'mạ phụ{i}', 0)
    _bo_ma(g, 176, 'mạ chính', sw)
    if nuoc:                                                                       # ruộng ngập: liềm móc trên sào
        with g.at(-74, -196, rot=100):
            g.line([(-6, -14), (6, 12)], 3, '#ddc58c')
            _liem(g, .8)
    else:
        with g.at(60, -10, rot=8):                                                   # liềm đặt đất cạnh bó
            _liem(g, .96)


@asset('HC-PRP-089', 'Bảng đen, phấn và chứng chỉ có dấu đỏ', era='WW2', basis='bảng gỗ sơn đen trên giá ba chân ở lớp dạy trồng lúa trong kho thóc Camargue 1942; chứng chỉ có dấu trừu tượng', w=330, h=350)
def bang_den(g, viet=1., xoa=0., chung=True, chi=None, dau=1.):
    """Gốc ở sàn giữa giá. viet: 0..1 tiến độ hình cây lúa và các dòng phấn; xoa: 0..1 bụi phấn lau; chung: chứng chỉ kẹp ở góc bảng; dau: 0..1 dấu đỏ đã đóng. chi: 'chung' tờ chứng chỉ cầm tay (gốc giữa mép dưới), 'phan' viên phấn."""
    def chung_chi(w, h):
        ob(g, L([(-w / 2, 0), (w / 2, 0), (w / 2, -h), (-w / 2, -h)]), ['#f6ecd2', '#dccba2'], 2.6)
        g.c.drawPath(R(-w / 2 + w * .06, -h + w * .06, w * .88, h - w * .12, 1), g.stroke_paint('#7a6238', max(1.6, w * .018)))
        q = quad((-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0))
        g.line([q(.24, .20), q(.76, .20)], h * .07, '#3a2a1c')
        for v, a, b in ((.36, .16, .84), (.47, .16, .84), (.58, .16, .66), (.80, .14, .40)):
            g.line([q(a, v), q(b, v)], h * .028, MUC, .8)
        if dau:
            with g.at(*q(.70, .74), rot=-12):
                rr, a = h * .155, .9 * clamp(dau)
                g.c.drawPath(O(0, 0, rr, rr), g.stroke_paint('#c2241c', h * .034, a))
                g.c.drawPath(O(0, 0, rr * .68, rr * .68), g.stroke_paint('#c2241c', h * .016, a))
                for i in range(8):                                                 # dấu trừu tượng: tia ngắn quanh một chấm
                    t = i * TAU / 8
                    g.line([(rr * .28 * math.cos(t), rr * .28 * math.sin(t)), (rr * .52 * math.cos(t), rr * .52 * math.sin(t))], h * .022, '#c2241c', a)
                g.ellipse(0, 0, rr * .15, rr * .15, '#c2241c', outline=False, shade_k=0, alpha=a)
    if chi == 'chung':
        with thang(g, 0):
            g.c.translate(0, 8)
            chung_chi(96, 74)
        return
    if chi == 'phan':
        ob(g, R(-6, -4, 32, 8, 3), ['#ffffff', '#cfcabd'], 2)
        return
    c = '#9a6c40'
    contact(g, 0, 0, 142, 8, .36)
    q = tube([(6, -300), (34, -12)], 10, 9)                                          # chân sau
    ob(g, q, [shade(c, -.3), shade(c, -.5)], 2.4)
    for s in (-1, 1):
        ob(g, tube([(s * 22, -346), (s * 122, 0)], 12, 13), [shade(c, .16), shade(c, -.22)], 2.8, kind='go', a=.4)
    ob(g, R(-34, -350, 68, 15, 3), [shade(c, .24), shade(c, -.1)], 2.6, kind='go', rot=90)
    with g.at(0, -92, rot=-.6):
        W, H = 292., 204.
        ob(g, R(-W / 2, -H, W, H, 3), [shade(c, .2), shade(c, -.16)], 3, kind='go', a=.5)
        p = R(-W / 2 + 11, -H + 11, W - 22, H - 22, 1)
        ob(g, p, ['#33403b', '#222c29'], 2.4, kind='min', a=.3)
        with g.clip(p):
            r = rnd('bụi phấn')
            for i in range(9 + int(16 * xoa)):
                x, y = r.uniform(-120, 120), r.uniform(-H + 30, -26)
                g.line([(x - 30, y + r.uniform(-9, 9)), (x + 30, y + r.uniform(-9, 9))], r.uniform(9, 20), '#cfd6cf', .05 + .08 * xoa, 4)
            ph, v = '#f3f3ea', clamp(viet)
            a = 1 - .75 * clamp(xoa)

            def net_(pts, w, u0, u1):                                               # nét phấn hiện dần theo tiến độ
                kk = clamp((v - u0) / (u1 - u0))
                if kk <= 0:
                    return
                n = max(2, int(len(pts) * kk + .5))
                g.curve(pts[:n], w, ph, a * .95)
                g.curve(pts[:n], w * 2.2, ph, a * .12)
            net_([(-126, -40), (-100, -43), (-76, -39), (-48, -42), (-22, -40)], 3.2, 0, .1)                # mặt nước
            net_([(-126, -30), (-100, -33), (-76, -29), (-48, -32), (-22, -30)], 2, .05, .15)
            for i, (dx, hh, u) in enumerate(((-40, 74, 0), (-24, 98, .04), (26, 92, .08), (42, 70, .12))):      # lá lúa: nhọn, thẳng
                net_([(-72, -36), (-72 + dx * .35, -36 - hh * .5), (-72 + dx, -36 - hh)], 3, .10 + u, .22 + u)
            for i, (dx, hh, u) in enumerate(((-34, 122, 0), (2, 136, .06), (38, 118, .12))):               # ba bông trĩu hạt
                k_ = -1 if dx < 0 else 1
                goc_, dinh_ = (-72 + dx * .1, -36), (-72 + dx * .62, -36 - hh)
                bong = [(dinh_[0] + k_ * 11 * math.sin(q / 5 * 1.9), dinh_[1] - 5 * math.sin(q / 5 * 3.1) + (q / 5) ** 2 * 32) for q in range(6)]
                net_([goc_, (-72 + dx * .3, -36 - hh * .5), dinh_, *bong], 3, .26 + u, .40 + u)
                if v > .42 + u:
                    for q, (x, y) in enumerate(bong):
                        for z in (-1, 1):
                            g.ellipse(x + z * 4.6, y + 2 + z, 4.6, 2.6, ph, outline=False, shade_k=0, alpha=a * .95, rot=62 * z)
            net_([(-76, -26), (-80, -20), (-88, -17)], 2, .44, .46)
            net_([(-70, -26), (-66, -20), (-58, -17)], 2, .44, .46)
            net_([(-130, -26), (-130, -60), (-130, -100), (-130, -150)], 2.6, .46, .54)                     # thước mực nước
            for i in range(5):
                net_([(-134, -40 - i * 24), (-126, -40 - i * 24)], 2.6, .5 + i * .01, .52 + i * .01)
            for i in range(6):                                                     # dòng ghi: vạch
                y = -160 + i * 23
                u = 10.
                rr = rnd(f'dòng phấn{i}')
                while u < (104 if i % 3 else 76):
                    d = rr.uniform(9, 24)
                    net_([(u, y), (u + d * .5, y + rr.uniform(-1.5, 1.5)), (u + d, y)], 3.6, .55 + i * .07, .60 + i * .07)
                    u += d + 7
        ob(g, R(-W / 2 - 8, -3, W + 16, 11, 2), [shade(c, .28), shade(c, -.16)], 2.6, kind='go', rot=90)      # máng phấn
        for x, w_, cc in ((-96, 24, '#ffffff'), (-64, 15, '#f6e6b0'), (-42, 19, '#ffffff')):
            ob(g, R(x, -10, w_, 7, 2.5), [cc, shade(cc, -.22)], 1.8)
        ob(g, S([(20, -3), (24, -15), (48, -18), (70, -14), (76, -3)]), ['#a86a5a', '#6f3f36'], 2.2, kind='min')
        if chung:
            with g.at(104, 12, rot=4):
                g.c.translate(0, -4)
                chung_chi(104, 80)
                ob(g, R(-8, -87, 16, 13, 2), ['#d9b98a', '#94683c'], 2)               # kẹp gỗ


# ================================================================ Leningrad 1941–1942
def _khung(g, x, y, w, h, b, rot=0., oval=False, c='#c9973c', key='khung', day_=0.):
    """Khung mạ vàng rỗng, gốc giữa cạnh dưới; b: bề rộng nẹp. Lòng khung trong suốt."""
    with g.at(x, y, rot=rot):
        if oval:
            ng, tr = O(0, -h / 2, w / 2, h / 2), O(0, -h / 2, w / 2 - b, h / 2 - b)
        else:
            ng, tr = R(-w / 2, -h, w, h, 2), R(-w / 2 + b, -h + b, w - 2 * b, h - 2 * b, 1)
        if day_:
            g.line([(-w * .28, -h + 4), (0, -h - day_), (w * .28, -h + 4)], 2.4, '#4a3a2a')
        ob(g, cut(ng, tr), [shade(c, .42), c, shade(c, -.42)], 3, (-w / 2, -h), (w / 2, 0), kind='min', a=.2)
        for k, cc, ww in ((.24, shade(c, -.5), 2.6), (.30, shade(c, .6), 1.6), (.74, shade(c, -.55), 3), (.82, shade(c, .5), 1.6)):
            d = b * k
            p = O(0, -h / 2, w / 2 - d, h / 2 - d) if oval else R(-w / 2 + d, -h + d, w - 2 * d, h - 2 * d, 2)
            g.c.drawPath(p, g.stroke_paint(cc, ww, .9))
        if oval:
            n = int((w + h) / 13)
            for i in range(n):
                t = i * TAU / n
                g.ellipse((w / 2 - b * .5) * math.cos(t), -h / 2 + (h / 2 - b * .5) * math.sin(t), b * .15, b * .15, shade(c, .5), outline=shade(c, -.6), width=1.4, shade_k=0)
            return
        for px, py, sx, sy in ((-1, -1, 1, 1), (1, -1, -1, 1), (-1, 1, 1, -1), (1, 1, -1, -1)):              # hoa lá bốn góc
            X, Y = px * (w / 2 - b * .5), -h / 2 + py * (h / 2 - b * .5)
            for dx, dy in ((0, 0), (sx * b * .74, 0), (0, sy * b * .74), (sx * b * 1.36, 0), (0, sy * b * 1.36)):
                rr = b * (.44 if dx == dy == 0 else .33 if abs(dx) + abs(dy) < b else .22)
                g.ellipse(X + dx, Y + dy, rr, rr, shade(c, .34), outline=shade(c, -.6), width=2, shade_k=.16)
            g.ellipse(X, Y, b * .16, b * .16, shade(c, -.4), outline=False, shade_k=0)
        for i in range(1, int(w / (b * 1.1))):                                      # hạt chuỗi cạnh ngang
            u = -w / 2 + b * 2.4 + i * b * .62
            if u < w / 2 - b * 2.2:
                for yy in (-b * .5, -h + b * .5):
                    g.ellipse(u, yy, b * .13, b * .13, shade(c, .55), outline=shade(c, -.55), width=1.2, shade_k=0)


@asset('HC-PRP-090', 'Khung tranh rỗng nhiều cỡ, thùng gỗ đánh dấu', era='WW2', basis='khung gỗ mạ vàng để lại và thùng gỗ sơ tán hiện vật của bảo tàng Leningrad 1941–1942; ký hiệu trên thùng là hình trừu tượng', w=554, h=268)
def khung_tranh(g, treo=False, nap=.35, khay=0., bui=0., tuyet=0., chi=None, rom_=True):
    """Mặc định khung dựng trên sàn, tựa nhau bên thùng. treo=True: ba khung treo trên tường (gốc ở sàn dưới khung giữa, mép dưới khung lớn cao 150). nap: 0 thùng đóng … 1 nắp mở hẳn; khay: 0..1 khung nhỏ nằm làm khay chia bánh trước thùng; tuyet: 0..1 tuyết đọng mép dưới. chi='nho': khung nhỏ cầm tay, gốc giữa cạnh dưới."""
    if chi:
        _khung(g, 0, 8, 92, 112, 15)
        return

    def phu(x, y, w):
        if tuyet:
            ob(g, S([(x - w / 2, y + 3), (x - w * .3, y - 7 * tuyet), (x + w * .1, y - 11 * tuyet), (x + w * .4, y - 6 * tuyet), (x + w / 2, y + 3)]), ['#ffffff', '#d5dde4'], 1.8)
    if treo:
        for x, y, w, h, b, o in ((-10, -152, 230, 170, 24, False), (-196, -176, 104, 128, 17, True), (170, -168, 92, 124, 15, False)):
            soft(g, O(x + 7, y - h / 2 + 8, w / 2, h / 2) if o else R(x - w / 2 + 7, y - h + 8, w, h, 2), '#241a12', .16, 8)
            _khung(g, x, y, w, h, b, 0, o, day_=26)
            g.ellipse(x, y - h - 26, 4, 4, '#6a5a3a')
            phu(x, y - 2, w * .84)
        return
    contact(g, -128, 0, 150, 8, .38)
    contact(g, 150, 0, 142, 9, .42)
    _khung(g, -150, 0, 196, 262, 27, -2)                                             # khung lớn dựng sau
    phu(-160, -1, 170)
    _khung(g, -58, 4, 168, 124, 20, 3, c='#b9863a')
    _khung(g, -208, 7, 84, 108, 15, -7, True, c='#d2a550')
    # thùng gỗ
    c = '#b08d5c'
    x0, w, h, d, e = 38., 192., 98., 62., 44.
    T, U, V = hop(g, x0, 0, w, h, d, e, c, 3, mat=False)
    k = ease(clamp(nap))
    if k > .02:
        ob(g, L(manh(U, .03, .06, .97, .94)), ['#2c1f16', '#4a3626'], 2)
        if rom_:
            r = rnd('dăm bào')
            for i in range(26):
                x, y = U(r.uniform(.08, .92), r.uniform(.2, .95))
                g.curve([(x, y), (x + r.uniform(4, 10), y - r.uniform(6, 14)), (x + r.uniform(10, 18), y - 2), (x + r.uniform(6, 12), y + 3)], 3, r.choice(('#e8cf98', '#d2b273', '#f2e2b8')))
    ob(g, L([T(0, 0), T(1, 0), T(1, 1), T(0, 1)]), [shade(c, .14), shade(c, -.22)], 3, kind='go', rot=90, a=.5)
    for v in (.34, .67):
        g.line([T(0, v), T(1, v), V(1, v)], 2.2, shade(c, -.55), .8)
    for u in (.07, .93):
        ob(g, L(manh(T, u - .055, -.02, u + .055, 1.01)), [shade(c, .24), shade(c, -.14)], 2.4, kind='go', a=.4)
        dots(g, [T(u, .12), T(u, .92)], 4, 17, '#4a4038')
    for u in (.12, .88):
        ob(g, L(manh(V, u - .07, -.02, u + .07, 1.01)), [shade(c, -.06), shade(c, -.36)], 2.2)
    son = '#26211e'                                                                # ký hiệu sơn: mũi tên lên, khung nhỏ, số vạch
    for u in (.24, .34):
        a, b = T(u, .74), T(u, .28)
        g.line([a, b], 5, son, .88)
        g.poly([(b[0] - 9, b[1] + 6), (b[0] + 9, b[1] + 6), (b[0], b[1] - 11)], son, outline=False, shade_k=0, alpha=.88)
    g.line([T(.19, .84), T(.39, .84)], 5, son, .88)
    g.c.drawPath(L([T(.50, .24), T(.80, .24), T(.80, .62), T(.50, .62)]), g.stroke_paint('#a8322a', 5, .9))
    g.line([T(.50, .24), T(.80, .62)], 4, '#a8322a', .9)
    for i in range(4):
        g.line([T(.52 + i * .08, .74), T(.52 + i * .08, .88)], 4.4, son, .88)
    g.c.save()                                                                    # nắp
    if k > .02:
        a, b = U(0, 0), U(1, 0)
        n0, n1 = (a[0] + 10 * k, a[1] - 104 * k), (b[0] + 10 * k, b[1] - 104 * k)
        if k < .5:                                                                 # hé: nắp gác nghiêng trên miệng
            m0, m1 = U(0, 1), U(1, 1)
            z = 42 * k
            nap_ = L([(m0[0] - 14, m0[1] - 3), (m1[0] - 26, m1[1] - 3 - z * .4), (b[0] + 4, b[1] - 8 - z), (a[0] - 2, a[1] - 6 - z * .7)])
        else:
            nap_ = L([a, b, n1, n0])
        ob(g, nap_, [shade(c, .34), shade(c, -.04)], 3, kind='go', rot=90, a=.5)
        g.c.clipPath(nap_, skia.ClipOp.kIntersect, True)
        bb = nap_.getBounds()
        for q in (.36, .68):
            g.line([(bb.left(), lerp(bb.top(), bb.bottom(), q) + 4), (bb.right(), lerp(bb.top(), bb.bottom(), q) - 2)], 2.2, shade(c, -.5), .7)
    g.c.restore()
    if khay:                                                                       # khung nhỏ làm khay, vụn bánh chia phần
        a = clamp(khay)
        with g.at(28, 18, alpha=a):
            g.c.concat(skia.Matrix().setAll(1, -.45, 0, 0, .46, 0, 0, 0, 1))
            soft(g, R(-58, -88, 122, 98, 2), '#17100b', .4, 5)
            ob(g, R(-44, -80, 92, 74, 1), ['#efe6d2', '#cfc2a2'], 1.6)
            _khung(g, 0, 0, 118, 94, 15)
            for i in range(3):
                for j in range(2):
                    r = rnd(f'bánh{i}{j}')
                    ob(g, L([(-26 + i * 25, -28 - j * 26), (-10 + i * 25, -30 - j * 26), (-9 + i * 25, -44 - j * 26), (-24 + i * 25, -45 - j * 26)]), ['#8a5a34', '#4f3020'], 2, kind='dat')
                    for q in range(3):
                        g.ellipse(-28 + i * 25 + r.uniform(0, 22), -20 - j * 26 + r.uniform(-3, 3), 1.8, 1.8, '#6d452a', outline=False, shade_k=0)


@asset('HC-PRP-091', 'Quả lê sáp nhỏ', era='WW2', basis='quả sáp dùng làm mẫu tĩnh vật, đầu thế kỷ 20; phóng 1,6 lần', w=64, h=84, held=True)
def le_sap(g, held=True, mon=.3, soi=0., la=True):
    """Gốc ở lòng bàn tay, quả đứng trên các ngón. held=False: gốc ở đáy quả trên mặt phẳng, có bóng. mon: 0..1 sáp xước mờ, vết ngón tay; soi: 0..1 ánh sáng xuyên qua sáp."""
    c = '#d9b23e'
    with thang(g, 5 if held else 0, held):
        if held:
            g.c.translate(2, -2)
        else:
            contact(g, 0, 0, 24, 4, .42)
        p = S([(0, 0), (-15, -2), (-26, -14), (-26, -30), (-17, -43), (-12, -56), (-6, -64), (2, -66), (10, -62), (14, -52), (18, -40), (27, -27), (26, -11), (15, -1)])
        fill(g, p, [shade(c, .34), c, '#b87a2c'], (-20, -56), (22, -2))
        with g.clip(p):
            g.poly([(8, -66), (30, -40), (30, 0), (8, 2), (20, -20), (12, -44)], '#c2502e', outline=False, smooth=True, shade_k=0, alpha=.5, blur=5)      # má hồng tô tay
            g.c.drawPath(S([(-18, 2), (22, 2), (28, -14), (12, -5), (-12, -5)]), g.paint(shade(c, -.55), .5, 3))
            if soi:
                g.glow(0, -26, 34, '#fff0b0', .8 * soi)
            g.curve([(-3, -65), (-1, -34), (-2, -1)], 1.4, shade(c, -.42), .55)       # đường ghép khuôn
            r = rnd('sáp')
            for i in range(int(10 * mon)):
                x, y = r.uniform(-18, 18), r.uniform(-48, -8)
                g.line([(x, y), (x + r.uniform(4, 9), y + r.uniform(-4, 4))], 1.4, '#fff4cf', .7)
        g.c.drawPath(p, g.stroke_paint(shade(c, -.72), 2.8))
        g.poly([(-17, -40), (-11, -45), (-9, -30), (-14, -16), (-21, -20), (-21, -31)], '#fffbe8', outline=False, smooth=True, shade_k=0, alpha=.85)       # bóng sáp
        g.ellipse(-8, -55, 2.6, 4, '#fffbe8', outline=False, shade_k=0, alpha=.85, rot=14)
        net(g, [(2, -64), (4, -73), (10, -80)], 3.4, '#6b4a2c', 2.2)
        if la:
            ob(g, S([(5, -73), (16, -84), (31, -82), (23, -73), (13, -69)]), ['#7f9a52', '#4a6134'], 2)
            g.curve([(7, -73), (18, -78), (29, -81)], 1.4, '#c4d69a', .8)


# ================================================================ xưởng giấy washi 1944, 1987
def _dau_tay(g, s=1., c='#6d4a26', a=.6, giay='#d9ab5a'):
    """Dấu bàn tay trái úp xuống giấy: ngón cái bên phải, ngón út bên trái hơi cong. Gốc giữa lòng bàn tay."""
    with g.at(0, 0, scale=s):
        g.c.saveLayerAlpha(skia.Rect.MakeLTRB(-60, -80, 60, 50), int(255 * clamp(a)))
        p = S([(-19, -12), (-21, 4), (-17, 20), (-6, 27), (9, 26), (18, 15), (20, 0), (18, -13), (6, -18), (-8, -17)])
        g.c.drawPath(p, g.paint(c))
        for pts, w in ((((-15, -17), (-14, -36), (-13, -48)), 10), (((-5, -21), (-3, -44), (-2, -57)), 10.4), (((6, -21), (9, -42), (11, -54)), 10), (((20, 6), (32, -8), (37, -18)), 11), (((-19, -8), (-29, -21), (-29, -32), (-23, -39)), 8.6)):
            g.line(pts, w, c)
            for q in range(1, len(pts) - 1):                                        # khe đốt ngón
                (x0, y0), (x1, y1) = pts[q], pts[q + 1]
                d = math.dist(pts[q], pts[q + 1])
                nx, ny = -(y1 - y0) / d, (x1 - x0) / d
                g.line([(x0 + nx * w * .42, y0 + ny * w * .42), (x0 - nx * w * .42, y0 - ny * w * .42)], 1.5, giay, .8)
        for pts in ([(-16, -2), (-4, -7), (12, -4)], [(-15, 7), (0, 1), (14, -9)], [(12, -8), (3, 6), (6, 22)]):
            g.curve(pts, 1.8, giay, .85)
        g.c.restore()


@asset('HC-PRP-092', 'Mảnh giấy washi có dấu bàn tay trái', era='WW2', basis='giấy washi nhiều lớp quết hồ khoai nưa của xưởng nữ sinh Nhật 1944, mảnh còn lại năm 1987; dấu tay là chi tiết phim', w=130, h=160, held=True)
def giay_washi(g, held=True, gio=.5, soi=0., bia=False, uot=0., dau=1.):
    """Gốc ở lòng bàn tay, nắm mép trái, giấy dựng đứng quay mặt ra. held=False: gốc ở giữa mép dưới, giấy dựng tự do hoặc nằm trong bìa. gio: 0..1 giấy phồng rung; soi: 0..1 nắng xuyên giấy; bia: kẹp trong bìa cứng mở; uot: 0..1 hồ còn ướt; dau: độ rõ dấu tay."""
    with thang(g, 9 if held else 0, held):
        if held:
            g.c.translate(62, 44)                                                  # nắm giữa mép trái, giấy ở phía trước mặt chứ không che
        sw = gio * math.sin(g.t * 2.1)
        w, h = 116., 146.
        c = mix('#c99a4a', '#a87c36', uot)
        if bia:
            held or contact(g, 0, 4, 84, 6, .36)
            ob(g, L([(-w / 2 - 12, 8), (w / 2 + 12, 8), (w / 2 + 12, -h - 10), (-w / 2 - 12, -h - 10)]), ['#5d6470', '#3d434d'], 2.8, kind='min')
            ob(g, L([(-w / 2 - 12, 8), (-w / 2 - 12, -h - 10), (-w / 2 - 74, -h - 24), (-w / 2 - 74, 20)]), ['#6d7480', '#474d58'], 2.8, kind='min')
        r = rnd('mép xé')
        pts = []
        for i in range(9):                                                         # mép rách so le bốn phía
            pts.append((lerp(-w / 2, w / 2, i / 8) + r.uniform(-3, 3), -h + r.uniform(-5, 7) + 5 * sw * math.sin(i * .8)))
        for i in range(1, 9):
            pts.append((w / 2 + r.uniform(-7, 4) + 5 * sw * (1 - i / 8), lerp(-h, 0, i / 8)))
        for i in range(1, 8):
            pts.append((lerp(w / 2, -w / 2, i / 8), r.uniform(-6, 2)))
        for i in range(8):
            pts.append((-w / 2 + r.uniform(-4, 7) + 5 * sw * (i / 8), lerp(0, -h, i / 8)))
        p = L(pts)
        ob(g, p, [shade(c, .30), c, shade(c, -.26)], 2.6, (-w / 2, -h), (w / 2, 0), kind='dat', a=.3)
        with g.clip(p):
            if soi:
                g.glow(10, -h * .6, 120, '#ffe6a0', .7 * soi)
            for i in range(34):                                                    # sợi dó
                x, y, a = r.uniform(-w / 2, w / 2), r.uniform(-h, 0), r.uniform(0, 6.28)
                l = r.uniform(6, 16)
                g.curve([(x, y), (x + l * math.cos(a), y + l * math.sin(a)), (x + l * 1.6 * math.cos(a + .6), y + l * 1.6 * math.sin(a + .6))], 1.4, '#f3dca4' if i % 3 else '#7d5a28', .5)
            for u in (-.17, .18):                                                  # mép chồng lớp dán
                g.line([(w * u, -h), (w * u + 4, 0)], 2.6, shade(c, -.36), .55)
                g.line([(w * u + 3, -h), (w * u + 7, 0)], 1.6, shade(c, .5), .5)
            with g.at(-1, -58 + 2 * sw, rot=-4):
                _dau_tay(g, 1.34, '#54340f', .74 * clamp(dau))
            nep(g, [(-w / 2, -h * .9), (-w * .2, -h * .82), (w * .1, -h * .95)], 2.4, c)
            if uot:
                g.curve([(-w * .4, -h * .2), (-w * .42, -h * .6), (-w * .3, -h * .9)], 7, '#ffffff', .35 * uot)


def _hac(g, s=1., c='#c2483a', mo=0., vo=0.):
    """Hạc giấy, gốc giữa thân; mo: 0 gấp trọn … 1 thành tờ vuông phẳng (bốn tam giác trở về bốn góc); vo: vỗ cánh."""
    k = ease(clamp(mo))
    f = 7 * vo

    def m(a, b):
        return [(lerp(x0, x1, k) * s, lerp(y0, y1, k) * s) for (x0, y0), (x1, y1) in zip(a, b)]
    ta, tb, tc, td, tam = (-30, 4), (4, -11), (30, 3), (-3, 19), (0, 4)              # tờ giấy nhìn chếch
    w_ = 1.9 * max(.55, min(1.3, s))
    g.poly(m([(-3, 1), (-22, -18), (-4, -6)], [tam, ta, td]), shade(c, -.20), width=w_, shade_k=.05)                    # đuôi
    g.poly(m([(-7, 0), (-1, -31 + f), (9, -2)], [tam, tb, ta]), shade(c, -.10), width=w_, shade_k=.05)                 # cánh xa
    g.poly(m([(2, 1), (23, -17), (6, -7)], [tam, tc, tb]), shade(c, .10), width=w_, shade_k=.05)                       # cổ
    if k < .6:
        a = 1 - k / .6
        dx, dy = lerp(23, tc[0], k) - 23, lerp(-17, tc[1], k) + 17
        g.poly([((23 + dx) * s, (-17 + dy) * s), ((32 + dx) * s, (-11 + dy) * s), ((21 + dx) * s, (-13 + dy) * s)], shade(c, .02), width=w_, shade_k=0, alpha=a)
    g.poly(m([(-12, 0), (-13, -27 - f), (11, 1)], [tam, td, tc]), shade(c, .26), width=w_, shade_k=.05)                # cánh gần
    if k < .9:
        g.poly(m([(-12, 0), (0, -9), (11, 1), (0, 12)], [tam, tam, tam, tam]), shade(c, .06), width=w_ * (1 - k), shade_k=.08)
    if k > .5:
        for a, b in ((ta, tc), (tb, td)):
            g.line([(a[0] * s, a[1] * s), (b[0] * s, b[1] * s)], 1.5, shade(c, .5), (k - .5) * 1.6)


@asset('HC-PRP-093', 'Dây một nghìn hạc giấy', era='WW2', basis='chùm senbazuru gấp giấy, xâu chỉ nhiều dây; nhóm phụ nữ Nhật gửi sang Oregon năm 1987', w=202, h=358)
def hac_giay(g, gia=True, day_=5, lac=1., mo=0., chi=None, day_so=11, c='#c2483a'):
    """Mặc định treo trên giá gỗ, gốc ở sàn giữa đế. gia=False: gốc ở móc treo, chùm buông xuống dưới. day_: số dây 1..5; day_so: số hạc mỗi dây (kết dần); chi='hac': một con hạc trong lòng bàn tay, mo: 0..1 tự mở ra thành tờ giấy phẳng."""
    if chi:
        with thang(g, 0):
            g.c.translate(4, -21 + 17 * ease(clamp(mo)))
            _hac(g, 1.35, c, mo)
        return
    if gia:
        go_ = '#8a6240'
        contact(g, 0, 0, 82, 7, .42)
        ob(g, L([(-78, -10), (78, -10), (72, 0), (-72, 0)]), [shade(go_, .14), shade(go_, -.3)], 2.6, kind='go', rot=90)
        ob(g, L([(-66, -20), (66, -20), (78, -10), (-78, -10)]), [shade(go_, .34), shade(go_, .08)], 2.6, kind='go', rot=90)
        ob(g, R(-78, -352, 13, 338, 2), [shade(go_, .16), shade(go_, -.24)], 2.6, kind='go', a=.4)
        ob(g, R(-88, -358, 112, 12, 3), [shade(go_, .26), shade(go_, -.16)], 2.6, kind='go', rot=90)
        ob(g, tube([(-70, -300), (-44, -348)], 8, 8), [shade(go_, .1), shade(go_, -.3)], 2.2)
        g.c.translate(12, -346)
    mau = ('#c2483a', '#dd7f3a', '#e6b84a', '#8aa65a', '#3f8a8a', '#46699c', '#7d5590', '#c2708a')
    net(g, [(0, 0), (4, 5), (0, 11), (-4, 6)], 3, '#8d8f94', 2)
    n, m = int(clamp(day_, 1, 5)), int(day_so)
    thu = sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2))
    for i in thu:                                                                  # dây ngoài trước, giữa sau
        u = i - (n - 1) / 2
        ph = u * .7
        goc = lac * 1.6 * math.sin(g.t * .8 + ph * .5)

        def P(t):
            return u * 33 * min(1, t * 3.4) + goc * t * 5 + 1.6 * lac * math.sin(g.t * 1.3 + ph + t * 4) * t, 12 + 290 * t
        cuoi = .09 + m * .082
        g.curve([P(cuoi * t / 8) for t in range(9)], 3, '#5b4a3c', .95)
        g.curve([P(cuoi * t / 8) for t in range(9)], 1.4, '#efe8d8', .95)
        x, y = P(cuoi)
        g.line([(x, y - 2), (x + goc * .3, y + 13)], 5, '#7d2b22')
        g.line([(x, y - 2), (x + goc * .3, y + 13)], 3, '#d8604a')
        for j in range(m):
            x, y = P(.09 + (j + .5 * (i % 2)) * .082)
            with g.at(x, y, rot=4 * math.sin(g.t * .9 + i + j) * lac + (i * 37 + j * 23) % 9 - 4):
                g.c.scale(-1 if u < 0 else 1, 1)
                _hac(g, .92, shade(mau[min(7, j * 8 // 11)], ((i * 5 + j * 3) % 5 - 2) * .06))


# ================================================================ Thượng Hải 1943–1945
def _dau_may(g, quay=0., vang=1.):
    """Đầu máy khâu đen kẻ chỉ vàng, gốc giữa đáy bệ, kim ở −x, bánh tay quay ở +x."""
    c = '#26262b'
    v = '#d8ab4a'
    ob(g, L([(-62, 0), (62, 0), (58, -9), (-58, -9)]), [shade(c, .22), shade(c, -.2)], 2.6)
    # trụ, tay ngang, đầu kim: một khối liền
    p = skia.Path()
    p.moveTo(24, -9)
    p.cubicTo(27, -22, 26, -34, 20, -42)
    p.cubicTo(12, -49, -8, -46, -26, -47)
    p.lineTo(-31, -27)
    p.lineTo(-47, -27)
    p.lineTo(-52, -62)
    p.cubicTo(-50, -73, -38, -75, -26, -72)
    p.cubicTo(-4, -67, 14, -74, 34, -76)
    p.cubicTo(52, -76, 57, -62, 55, -46)
    p.cubicTo(54, -32, 56, -20, 58, -9)
    p.close()
    ob(g, p, ['#55555e', c, '#121214'], 3, (0, -78), (0, -6))
    g.curve([(-46, -68), (-30, -70), (-4, -65), (18, -71), (36, -73), (48, -66)], 2.6, '#a9adb8', .75)
    if vang:                                                                       # chữ và hoa văn vàng: vạch và dây leo
        for a, b in ((-22, -15), (-12, -3), (0, 5), (8, 15)):
            g.line([(a, -58 - (a + 22) * .05), (b, -58 - (b + 22) * .05)], 5, v, .95 * vang)
        g.curve([(-40, -34), (-44, -46), (-41, -58), (-36, -64)], 2, v, .9 * vang)
        g.c.drawPath(O(41, -44, 7, 10), g.stroke_paint(v, 2, .95 * vang))
        g.ellipse(41, -44, 2.6, 4, v, outline=False, shade_k=0, alpha=vang)
        g.curve([(34, -20), (42, -26), (50, -20)], 2, v, .9 * vang)
        g.line([(-52, -4.6), (52, -4.6)], 1.8, v, .9 * vang)
    # trụ kim, chân vịt
    kim = 5 * math.sin(quay)
    g.line([(-39, -27), (-39, -13 + kim * .6)], 5.4, '#1d1d20')
    g.line([(-39, -27), (-39, -13 + kim * .6)], 3, '#cfd3d8')
    g.line([(-39, -14 + kim * .6), (-39, -5 + kim * .6)], 1.6, '#e8ebee')
    g.line([(-33, -27), (-33, -12)], 3, '#9a9ea6')
    g.line([(-40, -10), (-28, -10)], 4, '#cfd3d8')
    g.ellipse(-52, -50, 3.6, 5, '#b9bdc4', width=1.6)
    # ống chỉ và sợi
    g.line([(8, -72), (8, -96)], 2.4, '#8d9097')
    ob(g, L([(1, -74), (15, -74), (13, -92), (3, -92)]), ['#4f7fae', '#2f547c'], 2)
    ob(g, R(-1, -94, 18, 4, 1.5), ['#d9b98a', '#94683c'], 1.6)
    ob(g, R(-1, -76, 18, 4, 1.5), ['#d9b98a', '#94683c'], 1.6)
    g.curve([(3, -86), (-18, -80), (-44, -73), (-53, -50), (-42, -38), (-39, -22)], 1.4, '#cfe0f0', .9)
    # bánh tay quay
    ob(g, cut(O(64, -57, 10, 20), O(64, -57, 5, 12)), ['#d7dade', '#6d7077'], 2.4)
    for q in (0, math.pi / 2):
        a = quay + q
        g.line([(64 - 6 * math.cos(a), -57 - 13 * math.sin(a)), (64 + 6 * math.cos(a), -57 + 13 * math.sin(a))], 2.6, '#8a8d94')
    g.ellipse(64, -57, 3.4, 5, '#3a3a40', width=1.4)


@asset('HC-PRP-094', 'Máy khâu đạp chân đầu đen chữ vàng', era='WW2', basis='máy khâu đạp chân khung gang, mặt bàn gỗ, kiểu phổ biến 1900–1940 của thợ may tị nạn ở Hồng Khẩu 1943; nhãn hiệu là vạch', w=250, h=250)
def may_khau(g, dap=1., goc=None, vai_=True, dau=True, chi=None, phu_=False):
    """Gốc ở sàn giữa chân máy. dap: tốc độ đạp (0 đứng yên), goc: đặt góc quay bánh đà bằng tay (rad) thay cho chạy theo g.t; vai_: tấm vải xanh đang may; dau=False: bàn trống, máy đã bán; phu_: khăn phủ máy. chi='dau': chỉ đầu máy, gốc ở đáy bệ."""
    a = goc if goc is not None else g.t * 5.2 * dap
    if chi:
        contact(g, 0, 0, 68, 5, .44)
        _dau_may(g, 0, 1)
        return
    iron = '#3a3b41'
    contact(g, 0, 0, 104, 8, .40)
    H = 146.
    # bánh đà, dây đai
    wx, wy, wr = 52., -62., 41.
    if dau:
        for dx in (-1, 1):
            g.line([(wx + dx * wr * .84, wy - 8), (64 + dx * 8, -H - 20 - 57 + (4 if dx > 0 else 0))], 4, '#4a2f1f')
    ob(g, cut(O(wx, wy, wr, wr), O(wx, wy, wr - 8, wr - 8)), ['#6a6c74', '#2c2d32'], 2.6)
    for i in range(6):
        t = a * .42 + i * TAU / 6
        g.curve([(wx + 7 * math.cos(t), wy + 7 * math.sin(t)), (wx + 20 * math.cos(t + .24), wy + 20 * math.sin(t + .24)), (wx + (wr - 6) * math.cos(t), wy + (wr - 6) * math.sin(t))], 6.4, '#17171a')
        g.curve([(wx + 7 * math.cos(t), wy + 7 * math.sin(t)), (wx + 20 * math.cos(t + .24), wy + 20 * math.sin(t + .24)), (wx + (wr - 6) * math.cos(t), wy + (wr - 6) * math.sin(t))], 3.4, '#5a5c64')
    g.ellipse(wx, wy, 8, 8, '#5a5c64', width=2.4)
    # bàn đạp lưới và thanh truyền
    nh = 4.5 * math.sin(a * .42)
    crank = (wx + 13 * math.cos(a * .42), wy + 13 * math.sin(a * .42))
    rod(g, crank, (28, -22 + nh), 5, '#6a6c74')
    with g.at(-6, -20, rot=nh * 1.1):
        ob(g, L([(-46, 5), (42, 5), (36, -7), (-40, -7)]), [shade(iron, .34), shade(iron, -.1)], 2.6)
        for i in range(7):
            g.line([(-36 + i * 12, 3), (-32 + i * 11, -5)], 3, '#17171a')
    # hai chân gang uốn hoa
    for s in (-1, 1):
        x = s * 84
        for pts in ([(x, -H), (x - s * 4, -108), (x - s * 20, -74), (x - s * 4, -38), (x + s * 8, -8)], [(x - s * 34, -H), (x - s * 26, -108), (x - s * 12, -74), (x - s * 26, -38), (x - s * 40, -8)]):
            net(g, pts, 7.4, shade(iron, .1), 3)
        g.c.drawPath(O(x - s * 16, -106, 7, 12), g.stroke_paint('#17171a', 6.4))
        g.c.drawPath(O(x - s * 16, -106, 7, 12), g.stroke_paint(shade(iron, .2), 3.4))
        g.c.drawPath(O(x - s * 16, -40, 6, 10), g.stroke_paint('#17171a', 6.4))
        g.c.drawPath(O(x - s * 16, -40, 6, 10), g.stroke_paint(shade(iron, .2), 3.4))
        for xx in (x + s * 8, x - s * 40):
            ob(g, R(xx - 9, -9, 18, 9, 3), [shade(iron, .2), shade(iron, -.3)], 2.4)
    for y in (-126, -14):
        net(g, [(-88, y), (0, y + 1), (88, y)], 5.4, shade(iron, .1), 2.8)
    c = '#8f5f38'                                                                 # mặt bàn, ngăn kéo
    for s in (-1, 1):
        ob(g, R(s * 88 - 20, -H, 40, 25, 2), [shade(c, .08), shade(c, -.26)], 2.6, kind='go', rot=90)
        g.ellipse(s * 88, -H + 12, 3, 3, '#d8b566', width=1.4)
    ob(g, L([(-122, -H - 11), (122, -H - 11), (114, -H - 20), (-114, -H - 20)]), [shade(c, .36), shade(c, .12)], 2.6, kind='go', rot=90)
    ob(g, R(-122, -H - 11, 244, 12, 2), [shade(c, .16), shade(c, -.2)], 2.8, kind='go', rot=90)
    y = -H - 15
    if dau and not phu_:
        with g.at(0, y):
            _dau_may(g, a)
    if phu_ or not dau:
        if phu_:
            v = '#8a8474'
            ob(g, S([(-72, y + 4), (-62, y - 44), (-46, y - 78), (0, y - 90), (44, y - 82), (72, y - 50), (80, y + 4), (0, y + 9)]), [shade(v, .26), shade(v, -.28)], 2.8, kind='min', a=.4)
            for q in (-30, 6, 40):
                nep(g, [(q * .6, y - 84), (q, y - 40), (q * 1.2, y + 2)], 3, v)
        else:                                                                      # hốc máy trống
            ob(g, L([(-52, y + 2), (52, y + 2), (47, y - 3), (-47, y - 3)]), ['#1d1511', '#3a281b'], 2)
    if vai_ and dau and not phu_:
        v = '#4a739c'
        lx = 1.6 * math.sin(a * .5)
        p = S([(-34 + lx, y - 6), (-60, y - 9), (-102, y - 5), (-124, y + 6), (-130, y + 40), (-126, y + 76), (-104, y + 80), (-98, y + 40), (-94, y + 12), (-60, y + 2), (-34 + lx, y - 1)])
        ob(g, p, [shade(v, .3), shade(v, -.3)], 2.6, kind='min', a=.35)
        nep(g, [(-116, y + 10), (-118, y + 40), (-114, y + 72)], 2.6, v)
        dash(g, [(-40 + lx, y - 4.5), (-70, y - 6), (-100, y - 1)], 1.8, 5, 4, '#e8f0f8', .9)


@asset('HC-PRP-095', 'Tấm rèm xanh sáu độ dài khác nhau', era='WW2', basis='rèm vải bông nhuộm chàm ngăn đôi phòng gác ở lilong Hồng Khẩu, Thượng Hải 1943–1945; độ dài giảm dần là chi tiết phim', w=470, h=420)
def rem_xanh(g, do_dai=3, gio=.6, den=0., bong=None, keo=1., cot=True, ram=0.):
    """Thanh rèm cao 396, gốc ở sàn giữa. do_dai: 1 chấm đất, 2 mắt cá, 3 ngang gối, 4 ngang hông, 5 ngang ngực, 6 ngang mặt (số lẻ là đang ngắn đi); vạch phấn trên cột phải ghi sáu mép cũ. gio: mép lay; den: 0..1 đèn phía sau; bong: 'quat' người quạt, 'may' người ngồi may, 'me' người cúi, in lên rèm khi có đèn; keo: 1 kéo kín … 0 dồn về trái."""
    he = (2, 40, 92, 158, 226, 284)
    d = clamp(do_dai, 1, 6)
    i0 = int(min(4, d - 1))
    ho = lerp(he[i0], he[i0 + 1], ease(d - 1 - i0))
    y0, W = -396., 208.
    x1 = lerp(-W + 92, W, ease(clamp(keo)))
    c = '#3f6f9f'
    go_ = '#7d5a3c'
    if cot:
        for x in (-W - 14, W + 14):
            contact(g, x, 0, 24, 4, .38)
            ob(g, R(x - 8, y0 - 14, 16, -y0 + 14, 1), [shade(go_, .14), shade(go_, -.24)], 2.6, kind='go', a=.4)
            ob(g, R(x - 15, -10, 30, 10, 2), [shade(go_, .2), shade(go_, -.3)], 2.4)
        for i, h in enumerate(he):                                                 # vạch phấn mỗi tháng một mép
            on = abs(d - 1 - i) < .5
            y = -max(h, 13)
            g.line([(W + 6, y), (W + (30 if on else 22), y)], 5 if on else 3.6, '#f6f2e4', .98 if on else .75)
    rod(g, (-W - 20, y0), (W + 20, y0), 8, '#b99a5e')
    n = 15
    top, bot = [], []
    dh = -y0 - ho
    for i in range(n * 2 + 1):
        u = i / (n * 2)
        x = lerp(-W, x1, u)
        z = 1 if i % 2 else -1
        top.append((x, y0 + 13 + (2 if z > 0 else 0)))
        sw = gio * (4 + 5 * min(1, dh / 200)) * math.sin(g.t * 1.4 - u * 7) * (dh / 396) ** .5
        nhun = 5 * z * (1 if ho > 6 else .4)
        bot.append((lerp(-W, x1, u) + sw + 3 * math.sin(i * 1.7), -ho + nhun + 2 * math.sin(i * 2.3)))
    p = skia.Path()
    p.moveTo(*top[0])
    for q in top[1:]:
        p.lineTo(*q)
    p.lineTo(*bot[-1])
    for i in range(len(bot) - 1, 0, -1):
        a, b = bot[i], bot[i - 1]
        p.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    p.lineTo(*bot[0])
    p.close()
    if ho < 8:
        contact(g, (x1 - W) / 2, 0, (x1 + W) / 2, 6, .4)
    cc = mix(c, '#8fb4cf', .55 * den)
    fill(g, p, [shade(cc, .10), cc, shade(cc, -.16)], (0, y0), (0, -ho))
    with g.clip(p):
        tex(g, p, 'min', .7, .4, 'Overlay')
        if den:
            keep, g.tint = g.tint, None
            g.glow(40, -210, 250, '#ffd98a', .55 * den, mode='SrcOver')
            g.tint = keep
        if den and bong:                                                           # bóng rối: khối tối mềm
            k, a = '#16263a', .78 * clamp(den)
            m = math.sin(g.t * 2.4)

            def bv(pts, w):
                g.line(pts, w, k, a, 1.6)
            g.c.saveLayer(None, None)
            a = 1.
            if bong == 'may':
                g.ellipse(-34, -236, 27, 29, k, outline=False, shade_k=0)
                bv([(-34, -206), (-50, -150), (-54, -112)], 40)
                bv([(-40, -186), (-6, -160 + 3 * m), (30, -158 + 2 * m)], 13)
                bv([(-52, -112), (0, -106), (6, -8)], 20)
                g.poly([(-84, -98), (-24, -98), (-24, -88), (-84, -88)], k, outline=False, shade_k=0)
                bv([(-76, -90), (-80, 0)], 6)
                bv([(-32, -90), (-28, 0)], 6)
                g.poly([(20, -148), (120, -148), (120, -136), (20, -136)], k, outline=False, shade_k=0)
                g.poly([(36, -148), (40, -196), (104, -198), (106, -148), (88, -148), (84, -178), (58, -176), (52, -148)], k, outline=False, smooth=False, shade_k=0)
                bv([(44, -136), (38, 0)], 6)
                bv([(100, -136), (108, 0)], 6)
            elif bong == 'me':
                g.ellipse(-28, -196, 26, 28, k, outline=False, shade_k=0)
                bv([(-46, -178), (-84, -142), (-94, -90)], 38)
                bv([(-60, -160), (-22, -122), (18, -112)], 13)
                g.poly([(-40, -86), (150, -86), (150, -70), (-40, -70)], k, outline=False, shade_k=0)
                g.ellipse(96, -104, 21, 19, k, outline=False, shade_k=0)
                g.poly([(-30, -86), (-10, -106), (50, -110), (82, -92), (82, -84)], k, outline=False, smooth=True, shade_k=0)
            else:
                g.ellipse(10, -262, 27, 29, k, outline=False, shade_k=0)
                g.ellipse(32, -284, 12, 11, k, outline=False, shade_k=0)
                bv([(10, -232), (4, -176), (6, -120)], 42)
                bv([(6, -212), (-32, -186), (-54 + 8 * m, -218)], 13)
                with g.at(-60 + 9 * m, -246, rot=-16 + 14 * m):
                    g.ellipse(0, 0, 27, 32, k, outline=False, shade_k=0)
                    bv([(0, 26), (8, 46)], 6)
                g.poly([(-40, -126), (52, -126), (64, 0), (-52, 0)], k, outline=False, shade_k=0)
            g.c.drawColor(skia.ColorSetARGB(int(255 * (.70 * clamp(den))), 0, 0, 0), skia.BlendMode.kDstIn)
            g.c.restore()
        for i in range(n * 2):                                                     # nếp đứng: mặt sáng, khe tối
            a0, a1, b0, b1 = top[i], top[i + 1], bot[i], bot[i + 1]
            g.poly([a0, a1, (b1[0], b1[1] + 9), (b0[0], b0[1] + 9)], '#0d1f33' if i % 2 else '#dcebf7', outline=False, shade_k=0, alpha=.20 if i % 2 else .14)
        for i in range(1, n):
            a, b = top[i * 2], bot[i * 2]
            g.curve([a, ((a[0] + b[0]) / 2 + 3 * math.sin(i), (a[1] + b[1]) / 2), (b[0], b[1] + 4)], 2, shade(c, -.55), .5)
        if d > 1.02:                                                               # đường lên gấu lại bằng chỉ trắng
            for i in range(n * 2):
                a, b = bot[i], bot[i + 1]
                g.line([(lerp(a[0], b[0], .15), -ho - 15), (lerp(a[0], b[0], .7), -ho - 15)], 2.4, '#e6eef5', .85)
        if ram or d > 3:
            x = lerp(-W, x1, .30)
            va(g, [(x - 18, y0 + 46), (x + 17, y0 + 48), (x + 19, y0 + 80), (x - 16, y0 + 78)], '#6a8fae')
    g.c.drawPath(p, g.stroke_paint(shade(c, -.68), 3))
    for i in range(n + 1):
        x = lerp(-W, x1, i / n)
        g.c.drawPath(O(x, y0 + 5, 4, 9), g.stroke_paint('#2c2520', 4.4))
        g.c.drawPath(O(x, y0 + 5, 4, 9), g.stroke_paint('#d8ab4a', 2.2))


@asset('HC-PRP-096', 'Xe kéo tay và tờ giấy cầm đồ', era='WW2', basis='xe kéo (hoàng bao xa) Thượng Hải thập niên 1940, bánh nan thép, mui bạt gập; tờ cầm đồ kẹp ở càng, chữ là vạch', w=370, h=306)
def xe_keo(g, lan=0., nang=0., mui=1., to=True, chi=None, den_=False):
    """Người kéo ở +x, gốc ở đất dưới trục bánh. nang: 0 càng gác đất … 1 càng ngang hông người kéo; lan: quãng lăn (px); mui: 1 dựng … 0 gập ra sau; to: tờ cầm đồ kẹp trên càng. chi='to': riêng tờ giấy, gốc giữa mép dưới để cầm."""
    def to_giay(w, h):
        q = quad((-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0))
        ob(g, L([q(0, 0), q(1, .01), q(.99, 1), q(.5, .985), q(.01, 1)]), ['#f3e2b8', '#d9bf86'], 2.4, kind='dat', a=.2)
        g.c.drawPath(L([q(.08, .06), q(.92, .06), q(.92, .94), q(.08, .94)]), g.stroke_paint('#a8322a', max(1.6, w * .028)))
        cot_chu(g, q, 4, 'cầm đồ', max(2., w * .038), MUC, .9, .9, 7, .16, .72, .13, .88)
        dau_son(g, q, .60, .58, .88, .84, '#b8281e', .9)
    if chi:
        to_giay(66, 92)
        return
    r = 80.
    c = '#5b2f26'
    th = lerp(16.6, -4.5, ease(clamp(nang)))
    rot = lan / r
    contact(g, 0, 0, 88, 8, .40)
    if nang < .2:
        contact(g, 256, 0, 24, 4, .36)

    def banh(cx, cy, k):
        g.c.drawPath(O(cx, cy, r - 4, r - 4), g.stroke_paint('#1a1a1c', 9))
        g.c.drawPath(O(cx, cy, r - 10, r - 10), g.stroke_paint(shade('#b9bdc4', k), 3.4))
        for i in range(20):
            t = rot + i * TAU / 20
            w = .34 if i % 2 else -.34
            g.line([(cx + 8 * math.cos(t + w * 2), cy + 8 * math.sin(t + w * 2)), (cx + (r - 11) * math.cos(t), cy + (r - 11) * math.sin(t))], 1.8, shade('#c9ccd2', k))
        ob(g, O(cx, cy, 10, 10), [shade('#d0d3d8', k), shade('#6d7077', k)], 2.4)
    banh(14, -r - 5, -.45)
    with g.at(0, -r, rot=th):
        ob(g, tube([(20, 2), (120, -8), (226, -10), (288, -22)], 9, 7), [shade(c, -.3), shade(c, -.5)], 2.4)          # càng xa
        # thùng xe: sàn để chân, lưng tựa cong
        than = S([(-66, -8), (-78, -54), (-80, -104), (-66, -112), (-56, -76), (-40, -52), (26, -50), (40, -44), (48, -16), (92, -2), (98, 8), (60, 12), (-40, 10)])
        ob(g, than, [shade(c, .26), c, shade(c, -.4)], 3, (0, -110), (0, 10))
        g.curve([(-62, -4), (-70, -54), (-70, -96)], 2.4, '#d8ab4a', .9)
        g.curve([(-58, 2), (0, 2), (44, -2), (84, 4)], 2.4, '#d8ab4a', .9)
        dem = '#cfc4ae'                                                            # nệm phủ vải trắng
        ob(g, S([(-60, -104), (-50, -112), (-34, -72), (-20, -58), (28, -60), (36, -50), (26, -44), (-28, -44), (-48, -62)]), [shade(dem, .34), shade(dem, -.22)], 2.6, kind='min', a=.3)
        for q in ((-47, -92), (-38, -72), (-10, -52), (14, -52)):
            g.ellipse(*q, 2.4, 2.4, shade(dem, -.45), outline=False, shade_k=0)
        # mui bạt trên khung gọng
        m = ease(clamp(mui))
        v = '#33363c'
        goc = lerp(-96, 0, m)
        with g.at(-66, -98, rot=goc):
            if m > .5:
                p = S([(-8, 12), (-20, -40), (-14, -92), (18, -122), (62, -124), (92, -108), (98, -92), (74, -94), (44, -82), (16, -44), (4, 8)])
                ob(g, p, [shade(v, .30), v, shade(v, -.4)], 3, (0, -124), (0, 10), kind='min', a=.35)
                for pts in ([(-2, 8), (-2, -50), (22, -106), (30, -122)], [(2, 6), (16, -46), (54, -92), (66, -122)]):
                    g.curve(pts, 3.4, shade(v, -.6), .9)
                    g.curve([(x - 2, y - 1) for x, y in pts], 1.6, shade(v, .5), .6)
                g.curve([(98, -92), (74, -94), (44, -82)], 4, '#d8ab4a', .8)
                net(g, [(0, 6), (50, -30), (92, -98)], 3, '#8d9097', 2)
            else:                                                                  # mui gập xếp nếp sau lưng
                for i in range(4):
                    ob(g, S([(-6, 6 - i * 9), (30, -4 - i * 10), (76, 2 - i * 11), (74, -8 - i * 11), (28, -16 - i * 10), (-8, -4 - i * 9)]), [shade(v, .26 - i * .05), shade(v, -.3)], 2.4, kind='min')
        # chắn bùn, càng gần cong lên đầu
        q = skia.Path()
        q.addArc(skia.Rect.MakeLTRB(-r - 8, -r - 8, r + 8, r + 8), 206, 118)
        g.c.save()
        g.c.rotate(-th)
        g.c.drawPath(q, g.stroke_paint('#17171a', 10))
        g.c.drawPath(q, g.stroke_paint(shade(c, .16), 6))
        g.c.restore()
        g.c.save()
        g.c.rotate(-th)
        g.c.translate(0, r)
        banh(0, -r, 0)
        g.c.restore()
        ob(g, tube([(-52, 12), (40, 10), (130, -2), (226, -2), (290, -14)], 11, 9), [shade(c, .34), shade(c, -.2)], 2.8)
        ob(g, tube([(284, -26), (292, -8)], 9, 9), [shade(c, .3), shade(c, -.3)], 2.4)       # tay ngang
        g.line([(246, -5), (282, -12)], 14, '#241a14')
        g.line([(246, -5), (282, -12)], 10, '#d6cdb8')
        ob(g, R(66, -28, 17, 25, 3), ['#e8c676', '#8f6a2c'], 2.2)                       # đèn dầu bên càng
        g.ellipse(74.5, -16, 5, 7, '#fff0bf' if den_ else '#cfd6d8', width=1.6)
        g.line([(74.5, -28), (74.5, -34)], 4, '#6a4c1e')
        if den_:
            g.glow(74, -16, 60, '#ffc56e', .6)
        if to:                                                                     # tờ cầm đồ kẹp trên càng, bay nhẹ
            with g.at(158, -8, rot=-th + 4 + 2.6 * math.sin(g.t * 2.2)):
                to_giay(48, 64)
                ob(g, R(-5, -9, 10, 18, 1.5), ['#d9b98a', '#94683c'], 1.8)


# ================================================================ Na Uy 1942
@asset('HC-PRP-097', 'Khúc củi bạch dương có nút gỗ giấu', era='WW2', basis='củi bạch dương học trò Na Uy vác tới trường mùa đông 1942; hốc và nút gỗ là chi tiết phim', w=212, h=70, held=True)
def khuc_cui(g, held=True, mo=.55, bun=1., tuyet=0., giay=True, roi=0.):
    """Khúc củi dài 86 cm, ôm ngang trước ngực: gốc ở lòng bàn tay đỡ dưới bụng củi. held=False: nằm trên đất, gốc ở sàn giữa khúc. mo: 0 nút đóng khít (cảnh giấu) … 1 nút rút hẳn, cuộn giấy lộ ra; bun: 0..1 bùn bôi quanh nút khi đóng; tuyet: 0..1 tuyết đọng, vùi một phần."""
    r = 24.
    with thang(g, -7 if held else 0, held):
        if held:
            g.c.translate(6, -r + 7)
        else:
            contact(g, 0, 0, 92, 7, .44)
            g.c.translate(0, -r - 1)
        x0, x1, e = -92., 74., 10.
        c = '#e9e4d6'
        p = skia.Path()
        p.moveTo(x0, -r)
        p.lineTo(x1, -r)
        p.arcTo(skia.Rect.MakeLTRB(x1 - e, -r, x1 + e, r), -90, 180, False)
        p.lineTo(x0, r)
        p.arcTo(skia.Rect.MakeLTRB(x0 - e, -r, x0 + e, r), 90, 180, False)
        p.close()
        ob(g, p, ['#fbf8ee', c, '#8f8878'], 3, (0, -r), (0, r))
        with g.clip(p):                                                            # vỏ bạch dương: vạch ngang đen, vỏ bong
            z = rnd('bạch dương')
            for i in range(26):
                x, y = z.uniform(x0, x1 - 8), z.uniform(-r, r)
                ln = z.uniform(3, 11) * (1 - .5 * abs(y) / r)
                g.poly([(x, y - ln), (x + z.uniform(2, 5), y), (x, y + ln), (x - z.uniform(1, 3), y)], '#2b2723', outline=False, smooth=True, shade_k=0, alpha=.86)
            g.ellipse(-58, 2, 8, 6, '#2b2723', outline=False, shade_k=0)             # một mắt cành, viền vỏ nứt
            g.curve([(-78, 10), (-58, -10), (-40, 9)], 2.6, '#2b2723', .7)
            for x in (6, 34, 40):
                g.line([(x, -r), (x + 2, r)], 1.4, '#a79f8c', .8)
            g.poly([(-30, -r), (-12, -r), (-8, -8), (-20, 2), (-27, -8)], '#c99a6a', smooth=True, width=1.8, shade_k=.1)
        g.poly([(-27, -10), (-16, 3), (-2, 6), (-6, -4), (-14, -10)], '#fbf6e8', smooth=True, width=1.8, shade_k=.1)
        dau = O(x1, 0, e, r)                                                       # mặt cưa quay về phía trước
        ob(g, dau, ['#f0d3a0', '#c1905a'], 3)
        for q in (.78, .6):
            g.c.drawPath(O(x1, 0, e * q, r * q), g.stroke_paint('#94683c', 1.5, .8))
        k = ease(clamp(mo))
        rr = r * .52
        if k > .03:
            g.c.drawPath(O(x1, 0, e * .54, rr), g.paint('#24170f'))
            g.c.drawPath(O(x1, 0, e * .54, rr), g.stroke_paint('#5b3a22', 1.8))
            if giay:                                                               # cuộn giấy thò ra khỏi hốc
                d = 24 * k
                q = skia.Path()
                q.moveTo(x1, -rr * .62)
                q.lineTo(x1 + d, -rr * .62)
                q.arcTo(skia.Rect.MakeLTRB(x1 + d - 3.4, -rr * .62, x1 + d + 3.4, rr * .62), -90, 180, False)
                q.lineTo(x1, rr * .62)
                q.close()
                ob(g, q, ['#fffaf0', '#c9bb98'], 2)
                ob(g, O(x1 + d, 0, 3.4, rr * .62), ['#efe4c8', '#b9a67c'], 1.6)
                g.c.drawPath(O(x1 + d, 0, 1.6, rr * .3), g.stroke_paint('#5b4a34', 1.3))
                g.line([(x1 + d * .45, -rr * .62), (x1 + d * .5, rr * .62)], 3, '#a8322a')
            px, py, ro = lerp(x1, x1 + 52, k), 30 * k * k * (0 if not held else .5) + 6 * k, 34 * k
        else:
            px, py, ro = x1, 0, 0
        with g.at(px, py, rot=ro):                                                   # nút gỗ vát
            if k > .03:
                cyl_ = L([(-13, -rr * .8), (0, -rr), (0, rr), (-13, rr * .8)])
                ob(g, cyl_, ['#e2bd86', '#94683c'], 2.2, (0, -rr), (0, rr))
            ob(g, O(0, 0, e * .54, rr), ['#f3d9a8', '#cfa066'], 2.2 if k > .03 else 1.6)
            g.c.drawPath(O(0, 0, e * .28, rr * .5), g.stroke_paint('#94683c', 1.3, .8))
        if bun and k < .3:
            z = rnd('bùn')
            for i in range(int(13 * bun)):
                t = z.uniform(0, TAU)
                g.ellipse(x1 + e * .6 * math.cos(t), rr * 1.05 * math.sin(t), z.uniform(1.6, 3), z.uniform(3, 6), '#5b4632', outline=False, shade_k=0, alpha=.9)
        if tuyet:
            ob(g, S([(x0 + 2, -r + 3), (-60, -r - 9 * tuyet), (-10, -r - 5 * tuyet), (36, -r - 10 * tuyet), (x1 + 2, -r + 2), (30, -r + 7), (-40, -r + 8)]), ['#ffffff', '#d5dde4'], 2)
            if not held:
                ob(g, S([(-126, r + 4), (-96, r - 14 * tuyet), (-50, r - 6), (0, r - 16 * tuyet), (46, r - 7), (86, r - 15 * tuyet), (118, r + 4), (0, r + 10)]), ['#ffffff', '#cfd9e2'], 2)


def _kep(g, s=1., c='#cfd4da', w=3.2, xuyen=None):
    """Kẹp giấy dây thép uốn ba vòng, gốc ở giữa, đứng dọc; cao khoảng 40·s."""
    with g.at(0, 0, scale=s):
        p = skia.Path()
        p.moveTo(6.4, -8)
        p.lineTo(6.4, 11)
        p.arcTo(skia.Rect.MakeLTRB(-6.4, 4.6, 6.4, 17.4), 0, 180, False)
        p.lineTo(-6.4, -11)
        p.arcTo(skia.Rect.MakeLTRB(-6.4, -19.4, 10, -3), 180, 180, False)
        p.lineTo(10, 13)
        p.arcTo(skia.Rect.MakeLTRB(-10, 3, 10, 23), 0, 180, False)
        p.lineTo(-10, -6)
        g.c.drawPath(p, g.stroke_paint('#26282d', w + 2.6))
        g.c.drawPath(p, g.stroke_paint(c, w))
        g.c.save()
        g.c.translate(-.6, -.6)
        g.c.drawPath(p, g.stroke_paint('#ffffff', w * .3, .85))
        g.c.restore()


@asset('HC-PRP-098', 'Kẹp giấy cài ve áo', era='WW2', basis='kẹp giấy cài ve áo của học sinh, giáo viên Na Uy 1940–1942; áo len dạ gấp vuông; áo phóng 2 lần, kẹp phóng 9 lần để thấy ở cỡ điện thoại', w=214, h=196)
def kep_giay(g, chi=None, cai=1., s=1., sang=.6, day_=0):
    """Mặc định: áo khoác gấp vuông dựng tựa, ve áo cài kẹp, gốc ở sàn giữa. cai: 0 kẹp còn ở ngoài … 1 đã cài; day_: 0..4 kẹp nối thành dây; sang: 0..1 ánh lấp lánh. chi='kep': riêng cái kẹp, gốc ở giữa, cỡ nhân với s, để gắn lên ve áo nhân vật hoặc cầm."""
    if chi:
        _kep(g, .62 * s)
        return
    c = '#4d5a68'
    contact(g, 0, 0, 104, 8, .42)
    than = S([(-94, -2), (-100, -40), (-98, -120), (-92, -158), (-60, -172), (-30, -178), (30, -178), (60, -172), (92, -158), (98, -120), (100, -40), (94, -2), (0, 3)])
    ob(g, than, [shade(c, .22), shade(c, -.30)], 3, kind='min', a=.55)
    with g.clip(than):
        for x, s_ in ((-82, 1), (82, -1)):                                         # tay áo gấp ra sau
            g.curve([(x, -168), (x - s_ * 4, -90), (x + s_ * 2, 0)], 3, shade(c, -.55), .7)
        soft(g, S([(-60, -10), (60, -10), (70, 6), (-70, 6)]), '#10151b', .4, 8)
    # áo len trong và cổ sơ mi
    len_ = '#a8433a'
    coV = L([(-30, -176), (30, -176), (4, -78), (-4, -78)])
    ob(g, coV, [shade(len_, .1), shade(len_, -.3)], 2.4, kind='min')
    with g.clip(coV):
        for i in range(12):
            y = -174 + i * 9
            for j in range(-4, 5):
                g.poly([(j * 9 - 4, y), (j * 9, y + 5), (j * 9 + 4, y)], '#f0e6d2' if (i // 2 + j) % 3 == 0 else shade(len_, .22), outline=False, shade_k=0, alpha=.7)
    for k in (-1, 1):
        ob(g, L([(0, -160), (k * 20, -186), (k * 36, -170), (k * 17, -140)]), ['#ffffff', '#cfd2cf'], 2.4)
    # vạt và ve áo
    g.line([(0, -78), (0, 0)], 3.4, shade(c, -.62))
    for k in (-1, 1):
        ve = L([(k * 2, -72), (k * 26, -178), (k * 48, -160), (k * 40, -146), (k * 66, -138), (k * 44, -104)])
        ob(g, ve, [shade(c, .34), shade(c, -.06)], 3, kind='min', a=.5)
        dash(g, [(k * 8, -76), (k * 43, -107), (k * 61, -136)], 1.5, 4, 3, shade(c, .55), .7)
        co = L([(k * 14, -190), (k * 34, -186), (k * 56, -164), (k * 48, -158), (k * 26, -176)])
        ob(g, co, [shade(c, .16), shade(c, -.2)], 2.8, kind='min')
    for y in (-52, -18):
        ob(g, O(13, y, 7.4, 7.4), ['#6a4a34', '#38261a'], 2.2)
        for q in (-2, 2):
            g.ellipse(13 + q, y, 1.2, 1.2, '#e6d5b8', outline=False, shade_k=0)
    ob(g, R(-76, -62, 44, 9, 2), [shade(c, .2), shade(c, -.2)], 2.2)                   # miệng túi
    g.line([(50, -122), (57, -128)], 3, shade(c, -.7))
    k = ease(clamp(cai))
    with g.at(-45 - 46 * (1 - k), -127 - 34 * (1 - k), rot=lerp(-60, -16, k)):          # kẹp gài qua mép ve trái
        for i in range(int(day_), 0, -1):
            with g.at(-3 * i, 36 * i, rot=8 * i):
                _kep(g, 1.2, '#c3c8cf')
        soft(g, O(4, 5, 15, 31), '#0c1014', .45, 5)
        _kep(g, 1.5, '#dde1e6', 3)
        if k > .6:                                                                 # mép ve đè lên nửa vòng trong
            g.c.save()
            g.c.clipPath(R(-7.2, -13, 14.6, 27, 1), skia.ClipOp.kIntersect, True)
            g.c.drawPath(R(-7.2, -13, 14.6, 27, 1), g.paint(shade(c, .2)))
            tex(g, R(-7.2, -13, 14.6, 27, 1), 'min', .6, .4, 'Overlay')
            g.c.restore()
        if sang:
            u = (g.t * .45) % 1
            a = sang * max(0., math.sin(math.pi * min(1, u * 2.6)))
            g.glow(-2, -25, 24, '#ffffff', .8 * a)
            for q in range(4):
                t = q * TAU / 4 + .3
                g.line([(-2, -25), (-2 + 18 * a * math.cos(t), -25 + 18 * a * math.sin(t))], 1.8, '#ffffff', .9 * a)


# ================================================================ Ayvalık và Piraeus 1941–1942
def _hoa_van(g, r, c, w=2.4):
    """Hoa văn chung của chìa và ổ khóa: quả lựu tròn, miện ba cánh, hai dây xoắn. Gốc giữa quả."""
    g.c.drawPath(O(0, 0, r * .52, r * .52), g.stroke_paint(c, w))
    for x, y in ((0, -.2), (-.2, .1), (.2, .1)):
        g.ellipse(x * r, y * r, r * .10, r * .10, c, outline=False, shade_k=0)
    for a in (-.4, 0, .4):
        g.line([(r * .5 * math.sin(a), -r * .5 * math.cos(a)), (r * .92 * math.sin(a * 1.2), -r * .92 * math.cos(a * 1.2))], w, c)
    for k in (-1, 1):
        g.curve([(k * r * .1, r * .56), (k * r * .5, r * .84), (k * r * .92, r * .5), (k * r * .84, r * .1), (k * r * .66, r * .24)], w, c)


def _chia(g, s=1., c='#6d6a66', gi=.5):
    """Chìa sắt cũ, gốc ở lỗ xỏ dây trên cán, thân buông xuống, răng quay về +x; dài khoảng 104·s."""
    with g.at(0, 0, scale=s):
        g.c.drawPath(O(0, 0, 6, 7), g.stroke_paint(shade(c, -.72), 7))
        g.c.drawPath(O(0, 0, 6, 7), g.stroke_paint(shade(c, .16), 3.6))
        ob(g, cut(O(0, 27, 22, 21), O(0, 27, 15.5, 14.5)), [shade(c, .36), shade(c, -.3)], 2.6, kind='min', a=.4)
        with g.at(0, 27):
            _hoa_van(g, 15.4, shade(c, -.72), 5)
            _hoa_van(g, 15.4, shade(c, .22), 2.6)
        for y, w_ in ((50, 20), (57, 14)):
            ob(g, R(-w_ / 2, y - 3, w_, 6.4, 2.4), [shade(c, .3), shade(c, -.3)], 2.2)
        cyl(g, R(-4.6, 59, 9.2, 46, 3), c, 2.6, hi=.4)
        ob(g, L([(3, 78), (24, 78), (24, 85), (18, 85), (18, 89), (25, 89), (25, 101), (12, 101), (12, 95), (3, 95)]), [shade(c, .22), shade(c, -.3)], 2.6)
        if gi:
            r = rnd('gỉ chìa')
            for i in range(int(16 * gi)):
                g.ellipse(r.uniform(-4, 20), r.uniform(60, 100), r.uniform(1, 2.6), r.uniform(1, 2), '#9a5630', outline=False, shade_k=0, alpha=.6) if i % 2 else g.ellipse(r.choice((-19, 19)) + r.uniform(-2, 2), 27 + r.uniform(-9, 9), 1.8, 1.8, '#9a5630', outline=False, shade_k=0, alpha=.7)


@asset('HC-PRP-099', 'Chìa khóa sắt cũ và ổ khóa cùng hoa văn', era='WW2', basis='chìa rèn và ổ khóa hộp cửa gỗ vùng Aegea (Ayvalık) thế kỷ 19, còn giữ sau trao đổi dân cư 1923; hoa văn quả lựu dựng riêng; phóng 2 lần', w=196, h=258)
def chia_khoa(g, cam=0., xoay=0., chi=None, lac=1., hat=0., gi=.5):
    """Mặc định: ổ khóa trên mảnh cánh cửa xanh, chìa treo dây ở đinh bên cạnh; gốc ở sàn giữa. cam: 0 chìa treo … 1 cắm vào ổ; xoay: 0..1 vặn. chi='chia': chìa đeo dây, gốc ở lòng bàn tay nắm dây (hoặc điểm treo ở cổ), lắc theo lac; chi='o': riêng ổ khóa tháo rời đặt trên lòng bàn tay, hat: 0..1 hạt lựu trong lỗ khóa."""
    def o_khoa(s=1.):
        c = '#5b5a5c'
        with g.at(0, 0, scale=s):
            than = S([(-36, -44), (-14, -50), (0, -58), (14, -50), (36, -44), (40, -10), (36, 36), (14, 44), (0, 52), (-14, 44), (-36, 36), (-40, -10)])
            soft(g, than, '#0d0c0d', .4, 5)
            ob(g, than, [shade(c, .34), shade(c, -.34)], 3, kind='min', a=.4)
            g.c.save()
            g.c.scale(.86, .88)
            g.c.drawPath(than, g.stroke_paint(shade(c, .3), 2, .8))
            g.c.restore()
            with g.at(0, -20):
                _hoa_van(g, 23, shade(c, -.75), 6)
                _hoa_van(g, 23, shade(c, .38), 3)
            for x, y in ((-29, -36), (29, -36), (-29, 29), (29, 29)):
                g.ellipse(x, y, 4.2, 4.2, shade(c, .24), outline=shade(c, -.7), width=1.8)
            g.ellipse(0, 19, 7, 7, '#141214', outline=shade(c, .4), width=2)
            g.poly([(-3.6, 20), (3.6, 20), (6, 38), (-6, 38)], '#141214', outline=False, shade_k=0)
            r = rnd('gỉ ổ')
            for i in range(int(18 * gi)):
                g.ellipse(r.uniform(-34, 34), r.uniform(-40, 40), r.uniform(1, 3), r.uniform(1, 2.4), '#9a5630', outline=False, shade_k=0, alpha=.55)
            if hat:
                a = clamp(hat)
                ob(g, S([(-4.6, 24), (0, 14), (4.6, 24), (2.6, 30), (-2.6, 30)]), ['#f0655a', '#9c1f28'], 1.8 * a + .1)
                g.ellipse(-1.4, 21, 1.3, 2.2, '#ffe2dc', outline=False, shade_k=0, alpha=a)
    if chi == 'chia':
        with thang(g, 0):
            sw = 8 * lac * math.sin(g.t * 1.9)
            with g.at(0, 0, rot=sw):
                for k in (-1, 1):
                    g.curve([(0, 0), (k * 5, 16), (k * 2, 40)], 4.6, '#2a1c14')
                    g.curve([(0, 0), (k * 5, 16), (k * 2, 40)], 2.6, '#94683c')
                with g.at(0, 45, rot=sw * .5):
                    _chia(g, .92, gi=gi)
        return
    if chi == 'o':
        with thang(g, 0):
            g.c.translate(2, -44)
            o_khoa(.78)
        return
    c = '#3f78a0'
    contact(g, 6, 0, 98, 7, .42)
    ob(g, L([(88, -4), (102, -14), (102, -256), (88, -248)]), [shade(c, -.26), shade(c, -.48)], 2.6)
    ob(g, L([(-92, -248), (88, -248), (102, -256), (-78, -256)]), [shade(c, .3), shade(c, .1)], 2.4)
    p = R(-92, -248, 180, 248, 2)
    ob(g, p, [shade(c, .16), shade(c, -.2)], 3, kind='go', a=.55)
    with g.clip(p):
        for x in (-32, 28):
            g.line([(x, -248), (x, 0)], 3, shade(c, -.55), .85)
            g.line([(x + 3, -248), (x + 3, 0)], 1.6, shade(c, .4), .5)
        z = rnd('sơn tróc')
        for i in range(11):
            x, y = z.uniform(-88, 84), z.choice((z.uniform(-30, -2), z.uniform(-246, -222), z.uniform(-200, -40)))
            w_ = z.uniform(4, 13)
            g.poly([(x - w_, y), (x - w_ * .3, y - w_ * .7), (x + w_, y - w_ * .3), (x + w_ * .6, y + w_ * .6), (x - w_ * .4, y + w_ * .5)], '#a88a62', outline=shade(c, -.4), width=1.4, smooth=True, shade_k=0)
    for y in (-222, -26):                                                          # đố ngang bắt đinh
        ob(g, R(-92, y - 10, 180, 20, 1), [shade(c, .24), shade(c, -.12)], 2.6, kind='go', rot=90, a=.4)
        dots(g, [(-80, y), (78, y)], 6.4, 31, '#2c2a2c')
    with g.at(-36, -118):
        o_khoa(1.)
    k = ease(clamp(cam))
    if k < .98:
        sw = 5 * lac * math.sin(g.t * 1.6) * (1 - k)
        x, y = lerp(48, -36, k), lerp(-196, -100, k)
        g.ellipse(48, -212, 5, 5, '#3a3a3e', width=2)
        with g.at(48, -212, rot=sw):
            if k < .05:
                for q in (-1, 1):
                    g.curve([(0, 0), (q * 6, 12), (q * 2, 30)], 4.8, '#2a1c14')
                    g.curve([(0, 0), (q * 6, 12), (q * 2, 30)], 2.8, '#94683c')
                soft(g, R(-12, 40, 40, 100, 9), '#0d0c0d', .34, 6)
                with g.at(0, 34):
                    _chia(g, 1.1, gi=gi)
        if k >= .05:
            with g.at(lerp(48, -36, k), lerp(-178, -98, k), scale=lerp(1.1, .9, k)):
                _chia(g, 1., gi=gi)
    else:                                                                          # chìa cắm thẳng: chỉ thấy cán chĩa ra
        c2 = '#6d6a66'
        with g.at(-36, -96, rot=90 * ease(clamp(xoay))):
            soft(g, O(5, 6, 24, 24), '#0d0c0d', .5, 6)
            ob(g, R(-5.4, -12, 10.8, 22, 4), [shade(c2, .3), shade(c2, -.3)], 2.4)
            ob(g, cut(O(0, -27, 21, 20), O(0, -27, 14.6, 13.8)), [shade(c2, .36), shade(c2, -.3)], 2.6, kind='min', a=.4)
            with g.at(0, -27):
                _hoa_van(g, 14.6, shade(c2, -.72), 5)
                _hoa_van(g, 14.6, shade(c2, .22), 2.6)


@asset('HC-PRP-100', 'Sổ cái có cột "Hụt"', era='WW2', basis='sổ cái kiểm hàng của cảng Piraeus 1941–1942, bìa vải gáy da, trên bục viết dốc; số là chữ số, dòng tên hàng là vạch', w=310, h=184)
def so_cai(g, hut=.55, dong=.8, lat=0., chi=None, but=True, trong=False):
    """Gốc ở sàn dưới bục viết đặt bàn. dong: 0..1 số dòng đã ghi; hut: 0..1 cột đỏ «Hụt» dài tới đâu (được quá dong: cột dài ra); trong=True: cột để trống, chỉ có đầu mục; lat: 0..1 một trang đang lật. chi='cam': sổ mở đỡ trên cẳng tay, gốc ở lòng bàn tay, không bục."""
    so_hut = (1, 2, 1, 3, 2, 1, 4, 2, 3, 5)

    def so_mo(W, H, lech):
        """Sổ mở nhìn chếch: gốc giữa mép dưới gáy."""
        def P(k):                                                                  # trang trái k=-1, phải k=1: hơi vồng ở gáy
            return quad((0, -H + 4) if k > 0 else (-W + lech, -H), (W - lech, -H) if k > 0 else (0, -H + 4), (W, 0) if k > 0 else (0, 5), (0, 5) if k > 0 else (-W, 0))
        c = '#2f4a44'
        ob(g, L([(-W - 7, 6), (W + 7, 6), (W - lech + 6, -H - 6), (-W + lech - 6, -H - 6)]), [shade(c, .16), shade(c, -.3)], 3, kind='min')
        for k in (-1, 1):
            for i in (3, 2, 1):                                                    # tập giấy dày
                ob(g, L([(k * 2, 8 - i), (k * (W + i * 1.3), 1 + i * 1.1), (k * (W - lech + i * 1.3), -H + i), (k * 2, -H + 4 + i)]), ['#e6dcc0', '#c9bb98'], 1.4)
            q = P(k)
            trang = skia.Path()
            trang.moveTo(0, 5)
            trang.quadTo(k * W * .30, -7, k * W, 0)
            trang.lineTo(k * (W - lech), -H)
            trang.quadTo(k * W * .28, -H - 9, 0, -H + 4)
            trang.close()
            a, b = ('#d8cba8', '#fbf5e4') if k > 0 else ('#fbf5e4', '#d8cba8')
            ob(g, trang, [a, '#f7efda', b] if k > 0 else [a, '#f7efda', b], 2.4, (0 if k > 0 else -W, 0), (W if k > 0 else 0, 0))
            with g.clip(trang):
                n = 10
                for i in range(n + 1):
                    v = .16 + i * .078
                    g.line([q(0, v), q(1, v)], 1.2, '#7f9bb0', .65)
                g.line([q(0, .15), q(1, .15)], 2.4, '#3a2a1c', .85)
                cols = (.13, .56, .78) if k < 0 else (.26, .52, .985)
                for u in cols:
                    g.line([q(u, .03), q(u, .97)], 1.6 if k < 0 else 2, '#a8322a' if u in (.52, .985) and k > 0 else '#6d5a44', .75)
                r = rnd(f'sổ cái{k}')
                m = int(round(n * clamp(dong)))
                if k < 0:
                    for u0, u1 in ((.18, .5), (.60, .74), (.82, .95)):
                        g.line([q(u0, .09), q(u1, .09)], H * .032, MUC, .9)
                    for i in range(m):
                        v = .205 + i * .078
                        u, e = .16, r.uniform(.34, .53)
                        while u < e:
                            d = min(r.uniform(.05, .11), e - u + .01)
                            g.line([q(u, v), q(u + d, v)], H * .022, MUC, .85)
                            u += d + .022
                        so(g, r.randint(12, 98), *q(.67, v), H * .075, MUC, .9)
                        so(g, i + 1, *q(.065, v), H * .06, MUC, .7)
                        g.line([q(.82, v), q(.94, v)], H * .02, MUC, .7)
                else:
                    g.line([q(.05, .09), q(.2, .09)], H * .032, MUC, .9)
                    g.line([q(.31, .09), q(.47, .09)], H * .032, MUC, .9)
                    x, y = q(.75, .085)
                    g.text('Hụt', x, y + H * .012, H * .125, '#b8281e', 1., 'Regular', 'center')
                    g.poly([q(.525, .155), q(.98, .155), q(.98, .97), q(.525, .97)], '#c2281f', outline=False, shade_k=0, alpha=.15)
                    for i in range(m):
                        v = .205 + i * .078
                        ghi = r.randint(18, 98)                                     # thực nhận = số ghi trừ số hụt
                        so(g, ghi, *q(.13, v), H * .075, MUC, .9)
                        so(g, ghi - so_hut[i], *q(.39, v), H * .075, MUC, .9)
                    if not trong:
                        z = rnd('hụt')
                        for i in range(int(round(n * clamp(hut)))):
                            v = .205 + i * .078
                            so(g, so_hut[i], q(.75, v)[0] + z.uniform(-3, 3), q(.75, v)[1], H * .108, '#c2281f', 1.)
                            g.line([q(.60, v + .028), q(.90, v + .028)], 1.4, '#c2281f', .5)
                soft(g, L([(-13, 10), (13, 10), (13, -H - 10), (-13, -H - 10)]), '#3a2a1c', .34, 6)
        if 0 < lat < 1:                                                            # trang lật vòng qua gáy
            a = math.pi * ease(lat)
            x = math.cos(a) * W
            z = math.sin(a) * H * .5
            tr = skia.Path()
            tr.moveTo(0, 4)
            tr.quadTo(x * .5, -z * .5 - 8, x, -z * .9)
            tr.lineTo(x * .94, -H - z * .9)
            tr.quadTo(x * .5, -H - z * .5 - 8, 0, -H + 4)
            tr.close()
            ob(g, tr, ['#fbf5e4', '#d3c6a2'], 2.2)
        ob(g, L([(-6, 10), (6, 10), (5, -1), (-5, -1)]), ['#7a4630', '#4a281a'], 2)
        g.curve([(3, 2), (8, 14), (5, 30)], 4, '#a8322a')                             # dây đánh dấu trang
    if chi:
        with thang(g, 0):
            with g.at(4, 6, rot=-4):
                so_mo(78, 74, 8)
        return
    c = '#8a5f3a'
    contact(g, 0, 0, 158, 8, .42)
    ob(g, L([(-154, -22), (154, -22), (146, -132), (-146, -132)]), [shade(c, .16), shade(c, .34)], 2.8, (0, -132), (0, -20), kind='go', rot=90, a=.5)      # mặt bục dốc
    ob(g, L([(-154, 0), (154, 0), (154, -22), (-154, -22)]), [shade(c, .06), shade(c, -.26)], 3, kind='go', rot=90, a=.5)
    ob(g, R(-154, -30, 308, 9, 2), [shade(c, .4), shade(c, .02)], 2.4, kind='go', rot=90)
    ob(g, L([(-146, -132), (146, -132), (146, -150), (-146, -150)]), [shade(c, .12), shade(c, -.2)], 2.6, kind='go', rot=90)      # gờ sau để bút
    g.ellipse(0, -10, 4, 4, '#d8b566', width=1.6)
    with g.at(0, -40):
        so_mo(114, 124, 12)
    if but:
        ob(g, R(115, -176, 24, 26, 4), ['#4a5a6a', '#1f2832'], 2.4)                    # lọ mực đỏ trên gờ
        ob(g, R(119, -184, 16, 9, 2), ['#3a3a3e', '#1a1a1c'], 2)
        g.rect(119, -166, 16, 11, '#e9dcc0', width=1.4, shade_k=0, r=1)
        g.line([(122, -160.5), (132, -160.5)], 2.6, '#c2281f')
        with g.at(134, -50, rot=-84):                                                 # bút gác chéo mép trang
            ob(g, tube([(-6, 0), (74, 0)], 6, 4.4), ['#a83228', '#5f1a14'], 2.2)
            ob(g, L([(-6, -3), (-20, 0), (-6, 3)]), ['#d8dbe0', '#74777e'], 1.8)
