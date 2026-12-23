"""HC-VFX-091..120: ký ức và lời nói thành hình, chất phim theo thời, rồi mười sáu chuyển cảnh có ý.

Cùng quy ước với các lô trước. Chuyển cảnh nhận hai ảnh a, b và u chạy 0..1; hai đầu trùng khít ảnh nguồn.
"""
import math
from functools import lru_cache

import numpy as np
import skia

from ...core.registry import asset
from . import kit_khi as K
from .kit_khi import FULL, H, LIN, TAU, W, after, alpha8, bake, chu, clamp, cover, dash_text, ease, ends, grain, grid, lay, lerp, line_path, linear, mask_of, mix, motes, nen, net_dan, nguoi, opaque, pixels, premul, puff, put, radial, rand, rgb, shade, smooth_path, smudge, soft, spring, sprite, step, strokes, tile, tone, veil, wob  # noqa: F401

SAN = 880
NEAREST = skia.SamplingOptions()


# ================================================================ ký ức
@lru_cache(maxsize=12)
def _hat_nguoi(pose, hat, skirt, n):
    """Điểm rải đều trong bóng người cao 1, xếp từ đầu xuống chân."""
    m = mask_of(1.5, 1.4, lambda p: nguoi(p, .75, 1.35, 1., pose, '#ffffff', hat=hat, skirt=skirt), 150, 140)
    ys, xs = np.nonzero(m > .5)
    i = np.random.default_rng(5).choice(len(ys), n, replace=len(ys) < n)
    i = i[np.argsort(ys[i])]
    return (xs[i] + .5) / 100 - .75, (ys[i] + .5) / 100 - 1.35


@asset('HC-VFX-091', 'Bóng ký ức đứng trong sáng rồi tan', era='ALL', basis='người đã vắng hiện lại trong trí nhớ: hình chỉ có ánh sáng, tan từ dưới lên', tags=('anh_sang',), at=(1300, 890), z=-4, dur=8., look='ww1_nha_may')
def memory_figure(g, dur=8., h=470, pose=('dung', 'vay'), hat='khan', skirt=1., hien=(.3, 1.9), tan=(5., 7.4), c='#ffe6b0', face=-1):
    """Gốc ở chân bóng. pose: tư thế đầu và cuối, đổi rất chậm. hien, tan: (đầu, cuối) giây. Hạt sáng rời ra bay lên khi tan."""
    t = g.t
    k = ease((t - hien[0]) / (hien[1] - hien[0]))
    out = clamp((t - tan[0]) / (tan[1] - tan[0]))
    al = k * (1 - ease(out * 1.1))
    f = 1 + .05 * wob(t, 0, 1.3)
    g.beam([(-60, -900), (110, -900), (250, 14), (-250, 14)], c, .30 * al * f, 26)      # cột sáng từ trên rọi xuống
    g.beam([(-20, -900), (60, -900), (130, 14), (-130, 14)], c, .26 * al * f, 16)
    g.glow(0, 4, 330, c, .60 * al * f, sy=.16)
    g.glow(0, -h * .55, h * .82, c, .42 * al * f)
    p = (pose[0], pose[1], ease((t - 2.2) / 1.8))
    if al > .01:
        sw = .9 * wob(t, 1, .9)
        cut = lerp(.06, -1.25, ease(out))        # phần còn liền: chỉ từ mức này trở lên
        g.c.save()
        g.c.clipRect(skia.Rect.MakeLTRB(-h, -h * 1.5, h, h * cut))
        for z, th, a in ((.045, 1.9, .30), (.09, 1.45, .42)):         # viền sáng nhòe quanh người: vẽ nhỏ rồi phóng lên
            with veil(g, -h * .7, -h * 1.45, h * 1.4, h * 1.5, z, a * al) as q_:
                nguoi(q_, 0, 0, h, p, c, 1., face, hat, skirt, th, sw)
        nguoi(g, 0, 0, h, p, '#fff6e2', .74 * al, face, hat, skirt, 1., sw)
        g.c.restore()
    xs, ys = _hat_nguoi(pose[1], hat, skirt, 420)
    q = rand('hạt ký ức', 420, 5)
    if out > 0:                                 # rã từ chân lên đầu
        t0 = tan[0] + (tan[1] - tan[0]) * .80 * (1 + ys)
        v = np.clip((t - t0) / 1.7, 0, 1)
        on = (v > 0) & (v < 1)
        x = xs * h * face + 120 * v * (q[:, 0] - .35) + 26 * np.sin(v * 7 + q[:, 1] * TAU) * v
        y = ys * h - 330 * v ** 1.4 * (.5 + q[:, 2])
        motes(g, x, y, (3.2 + 4.6 * q[:, 3]) * (1 - .5 * v), on * (1 - v) * .98, '#fff3cf', levels=4)
    if k > 0:                                   # bụi sáng lơ lửng trong cột
        w = (q[:70, 0] + t * .045 * (1 + q[:70, 1])) % 1.
        motes(g, (q[:70, 2] - .5) * (150 + 330 * (1 - w)), -820 * w, 2 + 3 * q[:70, 3], np.sin(np.pi * w) * .9 * al, '#fff6dc', levels=3)


NHA = [([(-.86, .30), (.94, .30)], '#7c6a4a'),
       ([(-.56, .30), (-.56, -.02), (-.10, -.02), (-.10, .30)], '#f0dcae'),
       ([(-.68, .01), (-.52, -.29), (-.14, -.29), (.02, .01)], '#8c4a2c'),
       ([(-.40, .30), (-.40, .06), (-.25, .06), (-.25, .30)], '#5a3620'),
       ([(.50, .30), (.52, .10), (.48, -.06), (.60, -.06), (.585, .10), (.61, .30)], '#5b4232'),
       ([(.50, -.05), (.36, -.01), (.25, -.10), (.30, -.21), (.24, -.33), (.37, -.41), (.46, -.52), (.60, -.47), (.73, -.50), (.80, -.36), (.88, -.24), (.80, -.12), (.70, -.03), (.60, -.05), (.50, -.05)], '#cf3f2c'),
       ([(-.12, -.22), (-.04, -.33), (-.13, -.43), (-.03, -.54), (.06, -.60)], '#8b8379'),
       ([(.08, .30), (.105, .13), (.085, .05), (.12, .035), (.095, -.02), (.135, -.075), (.175, -.02), (.15, .035), (.185, .05), (.165, .13), (.19, .30)], '#2f4a68')]          # nền đất, vách nhà, mái, cửa, thân gạo, tán hoa gạo, khói, mẹ đứng cửa
CONG = (5, 6)                                   # nét vẽ cong mềm


@lru_cache(maxsize=4)
def _cho_chu(n):
    """Chỗ đậu của từng chữ dọc theo các nét cảnh: (x, y, góc, nét số)."""
    ms = [skia.PathMeasure(smooth_path(p) if i in CONG else line_path(p, False), False) for i, (p, _) in enumerate(NHA)]
    L = [m.getLength() for m in ms]
    out = []
    for j in range(n):
        s = (j + .5) / n * sum(L)
        for i, m in enumerate(ms):
            if s <= L[i] or i == len(ms) - 1:
                pos, tan = m.getPosTan(min(s, L[i]))
                out.append((pos.x(), pos.y(), math.degrees(math.atan2(tan.y(), tan.x())), i))
                break
            s -= L[i]
    return out


THU = ('Con đã về tới đầu làng.', 'Cây gạo vẫn đỏ, khói bếp', 'vẫn bay. Mẹ đứng ở cửa.', 'Con nhìn mãi mà chưa', 'dám gọi. Mẹ nhìn lên đi.')


@asset('HC-VFX-092', 'Chữ thư rời trang bay lên thành cảnh', era='ALL', basis='người đọc thư thấy cảnh hiện ra từ chữ; lời thư là hư cấu của phim', tags=('chu', 'muc'), at=(1310, 930), dur=9., look='cq_som_mai')
def letter_scene(g, dur=9., loi=THU, w=760, bay=(1.6, 5.4), canh=(1.12, 800, -475), ink='#2c2620'):
    """Gốc ở mép dưới lá thư. bay: (chữ đầu, chữ cuối) giây rời trang. canh: (cỡ, rộng, độ cao tâm) cảnh do chữ ghép thành; màu nước lên sau khi chữ đậu."""
    t = g.t
    flat = lambda x, y: (x * (1 - .20 * (-y) / 300), y * .62)        # noqa: E731  # trang giấy nằm nghiêng ra sau
    sheet = [flat(-w / 2, 0), flat(w / 2, -8), flat(w / 2 + 6, -300), flat(-w / 2 - 4, -306)]
    g.c.save()
    g.c.translate(8, 14)
    g.c.drawPath(line_path(sheet), g.paint('#000000', .34, 9))
    g.c.restore()
    g.path(line_path(sheet), '#f3e8cc', width=5, shade_k=.05)
    for x in (-w / 6, w / 6):                   # nếp gấp thư
        g.line([flat(x, -4), flat(x, -300)], 3, '#bba982', .7)
    size, letters = 46, []
    for r, s in enumerate(loi):
        x = -w / 2 + 48
        for ch in s:
            p, tw = chu(ch, size, 'Italic', 'left')
            if ch != ' ':
                letters.append((ch, x + tw / 2, -300 + 56 + 52 * r))
            x += tw
    n = len(letters)
    seats = _cho_chu(n)
    sc, cw, cy = canh
    S = cw / 1.8 * sc
    sang = ease((t - bay[1] - .5) / 1.4)
    if sang > 0:                                # cảnh lên màu nước
        g.glow(0, cy, 560, '#fff4d6', .75 * sang)
        for i, (pts, col) in enumerate(NHA):
            if i in (0, 6):
                continue
            q = [(x * S, y * S + cy) for x, y in pts]
            g.path(smooth_path(q, True) if i in CONG else line_path(q), mix(col, '#fff2d6', .22), outline=False, shade_k=.12, alpha=.88 * sang)
    for j, (ch, x, y) in enumerate(letters):
        p, _ = chu(ch, size, 'Italic', 'center')
        a, b, d = rand('chữ bay', n, 3)[j]
        t0 = lerp(bay[0], bay[1] - 1.5, (j / n) * .8 + .2 * a)
        k = clamp((t - t0) / 1.5)
        fx, fy = flat(x, y)
        if k <= 0:
            g.c.save()
            g.c.translate(fx, fy)
            g.c.scale(.93, .62)
            g.c.drawPath(p, g.paint(ink, .95))
            g.c.restore()
            continue
        ex, ey, ang, i = seats[j]
        s = ease(k)
        arc = math.sin(math.pi * k)
        ex, ey = ex * S, ey * S + cy + 3 * math.sin(t * 1.7 + j)
        ang = (ang + 90) % 180 - 90
        with g.at(lerp(fx, ex, s) + 150 * arc * (b - .5), lerp(fy, ey, s) - 60 * arc * d, rot=lerp(0, ang, s) + 200 * arc * (b - .5), scale=lerp(.9, 1.22, s) + .5 * arc):
            g.c.drawPath(p, g.paint(mix(ink, shade(NHA[i][1], -.42), s)))


# ---------------------------------------------------------------- bản đồ
def _nui(p, x, y, s, c):
    for d, z in ((0, 1.), (52, .74), (-46, .66)):
        p.curve([(x + (d - 40 * z) * s, y), (x + (d - 14 * z) * s, y - 48 * z * s), (x + d * s, y - 62 * z * s), (x + (d + 18 * z) * s, y - 44 * z * s), (x + (d + 42 * z) * s, y)], 6, c)
        for j in range(3):
            p.line([(x + (d + (6 + 9 * j) * z) * s, y - (44 - 13 * j) * z * s), (x + (d + (2 + 7 * j) * z) * s, y - (22 - 9 * j) * z * s)], 3, c, .8)


def _dau_moc(g, kind, k, c, red):
    """Dấu mốc vẽ tay trên bản đồ, gốc ở chân; k: nảy lên."""
    with g.at(0, 0, scale=max(.02, k)):
        if kind == 'nha':
            g.path(line_path([(-30, 0), (-30, -30), (-40, -28), (0, -64), (40, -28), (30, -30), (30, 0)]), '#e9d8ac', width=6, shade_k=0)
            g.rect(-9, -24, 18, 24, c, outline=False)
        elif kind == 'cay':
            g.curve([(0, 0), (2, -30), (-1, -44)], 9, c)
            for x, y, r in ((-20, -58, 24), (18, -62, 25), (0, -84, 25)):
                g.ellipse(x, y, r, r * .9, '#9aa866', width=5, shade_k=0)
        elif kind == 'gieng':
            g.ellipse(0, -8, 32, 14, '#8aa3a6', width=6, shade_k=0)
            g.line([(-28, -10), (-24, -66), (24, -66), (28, -10)], 6, c)
            g.line([(0, -66), (0, -26)], 4, c)
        elif kind == 'cau':
            g.curve([(-52, 8), (0, -28), (52, 8)], 8, c)
            for x in (-34, -12, 12, 34):
                g.line([(x, -14 + abs(x) * .30), (x, -36 + abs(x) * .30)], 5, c)
            g.curve([(-52, -14), (0, -50), (52, -14)], 6, c)
        elif kind == 'x':
            g.line([(-26, -26), (26, 26)], 15, red)
            g.line([(26, -26), (-26, 26)], 15, red)


DUONG = [(-330, 190), (-250, 120), (-262, 40), (-170, -20), (-70, 14), (10, 96), (118, 110), (176, 26), (150, -76), (232, -140), (322, -128)]


@asset('HC-VFX-093', 'Bản đồ tay vẽ hiện dần đường đi', era='ALL', basis='bản đồ người dân tự vẽ bằng trí nhớ; địa danh và hình thế hư cấu', tags=('do_hoa', 'muc'), at=(1345, 560), dur=8., look='cq_dem_vay')
def hand_map(g, dur=8., di=(1.2, 6.4), c='#2e1c10', red='#d23a22', giay='#a5824f', moc=((0., 'nha'), (.22, 'cay'), (.42, 'gieng'), (.66, 'cau'), (1., 'x'))):
    """Gốc giữa bản đồ. di: giây nét đường chạy từ đầu tới đích. moc: (quãng đường 0..1, hình) từng dấu mốc nảy lên khi nét tới nơi."""
    t = g.t
    unroll = ease(t / 1.1)
    w, h = 860 * lerp(.12, 1, unroll), 600
    edge = [(-w / 2, -h * .46), (-w * .30, -h * .50), (-w * .05, -h * .47), (w * .22, -h * .51), (w / 2, -h * .46), (w * .485, -h * .10), (w * .505, h * .18), (w / 2, h * .47), (w * .20, h * .50), (-w * .10, h * .465), (-w * .34, h * .505), (-w / 2, h * .46), (-w * .488, h * .12), (-w * .508, -h * .16)]
    sheet = smooth_path(edge, True)
    g.c.save()
    g.c.translate(10, 16)
    g.c.drawPath(sheet, g.paint('#000000', .42, 12))
    g.c.restore()
    g.path(sheet, giay, width=6, shade_k=.10)
    g.c.save()
    g.c.clipPath(sheet, skia.ClipOp.kIntersect, True)
    g.c.drawRect(skia.Rect.MakeLTRB(-460, -320, 460, 320), grain(_o_giay(), 0, 0, 4., 4., '#5a3614', .50))
    g.c.drawPath(sheet, g.stroke_paint('#6b431c', 70, .36, 24))
    ink = lerp(0, 1, ease((t - .5) / .9))
    if ink > 0:                                 # hình thế: sông, núi, ruộng
        with g.at(0, 0, alpha=ink):
            g.curve([(-60, -310), (-20, -200), (60, -150), (70, -40), (140, 60), (90, 170), (150, 320)], 34, '#7c9a9c', .85)
            g.curve([(-60, -310), (-20, -200), (60, -150), (70, -40), (140, 60), (90, 170), (150, 320)], 4, '#4f6d73', .9)
            _nui(g, -330, -150, 1.2, c)
            _nui(g, 330, 170, 1.0, c)
            for j in range(9):
                x, y = -110 + 34 * (j % 3) + 16 * (j // 3), 190 + 30 * (j // 3)
                g.curve([(x - 11, y), (x, y - 9), (x + 11, y)], 4, c, .75)
            g.line([(395, -250), (395, -190)], 6, c)
            g.path(line_path([(395, -272), (380, -238), (410, -238)]), c, outline=False)
    f = clamp((t - di[0]) / (di[1] - di[0]))
    path = smooth_path(DUONG)
    part, tip = net_dan(path, f)
    if f > 0:
        p = g.stroke_paint(red, 11, .95)
        p.setPathEffect(skia.DashPathEffect.Make([30, 20], 0))
        g.c.drawPath(part, p)
    m = skia.PathMeasure(path, False)
    for u, kind in moc:
        e = t - lerp(di[0], di[1], u) - (0 if u else -.3)
        if e > 0:
            q = m.getPosTan(m.getLength() * u)[0]
            off = (0, 0) if kind == 'x' else (0, 10) if kind == 'cau' else (0, -18)
            with g.at(q.x() + off[0], q.y() + off[1]):
                _dau_moc(g, kind, spring(e, .5, 8, 13), c, red)
    if tip is not None and f < 1:
        g.glow(tip.x(), tip.y(), 60, '#ffdf9a', .7)
        g.ellipse(tip.x(), tip.y() - 5 * abs(math.sin(t * 9)), 12, 12, red, width=4, shade_k=0)
    g.c.restore()
    for s in (-1, 1):                           # hai mép cuộn
        x = s * (w / 2 + 4)
        g.path(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 19, -h * .50 - 6, x + 19, h * .50 + 6), 17, 17)), shade(giay, -.18), width=6, shade_k=.18)
        g.line([(x - 6, -h * .47), (x - 6, h * .47)], 4, shade(giay, .25), .7)


@lru_cache(maxsize=1)
def _o_giay():
    return alpha8(np.clip(tile('ố giấy', 256, 256, 2.0) * 1.9 - 1.05, 0, 1) + .22 * tile('sợi giấy', 256, 256, .8, 4.) ** 3)


# ---------------------------------------------------------------- ảnh cũ
@asset('HC-VFX-094', 'Ảnh cũ phai mất người', era='ALL', basis='ảnh gia đình để lâu; người đi rồi thì chỗ trong ảnh trắng dần, ẩn dụ của phim', tags=('do_hoa',), at=(1290, 560), dur=8., look='ww1_van_phong')
def photo_fade(g, dur=8., mat=((1, 1.4), (3, 3.0), (4, 4.6)), giay=1.8, w=720, h=520, sac=('#d8bf94', '#5b4128')):
    """Gốc giữa tấm ảnh. mat: (người thứ mấy tính từ trái 0..4, giây bắt đầu phai). Người ở lại vẫn đứng nguyên chỗ, chừa khoảng trống."""
    t = g.t
    with g.at(0, 0, rot=-3 + .6 * wob(t, 0, .8)):
        g.c.save()
        g.c.translate(12, 18)
        g.c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), g.paint('#000000', .45, 12))
        g.c.restore()
        g.rect(-w / 2, -h / 2, w, h, '#efe3c8', width=6, shade_k=.05)
        x0, y0, iw, ih = -w / 2 + 38, -h / 2 + 38, w - 76, h - 104
        dash_text(g, -110, h / 2 - 24, 220, 32, '#5b4a34', .8, 'sau ảnh', 4)
        g.c.save()
        g.c.clipRect(skia.Rect.MakeXYWH(x0, y0, iw, ih))
        g.c.drawRect(skia.Rect.MakeXYWH(x0, y0, iw, ih), skia.Paint(Shader=linear((0, y0), (0, y0 + ih), [(mix(*sac, .30), 1), (mix(*sac, .08), 1), (mix(*sac, .42), 1)], [0, .62, 1])))
        g.path(smooth_path([(x0 - 20, y0 + ih * .60), (x0 + iw * .22, y0 + ih * .44), (x0 + iw * .55, y0 + ih * .56), (x0 + iw * .82, y0 + ih * .42), (x0 + iw + 20, y0 + ih * .55), (x0 + iw + 20, y0 + ih * .80), (x0 - 20, y0 + ih * .80)], True), mix(*sac, .34), outline=False, shade_k=0)
        g.c.drawRect(skia.Rect.MakeLTRB(x0, y0 + ih * .78, x0 + iw, y0 + ih), g.paint(mix(*sac, .50)))
        g.poly([(x0 + iw * .60, y0 + ih * .62), (x0 + iw * .78, y0 + ih * .30), (x0 + iw * .96, y0 + ih * .62)], mix(*sac, .56), outline=False, shade_k=0)
        g.rect(x0 + iw * .65, y0 + ih * .60, iw * .26, ih * .20, mix(*sac, .44), outline=False)
        foot = y0 + ih * .93
        who = ((.14, 262, 'dung', 'mu_canh', 0., 1), (.31, 236, 'dung', 'bui', 1., 1), (.50, 150, 'dung', '', 0., 1), (.67, 270, 'dung', 'mu', 0., -1), (.85, 216, 'dung', 'khan', 1., -1))
        gone = dict(mat)
        for i, (u, hh, pose, hat, sk, face) in enumerate(who):
            k = ease((t - gone[i]) / giay) if i in gone else 0.
            x = x0 + iw * u
            if k > 0:                           # khoảng trống còn viền sáng mờ
                nguoi(g, x, foot, hh, pose, mix('#efe3c8', sac[0], .35), .95 * k, face, hat, sk, 1.10)
            if k < 1:
                nguoi(g, x, foot, hh, pose, mix(sac[1], '#1d120a', .45), 1 - k, face, hat, sk, 1.10)
            if 0 < k < 1:                       # hạt ảnh bong ra
                xs, ys = _hat_nguoi(pose, hat, sk, 160)
                q = rand(f'bong{i}', 160, 3)
                v = np.clip(k * 1.6 - q[:, 0] * .6, 0, 1)
                motes(g, x + xs * hh * face + 130 * v * v + 14 * np.sin(v * 8 + q[:, 1] * 9), foot + ys * hh - 60 * v * (q[:, 2] - .2), 3.4 * (1 - .5 * v), (v > 0) * (1 - v) * .9, sac[1], levels=2, sizes=2)
        g.c.drawRect(skia.Rect.MakeXYWH(x0, y0, iw, ih), grain(_o_giay(), 0, 0, 3., 3., '#fff4da', .42))
        for a, b, d in rand('xước ảnh', 5, 3):
            g.curve([(x0 + iw * a, y0), (x0 + iw * a + 20 * (b - .5), y0 + ih * .5), (x0 + iw * a + 44 * (d - .5), y0 + ih)], 2, '#fff6e2', .45)
        g.c.restore()
        for sx in (-1, 1):                      # góc cài ảnh album
            for sy in (-1, 1):
                g.poly([(sx * w / 2 * 1.02, sy * h / 2 * 1.03), (sx * (w / 2 - 66), sy * h / 2 * 1.03), (sx * w / 2 * 1.02, sy * (h / 2 - 66))], '#3b2d22', width=4, shade_k=0)


# ---------------------------------------------------------------- bốn mùa
MUA = (('#bcd9e6', '#f3e4e2', '#8fae6a'), ('#6fb1d6', '#d9eef2', '#4f8a43'), ('#d9a566', '#f3ddb0', '#a5823f'), ('#8e9fb4', '#dbe3ea', '#eef4f8'))        # trời trên, trời dưới, đất: xuân hạ thu đông


@asset('HC-VFX-095', 'Bốn mùa đổi ngoài khung cửa', era='ALL', basis='người ngồi yên một chỗ nhìn cây trước nhà qua bốn mùa', tags=('khong_khi',), at=(1300, 880), z=-10, dur=10., look='trung_tinh')
def door_seasons(g, dur=10., w=470, h=720, mua=(0, 1, 2, 3), khung='#6a4a30'):
    """Gốc ở giữa ngưỡng cửa. mua: thứ tự các mùa (0 xuân, 1 hạ, 2 thu, 3 đông), chia đều cả đoạn, chỗ giao nhau hòa mềm."""
    t = g.t
    f = clamp(t / dur) * len(mua) - .5
    i = max(0, min(len(mua) - 1, int(math.floor(f))))
    j = min(len(mua) - 1, i + 1)
    k = ease(clamp((f - i - .30) / .40)) if f > 0 else 0.
    A, B = mua[i], mua[j]
    wt = [0.] * 4
    wt[A] += 1 - k
    wt[B] += k
    col = [mix(MUA[A][q], MUA[B][q], k) for q in range(3)]
    box = skia.Rect.MakeLTRB(-w / 2, -h, w / 2, 0)
    g.rect(-w / 2 - 42, -h - 48, w + 84, h + 48, khung, width=7, r=3, shade_k=.12)
    g.c.save()
    g.c.clipRect(box)
    g.c.drawRect(box, skia.Paint(Shader=linear((0, -h), (0, -h * .2), [(col[0], 1), (col[1], 1)])))
    if wt[1] > .02:
        g.glow(120, -h + 120, 210, '#fff3b0', .95 * wt[1])
        g.ellipse(120, -h + 120, 44, 44, '#fff7cf', outline=False, shade_k=0, alpha=wt[1])
    g.path(smooth_path([(-w, -170), (-140, -250), (30, -196), (190, -262), (w, -180), (w, 40), (-w, 40)], True), mix(col[2], col[1], .45), outline=False, shade_k=0)
    g.path(smooth_path([(-w, -120), (-60, -150), (160, -112), (w, -140), (w, 40), (-w, 40)], True), col[2], outline=False, shade_k=.08)
    g.path(smooth_path([(-70, 10), (-20, -70), (10, -120), (40, -120), (40, -66), (90, 10)], True), mix(shade(col[2], .25), '#c9b48a', .5 * (1 - wt[3])), outline=False, shade_k=0)       # lối đi
    sway = 7 * wob(t, 0, 1.3)
    tree = '#4a3626'
    g.limb([(-86, -84), (-78, -250), (-52, -380)], 46, 22, tree)
    twig = (((-78, -260), (-150, -350), (-190, -430)), ((-64, -330), (20, -420), (88, -480)), ((-54, -376), (-70, -470), (-110, -550)), ((-52, -380), (-10, -480), (10, -580)), ((-20, -374), (60, -380), (130, -400)))
    for p in twig:
        g.limb([p[0], (p[1][0] + sway * .4, p[1][1]), (p[2][0] + sway, p[2][1])], 17, 7, tree)
    q = rand('lá bốn mùa', 150, 5)
    leafy = [(wt[1], '#3f8040', '#6fae55', 1.0), (wt[0], '#e98fa6', '#fbd3dc', .72), (wt[2], '#c4562a', '#eda63e', .82)]
    for a, c0, c1, z in leafy:
        if a < .02:
            continue
        for u, v, d, e, s in q:
            p = twig[int(u * 5)]
            f2 = .25 + .85 * v
            bx = lerp(p[1][0], p[2][0], f2 * 2 - 1) if f2 > .5 else lerp(p[0][0], p[1][0], f2 * 2)
            by = lerp(p[1][1], p[2][1], f2 * 2 - 1) if f2 > .5 else lerp(p[0][1], p[1][1], f2 * 2)
            r = (12 + 19 * s) * z * a ** .6
            g.ellipse(bx + 86 * (d - .5) + sway * v, by + 82 * (e - .5), r, r * .82, mix(c0, c1, s), outline=False, shade_k=0, alpha=min(1., a * 1.4))
    if wt[3] > .02:                             # tuyết đậu trên cành và ngưỡng
        for p in twig:
            g.line([(p[0][0], p[0][1] - 8), (p[1][0] + sway * .4, p[1][1] - 9), (p[2][0] + sway, p[2][1] - 5)], 11, '#ffffff', wt[3])
    for u, v, d, e, s in rand('rơi bốn mùa', 60, 5):         # cánh hoa, lá vàng, tuyết rơi
        n0 = (t * (.16 + .16 * v) * (1 + .7 * wt[3]) + u) % 1.
        x, y = -w / 2 + (w + 80) * d + 46 * math.sin(t * 1.6 + e * 9), -h + h * 1.05 * n0
        a = wt[0] * .9 + wt[2] + wt[3]
        if a > .03 and s < (.35 * wt[0] + .5 * wt[2] + 1. * wt[3]) / a:
            c = mix(mix('#f6b9c8', '#e08a34', wt[2] / a), '#ffffff', wt[3] / a)
            r = 6 + 5 * e
            g.ellipse(x, y, r, r * lerp(.45 + .5 * abs(math.sin(t * 3 + u * 9)), 1, wt[3]), c, outline=False, shade_k=0, alpha=min(1., a))
    if wt[1] > .02:                             # bóng chuồn chuồn mùa hạ
        for z in (0, 1):
            x, y = -120 + 250 * z + 90 * math.sin(t * .9 + z * 2), -180 - 70 * z + 34 * math.sin(t * 1.7 + z)
            g.line([(x - 20, y), (x + 20, y)], 6, '#a33d2b', wt[1])
            for s in (-1, 1):
                g.line([(x + 6, y), (x + 6 + 9 * s, y - 20 * math.sin(t * 40 + s) - 6)], 5, '#eaf7fb', .8 * wt[1])
    g.c.restore()
    g.c.drawRect(box, g.stroke_paint('#23170f', 6))
    g.rect(-w / 2 - 60, -6, w + 120, 30, shade(khung, .12), width=6, r=3)
    warm = mix(col[1], '#ffffff', .2)
    g.beam([(-w / 2, 26), (w / 2, 26), (w / 2 + 60, 190), (-w / 2 - 330, 190)], warm, .30, 14)


@asset('HC-VFX-096', 'Tờ lịch rơi', era='ALL', basis='lịch bóc từng tờ, in sẵn số ngày; năm tháng để trống cho phim điền', tags=('do_hoa', 'chu'), at=(1290, 470), dur=7., look='ww2_pho_mua')
def calendar_fall(g, dur=7., tu=1, so=14, chu_tren='THÁNG BA', nhanh=(.4, 6.4), do='#a8322a', w=330, h=400):
    """Gốc giữa tờ lịch trên tường. tu: ngày đầu, so: số tờ bóc. nhanh: giây bóc tờ đầu và tờ cuối, nhịp gấp dần rồi chậm lại ở tờ cuối."""
    t = g.t

    def luc(i):                                 # giây tờ thứ i rời khối lịch
        u = i / max(1, so - 1)
        return lerp(nhanh[0], nhanh[1], .5 * u + .5 * (.5 - .5 * math.cos(math.pi * u)) if u < 1 else 1)

    def to(i, a=1.):
        g.rect(-w / 2, -h / 2, w, h, '#f6eeda', width=5, r=4, shade_k=.03)
        p, tw = chu(chu_tren, 40, 'Regular', spacing=3)
        g.c.save()
        g.c.translate(0, -h / 2 + 62)
        g.c.scale(min(1., (w - 50) / tw), 1)
        g.c.drawPath(p, g.paint('#3a3028'))
        g.c.restore()
        g.line([(-w / 2 + 30, -h / 2 + 82), (w / 2 - 30, -h / 2 + 82)], 4, '#3a3028')
        n = (tu + i - 1) % 31 + 1
        p, _ = chu(str(n), 250, 'Regular')
        g.c.save()
        g.c.translate(0, 112)
        g.c.drawPath(p, g.paint(do if n % 7 == 0 else '#2a221c'))
        g.c.restore()
        dash_text(g, -70, 166, 140, 24, '#6a5a46', .8, f'lịch{n}', 3)
    now = sum(1 for i in range(so) if t >= luc(i))
    g.c.save()
    g.c.translate(12, 18)
    g.c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 22, -h / 2 - 74, w + 44, h + 104), g.paint('#000000', .38, 12))
    g.c.restore()
    g.rect(-w / 2 - 22, -h / 2 - 74, w + 44, h + 104, '#7a3527', width=6, r=6)
    g.ellipse(0, -h / 2 - 48, 11, 11, '#d8c49a', width=4, shade_k=0)
    for z in range(4, 0, -1):                   # khối lịch mỏng dần
        d = 2.6 * z * (1 - .7 * now / so)
        g.rect(-w / 2 + d * .4, -h / 2 + d, w, h, shade('#f6eeda', -.10 * z), width=3, r=4, shade_k=0)
    to(now)
    g.rect(-w / 2 - 6, -h / 2 - 12, w + 12, 28, '#3f2b20', width=5, r=4)
    for i in range(max(0, now - 9), now):       # các tờ đang bay
        e = t - luc(i)
        a, b, d = rand('tờ lịch', 64, 3)[i % 64]
        if e > 2.6:
            continue
        lift = ease(e / .22)
        s = 1 if i % 2 else -1
        x = s * (170 + 330 * a) * (.62 if s < 0 else 1.) * e ** .9 + 60 * math.sin(e * 5 + i) * min(1, e)
        y = -70 * math.sin(min(1., e / .5) * math.pi) * (.5 + b) + 330 * max(0., e - .16) ** 1.55
        with g.at(x, y, rot=s * (60 * e + 26 * math.sin(e * 6 + i)) * lift, scale=1.):
            g.c.save()
            g.c.scale(lerp(1, .35 + .65 * abs(math.cos(e * 4.3 + i * .4)), lift) * (1 - .12 * e), lerp(1, .5 + .5 * abs(math.cos(e * 3.1)), lift) * (1 - .12 * e))
            to(i)
            g.c.restore()


@asset('HC-VFX-097', 'Lời thì thầm chuyền từ người sang người', era='ALL', basis='tin đồn đi qua hàng người, mỗi lần chuyền lại đổi một chút; đồ họa kể chuyện', tags=('do_hoa',), at=(0, 0), z=-20, dur=9., look='cq_dem_vay')
def whisper_chain(g, dur=9., n=5, x=(1000, 1720), san=868, h=330, tu=.5, moi=1.55, c='#1b151c', sac=('#ffe6a8', '#ffb45e', '#f0763c', '#d8443a', '#a12c4c')):
    """Gốc góc trên trái cảnh toàn, vẽ sau diễn viên. moi: giây mỗi lần chuyền. Đốm lời lớn dần, mọc gai và đổi màu theo sac; người đầu hàng nhận lời từ diễn viên phía trái."""
    t = g.t
    xs = [lerp(x[0], x[1], i / (n - 1)) for i in range(n)]
    hats = ('non', 'bui', '', 'khan', 'mu')
    hh = [h * (.94 + .16 * ((i * 7) % 3) / 2) for i in range(n)]
    p = (t - tu) / moi                          # số lần đã chuyền
    for i, xx in enumerate(xs):
        # người i nói cho người i+1 trong khoảng i..i+1
        say = math.sin(math.pi * clamp((p - i) / 1.)) ** .6 if 0 < p - i < 1 and i < n - 1 else 0.
        hear = math.sin(math.pi * clamp((p - i + 1) / 1.)) ** .6 if 0 < p - i + 1 < 1 and i else 0.
        if p >= n - 1 and i == n - 1:
            say = 0.
        pose = ('dung', 'thi_tham', say) if say > hear else ('dung', 'nghe', hear)
        face = 1 if i < n - 1 and p >= i else -1
        if hear > say:
            face = -1
        got = p > i - .2
        g.glow(xx, san - hh[i] * .5, h * .7, sac[min(i, 4)], .30 * got * (.7 + .3 * math.sin(t * 2 + i)))
        nguoi(g, xx, san, hh[i], pose, c, 1., face, hats[i % 5], skirt=.9 if i % 2 else 0., rim=sac[min(i, 4)] if got else None, sway=.6 * math.sin(t * 1.2 + i * 1.7))
    for i in range(-1, n - 1):                  # vệt lời cong từ miệng người này sang tai người kia
        k = clamp((p - i - .18) / .62)
        if not 0 < k:
            continue
        x0, y0 = (xs[i] + 26, san - hh[i] * .93) if i >= 0 else (xs[0] - 190, san - h * .97)
        x1, y1 = xs[i + 1] - 26, san - hh[i + 1] * .95
        top = min(y0, y1) - 105 - 26 * (i + 1)
        old = clamp((p - i - .8) / 1.4)
        col = sac[min(max(i, 0), 4)]
        m = 22
        pts = [((1 - v) ** 2 * x0 + 2 * v * (1 - v) * (x0 + x1) / 2 + v * v * x1, (1 - v) ** 2 * y0 + 2 * v * (1 - v) * top + v * v * y1) for v in (j / m for j in range(m + 1))]
        a = int(max(0., old) * m)
        b = int(k * m)
        for j in range(a, b, 2):                # vệt là chuỗi gạch ngắn như lời nói
            g.line([pts[j], pts[min(m, j + 1)]], 5 + 2.2 * (i + 1), col, .9 * (1 - old))
        if k < 1:                               # đốm lời
            px, py = pts[min(m, b)]
            r = 15 + 8 * (i + 1)
            spikes = 4 + 2 * (i + 1)
            g.glow(px, py, r * 4.2, col, .8)
            blob = [(px + r * (1 + (.10 + .13 * (i + 1)) * (1 if q % 2 else -1)) * math.cos(q * math.pi / spikes + t * 2), py + r * (1 + (.10 + .13 * (i + 1)) * (1 if q % 2 else -1)) * math.sin(q * math.pi / spikes + t * 2)) for q in range(2 * spikes)]
            g.path(smooth_path(blob, True) if i < 1 else line_path(blob), col, width=5, shade_k=0)
    if p > n - 1:                               # tới cuối hàng: lời nổ to thành bong bóng gai
        e = (p - n + 1) * moi
        k = spring(e, .5, 7, 12)
        px, py = xs[-1] - 40, san - h * 1.62
        r = 92 * k
        blob = [(px + r * (1.24 if q % 2 else .82) * math.cos(q * TAU / 22 + .05 * math.sin(t * 9)), py + r * (.92 if q % 2 else .62) * math.sin(q * TAU / 22)) for q in range(22)]
        if k > .02:
            g.glow(px, py, r * 2.6, sac[4], .7)
            g.path(line_path(blob), sac[4], width=7, shade_k=0)
            for z in (-1, 0, 1):
                dash_text(g, px - 46, py + 30 * z + 8, 92, 26, '#ffe9c9', .95, f'đồn{z}', 3)


@asset('HC-VFX-098', 'Vạch đếm ngày hiện trên vách', era='ALL', basis='người chờ hoặc bị giữ lâu khắc vạch đếm ngày, năm vạch một bó', tags=('do_hoa',), at=(0, 0), z=-20, dur=8., look='ww1_lan_dem')
def tally_wall(g, dur=8., vung=(930, 250, 850, 520), so=95, tu=.3, het=7.2, c='#efe6d2', co=1.):
    """Gốc góc trên trái cảnh toàn. vung: (x, y, rộng, cao) khoảng vách. Vài vạch đầu khắc chậm, sau đó dồn dập; bụi vách rơi theo mũi khắc."""
    t = g.t
    x0, y0, w, h = vung
    gx, gy = 124 * co, 128 * co
    per = max(1, int(w // gx))
    k = clamp((t - tu) / (het - tu))
    done = so * k ** 1.9
    for i in range(min(so, int(done) + 1)):
        f = clamp(done - i)
        if f <= 0:
            continue
        b, m = divmod(i, 5)
        r, col = divmod(b, per)
        a, d, e, s = rand('vạch', 256, 4)[i % 256]
        ox, oy = x0 + col * gx + 9 * (rand('bó', 64, 1)[b % 64, 0] - .5), y0 + r * gy + 13 * (rand('bó2', 64, 1)[b % 64, 0] - .5)
        if m < 4:
            p0, p1 = (ox + 21 * m * co + 6 * (a - .5), oy + 7 * (d - .5)), (ox + 21 * m * co + 11 * (e - .5), oy + (84 + 12 * (s - .5)) * co)
        else:
            p0, p1 = (ox - 17 * co, oy + (66 + 12 * a) * co), (ox + 82 * co, oy + (14 + 10 * d) * co)
        q = (lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f))
        g.line([(p0[0] + 4, p0[1] + 4), (q[0] + 4, q[1] + 4)], 9 * co, '#120c08', .55)
        g.line([p0, q], (6.4 + 2.5 * s) * co, c, .95)
        if f < 1 or (i == int(done) - 1):       # mũi khắc
            g.glow(q[0], q[1], 46, '#ffe2ac', .7)
            for j, (u, v, z) in enumerate(rand('mạt vách', 9, 3)):
                fall = (t * 1.6 + u) % 1.
                g.ellipse(q[0] + 40 * (v - .5), q[1] + 170 * fall * fall, 3 + 3 * z, 3 + 3 * z, c, outline=False, shade_k=0, alpha=1 - fall)


@asset('HC-VFX-099', 'Tro giấy thành đàn chim', era='ALL', basis='đốt thư gửi người đã khuất, giấy tiễn; tro bay lên hóa thành chim là hình tượng của phim', tags=('khong_khi', 'lua'), at=(1330, 890), dur=9., look='ww1_ben_cang')
def ash_birds(g, dur=9., n=46, huong=-1., cao=(300, 640), hoa=.38, c=('#3a3436', '#f4efe6'), than=True):
    """Gốc ở chậu tro. huong: −1 bay sang trái, 1 sang phải. hoa: quãng đời 0..1 mà mảnh tro mở cánh thành chim. Mảnh nào cũng từ chậu ra, không có con nào tự hiện."""
    t = g.t
    if than:                                    # chậu đất còn than
        g.ellipse(0, 4, 150, 18, '#000000', outline=False, shade_k=0, alpha=.35)
        g.path(smooth_path([(-128, -78), (-112, -24), (-62, 0), (62, 0), (112, -24), (128, -78)], True), '#6e4a36', width=6, shade_k=.18)
        g.ellipse(0, -80, 130, 24, '#2b211d', width=6, shade_k=0)
        f = 1 + .08 * wob(t, 0, 5.)
        g.glow(0, -84, 190 * f, '#ff8a3c', .62)
        for a, b, d in rand('than chậu', 16, 3):
            g.ellipse((a - .5) * 190, -82 + 24 * (b - .5), 9 + 7 * d, 5 + 4 * d, mix('#5a2216', '#ffab4a', clamp(.5 + .5 * wob(t, a * 20, 2.2))), outline=False, shade_k=0)
    q = rand('tro chim', n, 7)
    for i in np.argsort(q[:, 3]):
        a, b, d, e, f, s, z = q[i]
        t0 = .1 + 5.2 * i / n
        life = 4.6 + 1.6 * b
        u = (t - t0) / life
        if not 0 < u < 1:
            continue
        rise = ease(min(1., u / .42))
        spiral = (1 - ease((u - .12) / .40)) * 105 * min(1., u * 9)
        fly = max(0., u - hoa * .8) / (1 - hoa * .8)
        x = spiral * math.cos(u * 17 + a * TAU) + 60 * (d - .5) * rise + huong * (1250 + 420 * s) * fly ** 1.35
        y = -90 - lerp(*cao, f) * rise + spiral * .28 * math.sin(u * 17 + a * TAU) - 90 * fly * (.3 + z) + 18 * math.sin(t * 1.6 + i)
        k = ease((u - hoa * .72) / (hoa * .5))
        r = lerp(13 + 9 * e, 40 + 34 * e, k)
        col = mix(c[0], c[1], k)
        al = min(1., (1 - u) * 7) * min(1., u * 14)
        if k < .02:
            with g.at(x, y, rot=t * 150 + 90 * i, sy=.4 + .6 * abs(math.sin(t * 4 + i))):
                g.path(smooth_path([(-r, 0), (-r * .3, -r * .7), (r, -r * .2), (r * .6, r * .5), (-r * .4, r * .4)], True), mix(c[0], '#ff8a3c', max(0., .8 - u * 5)), outline=False, shade_k=0, alpha=al)
            continue
        flap = math.sin(t * (9 + 4 * a) + i * 1.7)
        tilt = (1 - k) * 90 * math.sin(t * 3 + i)
        with g.at(x, y, rot=tilt - huong * 8, scale=1.):
            g.c.scale(huong, 1)
            body = smooth_path([(-r * .75, r * .06), (-r * .20, -r * .13), (r * .45, -r * .14), (r * .84, -r * .02), (r * .42, r * .13), (-r * .2, r * .15)], True)

            def canh(ty, dx, cc):               # cánh nhìn chếch: gốc rộng, ngón nhọn vuốt về sau
                g.path(smooth_path([(r * .40, -r * .04), (r * (.34 + dx), ty * .52), (r * (-.10 + dx), ty), (-r * (.30 - dx), ty * .80), (-r * .28, ty * .36), (-r * .32, r * .04)], True), cc, width=3.5, shade_k=0, alpha=al)
            canh(-r * (.86 + .42 * flap) * k, .10, shade(col, -.20))      # cánh xa luôn vươn lên
            g.path(body, col, width=3.5, shade_k=0, alpha=al)
            g.path(line_path([(-r * .62, r * .02), (-r * 1.12, -r * .12), (-r * 1.05, r * .16)]), col, width=3, shade_k=0, alpha=al)
            canh(-r * (-.42 + .95 * flap) * k, -.06, col)                 # cánh gần quạt lên xuống


# ================================================================ chất phim theo thời
def _bui_phim(g, key, n, c, a=.9):
    """Bụi, tóc trên phim: đổi chỗ mỗi khung 1/12 giây."""
    f = int(g.t * 12)
    for x, y, r, s in rand(f'{key}{f % 48}', n, 4):
        if s < .7:
            g.ellipse(W * x, H * y, 2 + 6 * r, 2 + 5 * r * s, c, outline=False, shade_k=0, alpha=a)
        else:
            g.curve([(W * x, H * y), (W * x + 34 * (r - .5), H * y + 26 * s), (W * x + 60 * (s - .5), H * y + 60 * r)], 2.4, c, a)


@lru_cache(maxsize=8)
def _nhiem_vien(kind):
    """Mặt nạ tối dần ra mép, cỡ nhỏ."""
    x, y = grid(192, 108)
    if kind == 'câm':
        q = np.hypot(np.maximum(np.abs(x - W / 2) - 640, 0), np.maximum(np.abs(y - H / 2) - 210, 0))      # cổng phim: chữ nhật bo góc rộng, mép nhòe
        return np.maximum(step(q, 250, 300), .30 * step(q, 60, 260))
    d = np.maximum(np.abs(x - W / 2) / (W / 2), np.abs(y - H / 2) / (H / 2))
    return step(d, .72, 1.05) * .75


@asset('HC-VFX-100', 'Phim câm thập niên 1910 xước, nháy', era='WW1', basis='phim nitrat quay tay trước 1918: đơn sắc ngả nâu, nháy sáng không đều, xước dọc, bốn góc tối tròn', tags=('do_hoa',), screen=True, at=(0, 0), dur=5., look='ww1_ben_cang')
def silent_film(g, dur=5., nhip=16, am=('#1a120b', '#f6e6c4'), xuoc=5, nhay=.05, muc=1.):
    """Đổi cả khung sang đơn sắc rồi rung theo nhịp quay tay. nhip: khung hình mỗi giây của máy quay cũ. muc: 0..1 độ ngả sang phim câm.
    nhay: biên độ nháy sáng; quá .06 là chớp quá 3 lần mỗi giây trên diện rộng (đo bằng qa.chop), đừng tăng."""
    t = g.t
    f = int(t * nhip)
    r = rand('nhịp quay', 97, 5)[f % 97]
    img = nen(g, 960, 540)
    if img is not None:
        a = pixels(img) @ np.array([.24, .60, .16], np.float32) / 255
        a = np.clip((a - .09) * 1.75, 0, 1) * (1 + nhay * (r[0] - .5) * 2 + .05 * wob(t, .7, 5.)) + .03
        grain_ = tile('hạt nitrat', 240, 135, .55)[(np.arange(135) + f * 37) % 135][:, (np.arange(240) + f * 83) % 240]
        a = a + .075 * (np.repeat(np.repeat(grain_, 4, 0), 4, 1) - .5)
        lo, hi = np.asarray(rgb(am[0]), np.float32), np.asarray(rgb(am[1]), np.float32)
        k = np.clip(a, 0, 1)
        out = np.empty((540, 960, 4), np.uint8)
        for q in range(3):
            out[..., 2 - q] = lo[q] + (hi[q] - lo[q]) * k
        out[..., 3] = 255
        film = skia.Image.fromarray(out, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        dx, dy = 5 * (r[1] - .5), 9 * (r[2] - .5) + (14 if r[4] > .96 else 0)
        g.c.drawImageRect(film, skia.Rect.MakeXYWH(-12 + dx, -14 + dy, W + 24, H + 28), LIN, skia.Paint(Alphaf=muc))
    cover(g, _nhiem_vien('câm') * muc, '#070402')
    for i in range(xuoc):                       # xước dọc trôi ngang chậm
        a, b, d, e = rand('xước dọc', 16, 4)[i]
        x = W * ((a + .013 * t * (b - .5) * 8) % 1.) + 9 * math.sin(t * 7 + i * 2)
        if rand(f'xước hiện{i}', 60, 1)[f // 3 % 60, 0] < .72:
            g.line([(x, -10), (x + 7 * (d - .5), H + 10)], 2 + 3 * e, '#fff6dc' if i % 3 else '#0a0604', .62 * muc)
    _bui_phim(g, 'bụi câm', 9, '#0a0604', .85 * muc)
    _bui_phim(g, 'bụi câm sáng', 6, '#fff6dc', .85 * muc)


@asset('HC-VFX-101', 'Phim gia đình thập niên 1950 rò sáng, lỗ kim', era='WW2', basis='phim 8 li gia đình sau chiến tranh: màu ngả vàng đỏ, sáng lọt mép cuộn, thấy lỗ kéo phim bên trái', tags=('do_hoa', 'anh_sang'), screen=True, at=(0, 0), dur=6., look='trung_tinh')
def home_movie(g, dur=6., ro=((.2, 1.5), (3.4, 4.7)), c=('#f2622a', '#ffe6b0'), lo=True, noi=2.45):
    """ro: các quãng giây sáng lọt vào phim. lo: hiện dải lỗ kéo phim bên trái. noi: giây chỗ nối phim giật một cái (None: không)."""
    t = g.t
    f = int(t * 18)
    r = rand('phim nhà', 89, 4)[f % 89]
    jump = 0. if noi is None else (t - noi)
    dy = 7 * (r[0] - .5) + (-150 * (1 - ease(jump / .22)) if 0 <= jump < .22 else 0)
    cover(g, np.full((9, 16), .20 + .04 * (r[1] - .5), np.float32), '#e59a4c', .35)      # màu phai ngả vàng
    x, y = grid(96, 54)
    warm = .10 * step(x, W * .5, W * 1.1)
    cover(g, warm, '#ff5e2a', .8)
    for i, (a, b) in enumerate(ro):             # rò sáng
        e = (t - a) / (b - a)
        if 0 < e < 1:
            k = math.sin(math.pi * e) ** .7 * (.82 + .30 * r[2])
            cx = lerp(W * 1.12, W * .52, e) if i % 2 == 0 else lerp(-60, W * .40, e)
            wv = 150 * np.sin(y * .0052 + t * 2.1 + i) + 60 * np.sin(y * .013 - t * 3)
            d = np.abs(x - cx - wv)
            wide = 330 + 180 * math.sin(e * 5)
            leak = np.exp(-(d / wide) ** 2)
            hot = np.exp(-(d / (wide * .40)) ** 2)
            col = np.asarray(rgb(c[0]), np.float32) * (1 - hot[..., None]) + np.asarray(rgb(c[1]), np.float32) * hot[..., None]
            g.c.drawImageRect(premul(np.clip(leak * .92 * k, 0, 1), col, .12), FULL, LIN, skia.Paint())
    if 0 <= jump < .10:
        g.c.drawRect(FULL, g.paint('#fff4d8', .8))
    cover(g, _nhiem_vien('nhà') * .72, '#2a0f06')
    if lo:                                      # dải phim đen và lỗ kéo
        g.c.drawRect(skia.Rect.MakeLTRB(0, 0, 118, H), g.paint('#130a07'))
        g.c.drawRect(skia.Rect.MakeLTRB(118, 0, 126, H), g.paint('#ff9a4d', .35))
        for i in range(-1, 3):
            yy = 270 + 540 * i + dy * 2
            p = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(26, yy - 74, 66, 148), 18, 18)
            g.c.drawRRect(p, g.paint('#fff2d6', .95))
            g.glow(59, yy, 170, '#ffcf8a', .55)
        for i in (0, 1, 2):                     # khung hình lệch nhau: mép tối trên dưới
            yy = 540 * i + dy * 2
            g.c.drawRect(skia.Rect.MakeLTRB(0, yy - 5, 118, yy + 5), g.paint('#3a2014'))
        g.c.drawRect(skia.Rect.MakeLTRB(118, 0, W, max(0., 20 + dy)), g.paint('#130a07'))
        g.c.drawRect(skia.Rect.MakeLTRB(118, H - 20 + min(20., dy), W, H), g.paint('#130a07'))
    for i in range(2):
        a, b = rand('xước nhà', 4, 2)[i]
        g.line([(W * (.2 + .7 * a) + 5 * math.sin(t * 9 + i), 0), (W * (.2 + .7 * a) + 9 * b, H)], 2.4, '#b9f0d0', .5)
    _bui_phim(g, 'bụi nhà', 6, '#fff6e0', .9)


@asset('HC-VFX-102', 'Màn hình, băng từ nhiễu quét', era='ALL', basis='băng từ và màn hình ống tia: dòng quét, dải lệch chạy dọc, màu nhòe ngang; giao diện hư cấu', tags=('do_hoa',), screen=True, at=(0, 0), dur=5., look='ww3_phong_day')
def tape_scan(g, dur=5., lech=1., mau='#a2d6d2', dai=((.4, 1.9), (2.6, 4.4)), chu_goc=('PHÁT', ''), cong=True):
    """lech: độ lệch ngang của băng hỏng. dai: các quãng giây có dải nhiễu chạy từ dưới lên. chu_goc: chữ góc trái trên và trái dưới."""
    t = g.t
    f = int(t * 24)
    img = nen(g, 640, 360)
    if img is not None:
        a = pixels(img)
        rows = np.arange(360)
        n = tile('lệch băng', 64, 360, 1.6)[:, f * 5 % 64]
        off = (n - .5) * 5 * lech
        band = np.zeros(360, np.float32)
        for i, (s, e) in enumerate(dai):
            u = (t - s) / (e - s)
            if 0 < u < 1:
                yc = lerp(400, -60, u)
                band += np.exp(-((rows - yc) / 26.) ** 2)
        off = off + band * lech * (34 + 30 * np.sin(rows * .5 + t * 30))
        ix = np.arange(640)[None]
        out = np.empty((360, 640, 4), np.float32)
        for q, d in ((0, 3), (1, 0), (2, -4)):  # ba màu lệch nhau
            xi = np.clip(ix + (off + d).astype(int)[:, None], 0, 639)
            out[..., 2 - q] = a[rows[:, None], xi, q]
        gray = out[..., :3].mean(-1, keepdims=True)
        tint = np.asarray(rgb(mau), np.float32)[::-1] / 255
        out[..., :3] = (gray + (out[..., :3] - gray) * .75) * (.86 + .74 * tint) - 6
        noise = np.random.default_rng(f).random((360, 160)).repeat(4, 1).astype(np.float32)
        hit = (band[:, None] * noise) > .50
        out[..., :3] = np.where(hit[..., None], 235., out[..., :3] + 26 * (noise[..., None] - .5))
        out[::2, :, :3] *= .76                  # dòng quét
        out[..., 3] = 255
        g.c.drawImageRect(skia.Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType), FULL, LIN, skia.Paint())
    roll = (t * 210) % (H + 500) - 300          # quầng sáng quét chậm
    g.c.drawRect(skia.Rect.MakeLTRB(0, roll, W, roll + 260), skia.Paint(Shader=linear((0, roll), (0, roll + 260), [(mau, 0), (mau, .17), (mau, 0)])))
    if cong:                                    # mặt ống cong: bốn góc bo đen
        p = skia.Path().addRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10))
        p.addPath(smooth_path([(26, 60), (110, 22), (W / 2, 10), (W - 110, 22), (W - 26, 60), (W - 12, H / 2), (W - 26, H - 60), (W - 110, H - 22), (W / 2, H - 10), (110, H - 22), (26, H - 60), (12, H / 2)], True))
        p.setFillType(skia.PathFillType.kEvenOdd)
        g.c.drawPath(p, g.paint('#020403'))
        g.beam([(240, 40), (760, 30), (520, 300), (150, 330)], '#ffffff', .07, 20)
    for i, s in enumerate(chu_goc):
        if s and (t % 1.) < .72:
            q, _ = chu(s, 64, 'Regular', 'left', 5)
            g.c.save()
            g.c.translate(120, 150 if i == 0 else H - 110)
            g.c.drawPath(q, g.paint('#eafff6', .95))
            g.c.restore()
            if i == 0:
                g.poly([(120 + _ + 36, 104), (120 + _ + 36, 150), (120 + _ + 76, 127)], '#eafff6', outline=False, shade_k=0)


@lru_cache(maxsize=2)
def _hoa_van(c, c2):
    """Vải bồi tranh: hoa văn hồi và hoa lặp, vẽ một lần."""
    def draw(p):
        p.c.drawRect(skia.Rect.MakeWH(160, 160), p.paint(c))
        for x, y in ((40, 40), (120, 120)):
            for i in range(6):
                a = i * TAU / 6
                p.ellipse(x + 17 * math.cos(a), y + 17 * math.sin(a), 11, 11, c2, outline=False, shade_k=0)
            p.ellipse(x, y, 8, 8, c, outline=False, shade_k=0)
        for x, y in ((120, 40), (40, 120)):
            p.line([(x - 26, y + 26), (x - 26, y - 26), (x + 26, y - 26), (x + 26, y + 14), (x - 12, y + 14), (x - 12, y - 10), (x + 10, y - 10)], 6, c2)
    return bake(160, 160, draw)


@asset('HC-VFX-103', 'Khung tranh lụa, giấy cổ ố viền', era='ALL', basis='tranh cuộn bồi lụa Đông Á nói chung: viền gấm, lụa dệt thưa, mép ố; hoa văn hình học tự vẽ', tags=('do_hoa',), screen=True, at=(0, 0), dur=6., look='trung_tinh')
def silk_mount(g, dur=6., vien=(150, 92), gam=('#5d3a2c', '#8a5f3f'), mo=(.0, 1.6), lua=.10, o=.62):
    """vien: bề dày viền gấm hai bên và trên dưới. mo: giây tranh cuộn mở từ giữa ra. Lụa và vết ố chỉ nhuốm mép, giữa khung giữ trong."""
    t = g.t
    k = ease((t - mo[0]) / max(.01, mo[1] - mo[0]))
    half = lerp(150, W / 2 - vien[0], k)
    L, R, T, B = W / 2 - half, W / 2 + half, vien[1], H - vien[1]
    x, y = grid(192, 108)
    d = np.minimum(np.minimum(x - L, R - x), np.minimum(y - T, B - y))
    n = tile('ố lụa', 192, 108, 1.7)
    stain = np.clip(1 - (d + 170 * (n - .5)) / 210, 0, 1) ** 1.3
    cover(g, stain * o, '#7a4d1e')
    ring = np.exp(-((d + 170 * (n - .5) - 96) / 15) ** 2)
    cover(g, ring * .42, '#4a2a0e')
    g.c.drawRect(skia.Rect.MakeLTRB(L, T, R, B), g.paint('#e8c98a', lua))
    g.c.drawRect(skia.Rect.MakeLTRB(L, T, R, B), grain(_soi_lua(), 0, 0, 2., 2., '#fff3d2', .20))
    gam_ = _hoa_van(*gam)
    m = skia.Matrix()
    m.setScale(.62, .62)
    p = skia.Path().addRect(FULL)
    p.addRect(skia.Rect.MakeLTRB(L, T, R, B))
    p.setFillType(skia.PathFillType.kEvenOdd)
    g.c.drawPath(p, skia.Paint(Shader=gam_.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, LIN, m)))
    g.c.drawPath(p, skia.Paint(Shader=linear((0, 0), (0, H), [('#000000', .30), ('#ffe2b0', .10), ('#000000', .36)])))
    g.c.drawRect(skia.Rect.MakeLTRB(L, T, R, B), g.stroke_paint('#24140c', 12))
    g.c.drawRect(skia.Rect.MakeLTRB(L - 13, T - 13, R + 13, B + 13), g.stroke_paint('#d9b061', 6))
    for s in (-1, 1):                           # hai trục cuộn đi theo mép tranh khi mở
        xx = (L if s < 0 else R) + s * 74
        g.path(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xx - 34, -30, xx + 34, H + 30), 24, 24)), '#7a2f22', width=7, shade_k=.2)
        g.line([(xx - 12, 0), (xx - 12, H)], 9, '#c98a5c', .55)
        for yy in (52, H - 52):
            g.rect(xx - 40, yy - 15, 80, 30, '#d9b061', width=6, r=7)


@lru_cache(maxsize=1)
def _soi_lua():
    a = np.zeros((96, 96), np.float32)
    r = np.random.default_rng(3)
    a += (r.random((96, 1)) ** 3) * .8
    a += (r.random((1, 96)) ** 3) * .8
    return alpha8(np.clip(a, 0, 1))


@asset('HC-VFX-104', 'Nhìn qua mắt ngấn lệ', era='ALL', basis='góc nhìn của người đang cố không khóc: nước dâng ở mi dưới làm cảnh nhòe và cong, chớp mắt thì trong lại', tags=('khong_khi',), screen=True, at=(0, 0), dur=7., look='ww1_van_phong')
def tear_eyes(g, dur=7., dang=(.3, 4.6), chop=(4.9, 5.5), day=.72, mi='#1c100c'):
    """dang: giây nước mắt dâng từ mi dưới. chop: giây chớp mắt, sau đó nước tràn đi và cảnh trong lại. day: phần khung nước phủ khi đầy nhất."""
    t = g.t
    k = ease((t - dang[0]) / (dang[1] - dang[0]))
    shut = math.sin(math.pi * clamp((t - chop[0]) / (chop[1] - chop[0]))) if chop else 0.
    if chop and t > sum(chop) / 2:
        k = .16
    img = nen(g, 320, 180)
    if img is not None and k > 0:
        a = pixels(soft(img, 2.2 + 3.4 * k))
        yy, xx = np.mgrid[0:180, 0:320].astype(np.float32)
        lv = 180 * (1 - day * k) + 7 * np.sin(xx * .035 + t * 1.4) + 5 * np.sin(xx * .011 - t * .9)      # mép nước
        depth = yy - lv
        sx = 9 * k * np.sin(yy * .085 + t * 1.7 + xx * .02) + 5 * k * np.sin(xx * .06 - t * 1.1)
        sy = 15 * k * np.exp(-np.clip(depth, 0, 99) / 26) + 6 * k * np.sin(xx * .045 + t * 1.3)
        xi, yi = np.clip(xx + sx, 0, 319).astype(int), np.clip(yy - sy, 0, 179).astype(int)
        w = a[yi, xi]
        rim = np.exp(-((depth - 3.5) / 3.2) ** 2)
        w = w * np.array([.98, 1.08, 1.16], np.float32) + 14 + 110 * rim[..., None] + 26 * np.clip(np.sin(xx * .07 + yy * .05 + t * 2), 0, 1)[..., None] ** 6
        al = step(depth, -2.5, 7) * min(1., k * 5)
        out = np.empty((180, 320, 4), np.float32)
        out[..., :3] = np.clip(w, 0, 255)[..., ::-1] * al[..., None]
        out[..., 3] = al * 255
        g.c.drawImageRect(skia.Image.fromarray(out.astype(np.uint8), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType), FULL, LIN, skia.Paint())
        for i, (u, v, d, e) in enumerate(rand('lóa lệ', 13, 4)):       # đốm sáng nhòe trong nước
            y = H * (1 - day * k * (.12 + .74 * v)) + 9 * math.sin(t * 1.2 + i)
            r = (26 + 62 * d) * (.5 + .5 * k)
            g.c.drawOval(skia.Rect.MakeLTRB(W * u - r, y - r * .8, W * u + r, y + r * .8), g.paint('#fff4d6', .26 * k * (.7 + .3 * math.sin(t * 2 + e * 9))))
            g.c.drawOval(skia.Rect.MakeLTRB(W * u - r, y - r * .8, W * u + r, y + r * .8), g.stroke_paint('#ffffff', 3, .40 * k))
    up, dn = lerp(30, 560, shut), lerp(H - 26, 575, shut)         # hai mi mắt và hàng mi
    for s, y, bow in ((1, up, 300), (-1, dn, -210)):
        base = -300 if s > 0 else H + 300
        edge = [(W * q, y + bow * (2 * q - 1) ** 4 * (1 - shut)) for q in np.linspace(-.05, 1.05, 12)]
        p = smooth_path(edge)
        p.lineTo(W + 200, base)
        p.lineTo(-200, base)
        p.close()
        g.c.drawPath(p, g.paint(mi, 1., 10))
        for i in range(30 if s > 0 else 20):
            q = (i + .5) / (30 if s > 0 else 20)
            x0, y0 = W * q, y + bow * (2 * q - 1) ** 4 * (1 - shut)
            ln = (92 if s > 0 else 50) * (1 + .3 * math.sin(i * 2.7))
            g.curve([(x0, y0 - 8 * s), (x0 + 24 * (q - .5) * 2, y0 + s * ln * .55), (x0 + 74 * (q - .5) * 2, y0 + s * ln)], 9 if s > 0 else 6, mi, .85)
    if chop and t > chop[1] - .2:               # giọt lăn xuống sau cái chớp
        e = (t - chop[1] + .2) / 1.5
        if e < 1:
            x, y = W * .67 + 12 * math.sin(e * 5), lerp(H * .52, H + 120, e * e)
            p = smooth_path([(x, y - 96), (x + 30, y - 18), (x + 37, y + 20), (x, y + 50), (x - 37, y + 20), (x - 30, y - 18)], True)
            g.c.drawPath(p, g.paint('#eaf6ff', .55))
            g.c.drawPath(p, g.stroke_paint('#ffffff', 4, .9))
            g.ellipse(x - 13, y + 6, 8, 13, '#ffffff', outline=False, shade_k=0)


# ================================================================ chuyển cảnh
@asset('HC-VFX-105', 'Chuyển: trang sổ lật', era='ALL', basis='cảnh cũ nằm trên trang sổ, máy lùi ra thấy quyển sổ, trang lật qua gáy trái, cảnh mới ở trang sau', tags=('transition',), dur=2.)
def tr_page(g, a, b, u, giay='#eadfc4', bia='#6d3227', ban='#241811', n=64):
    if ends(g, a, b, u):
        return
    k = ease(min(u, 1 - u) / .24)
    s = 1 - .22 * k                             # máy lùi: khung hình thành trang phải của quyển sổ mở
    g.c.drawRect(FULL, g.paint(ban))
    for i in range(7):                          # thớ mặt bàn
        g.line([(-10, 80 + 160 * i), (W + 10, 60 + 160 * i)], 5, shade(ban, .30), .6)
    g.c.save()
    g.c.translate(W * .165 * k, H * .11 * k)
    g.c.scale(s, s)
    g.c.drawRect(skia.Rect.MakeLTRB(-W - 60, -34, W + 60, H + 58), g.paint('#000000', .55, 22))
    g.rect(-W - 44, -44, 2 * W + 88, H + 88, bia, width=10, r=18, shade_k=.1)

    def to_giay(l, r):                          # trang giấy kẻ dòng
        g.c.drawRect(skia.Rect.MakeLTRB(l, 0, r, H), g.paint(giay))
        for j in range(1, 14):
            g.c.drawRect(skia.Rect.MakeLTRB(l, H * j / 14, r, H * j / 14 + 4), g.paint('#8aa0b4', .55))
    for j in (3, 2, 1):                         # chồng trang lộ mép dưới
        g.c.drawRect(skia.Rect.MakeLTRB(-W - 5 * j, 5 * j, W + 5 * j, H + 7 * j), g.paint(shade(giay, -.10 * j)))
    to_giay(-W, 0)
    g.c.drawImage(b, 0, 0, LIN)
    far, x, z, pts = 2300., 0., 0., [(0., 0., 1., 0.)]
    v = clamp((u - .10) / .80)
    for i in range(n):                          # mép ngoài nhấc trước, gáy theo sau: trang cong
        q = (i + .5) / n
        ph = math.pi * ease(clamp(v * 1.45 - .45 * (1 - q)))
        x, z = x + W / n * math.cos(ph), z + W / n * math.sin(ph)
        pts.append((x, z, far / (far - min(z, 1500.) * .62), ph))
    q = [(W * .30 + (px - W * .30) * p, p, ph, pz) for px, pz, p, ph in pts]
    q[0] = (0., 1., 0., 0.)
    tip = max(t[0] for t in q)
    dark = .72 * math.sin(math.pi * v) ** .7

    def gay(trai, phai):                        # rãnh gáy sổ
        if trai * k > .003:
            g.c.drawRect(skia.Rect.MakeLTRB(-110, 0, 0, H), skia.Paint(Shader=linear((-110, 0), (0, 0), [('#1a1008', 0), ('#1a1008', .55 * k * trai)])))
        if phai * k > .003:
            g.c.drawRect(skia.Rect.MakeLTRB(0, 0, 70, H), skia.Paint(Shader=linear((0, 0), (70, 0), [('#1a1008', .45 * k * phai), ('#1a1008', 0)])))
    gay(1, 1)
    if dark > .01:                  # bóng trang đang lật đổ lên trang mới
        g.c.drawRect(FULL, skia.Paint(Shader=linear((0, 0), (min(W * 1.2, max(0., tip) + 420), 0), [('#120c06', dark), ('#120c06', dark * .85), ('#120c06', 0)], [0, .62, 1])))
    for i in sorted(range(n), key=lambda i: q[i + 1][3]):
        (x0, p0, _, _), (x1, p1, ph, _) = q[i], q[i + 1]
        if abs(x1 - x0) < .05:
            continue
        p = (p0 + p1) / 2
        top, hh = H / 2 - H / 2 * p, H * p
        if x1 > x0:
            g.c.drawImageRect(a, skia.Rect.MakeXYWH(i * W / n, 0, W / n, H), skia.Rect.MakeLTRB(x0, top, x1 + .6, top + hh), LIN, skia.Paint(), skia.Canvas.SrcRectConstraint.kFast_SrcRectConstraint)
            sh = .50 * math.sin(ph) ** 1.5
            if sh > .003:
                g.c.drawRect(skia.Rect.MakeLTRB(x0, top, x1 + .6, top + hh), g.paint('#1a1008', sh))
        else:                                   # mặt sau trang
            g.c.drawRect(skia.Rect.MakeLTRB(x1 - .6, top, x0, top + hh), g.paint(mix(giay, '#6e5a3c', .42 * max(0., math.sin(ph)) ** .8)))
            for j in range(1, 14):
                yy = top + hh * j / 14
                g.c.drawRect(skia.Rect.MakeLTRB(x1 - .6, yy, x0, yy + 4 * p), g.paint('#8aa0b4', .55))
    gay(ease((v - .84) / .16), 1 - ease((v - .22) / .16))        # chỉ phủ lên phần trang đang nằm phẳng
    g.c.restore()


@lru_cache(maxsize=4)
def _vai_rem(c):
    """Một dải nếp vải: ngang là các nếp, dọc là một điểm; kèm nhịp sáng tối."""
    x = np.arange(2400, dtype=np.float32)
    v = .5 + .5 * np.sin(x * .052 + 1.6 * np.sin(x * .011) + .8 * np.sin(x * .023))
    v = .30 + .82 * v ** 1.35 + .10 * np.sin(x * .16) * v
    col = np.asarray(rgb(c), np.float32)[None, None] * v[None, :, None]
    return opaque(np.repeat(np.clip(col, 0, 255), 4, 0))


@asset('HC-VFX-106', 'Chuyển: rèm kéo ngang khung', era='ALL', basis='rèm vải trong nhà, che rồi mở: phía sau đã là chỗ khác', tags=('transition',), dur=2.)
def tr_curtain(g, a, b, u, c='#8e3f34', vien='#d9b26a'):
    if ends(g, a, b, u):
        return
    first = u < .5
    put(g, a if first else b)
    x0 = lerp(W + 70, -90, ease(u / .46)) if first else -120.
    x1 = W + 120. if u < .52 else lerp(W + 120, -90, ease((u - .52) / .48))
    if x1 - x0 < 2:
        return
    v = 9 * math.sin(u * 30)

    def mep(x, k):                              # mép rèm đu đưa, chân rèm trễ hơn đầu
        return [(x + k * (46 * math.sin(math.pi * y / H * .9) + 16 * math.sin(y * .006 + u * 22)), y) for y in range(-60, H + 121, 90)]
    p = line_path(mep(x0, 1.) + mep(x1, 1.)[::-1])
    g.c.save()
    g.c.translate(26, 0)
    g.c.drawPath(p, g.paint('#000000', .40, 22))
    g.c.restore()
    g.c.save()
    g.c.clipPath(p, skia.ClipOp.kIntersect, True)
    slide = x0 if first else x1 - W - 210       # nếp vải đi theo rèm
    g.c.drawImageRect(_vai_rem(c), skia.Rect.MakeXYWH(slide - 60, -10, 2400, H + 20), LIN, skia.Paint())
    g.c.drawRect(FULL, skia.Paint(Shader=linear((0, 0), (0, H), [('#000000', .42), ('#000000', .0), ('#000000', .30)], [0, .3, 1])))
    for y, w_ in ((H - 118, 30), (H - 70, 12)):  # viền chân rèm
        g.c.drawPath(smooth_path([(x, y + 13 * math.sin(x * .02 + u * 9) + v) for x in range(-100, W + 101, 50)]), g.stroke_paint(vien, w_, .95))
    for i in range(-2, 24):                     # khoen treo
        x = (slide + 95 * i)
        g.c.drawOval(skia.Rect.MakeLTRB(x - 21, -8, x + 21, 56), g.stroke_paint(vien, 9))
    g.c.restore()
    for x, k in ((x0, first), (x1, not first)):
        if k and -100 < x < W + 100:
            g.c.drawPath(line_path(mep(x, 1.), False), g.stroke_paint('#23100c', 9))


def _que_diem(g, x, y, lua, than, t, tay='#c99770', ao='#3b4652'):
    """Tay cầm que diêm, đầu diêm ở (x, y). lua: cỡ ngọn 0..1; than: đầu còn đỏ 0..1."""
    g.path(smooth_path([(x + 210, y + 430), (x + 330, y + 330), (x + 900, y + 620), (x + 800, y + 900), (x + 420, y + 720)], True), ao, width=8, shade_k=.2)
    g.limb([(x + 300, y + 440), (x + 205, y + 330), (x + 118, y + 262)], 96, 58, tay)
    g.line([(x + 176, y + 318), (x, y)], 24, '#2a1a10')
    g.line([(x + 176, y + 318), (x, y)], 16, '#d8b27a')
    g.line([(x + 40, y + 72), (x, y)], 17, '#2a1a12')
    g.limb([(x + 330, y + 520), (x + 215, y + 420), (x + 142, y + 330)], 88, 54, shade(tay, .06))
    g.ellipse(x, y, 17, 21, mix('#2a1712', '#ff6a2a', than), width=4, shade_k=0)
    if than > .02:
        g.glow(x, y, 120, '#ff7a35', .8 * than)
    if lua > .02:
        h = 250 * lua * (1 + .06 * math.sin(t * 31))
        s = .10 * math.sin(t * 19)
        g.glow(x, y - h * .4, 520 * lua, '#ffb35a', .75)
        for z, c in ((1., '#ff8a2a'), (.68, '#ffcf5c'), (.36, '#fff6d8')):
            w = 60 * lua * z
            g.path(smooth_path([(x - w * .5, y + 14), (x - w, y - h * z * .26), (x - w * .35 + s * h * .4, y - h * z * .66), (x + s * h, y - h * z), (x + w * .45 + s * h * .4, y - h * z * .60), (x + w, y - h * z * .24), (x + w * .5, y + 14)], True), c, outline=False, shade_k=0)


@asset('HC-VFX-107', 'Chuyển: que diêm tắt, tối, rồi một đốm sáng mở', era='ALL', basis='diêm quẹt có từ thế kỷ 19; với phim cổ hơn thì dùng tham số để thành mồi lửa', tags=('transition', 'lua'), dur=2.6)
def tr_match(g, a, b, u, x=1040, y=560, toi='#040307', tay='#c99770', ao='#3b4652'):
    if ends(g, a, b, u):
        return
    first = u < .50
    put(g, a if first else b)
    t = u * 2.6
    if first:                                   # quầng sáng thu về đầu diêm rồi tắt
        k = clamp(u / .34)
        r = lerp(3000, 420, ease(k) ** .55) * (1 + .03 * math.sin(t * 27) * k)
        if u > .34:
            r *= 1 - ease((u - .34) / .07)
        rise = ease(u / .16)
        lua, than = ease(u / .12) * (1 - ease((u - .34) / .06)), 1 - ease((u - .40) / .09)
    else:                                       # diêm mới bùng lên, sáng tỏa ra cả khung
        k = clamp((u - .56) / .42)
        r = lerp(60, 3000, ease(k) ** 1.5) * (1 + .03 * math.sin(t * 27) * (1 - k)) if u > .56 else 0.
        rise = 1 - ease((u - .80) / .18)
        lua, than = spring(u - .56, .06, 40, 60) * (1 if u > .56 else 0), clamp((u - .53) / .03)
    if r < 8:
        g.c.drawRect(FULL, g.paint(toi))
    elif r < 2990:
        kk = clamp((3000 - r) / 900)
        g.c.drawRect(FULL, skia.Paint(Shader=radial(x, y, r, [(toi, 0), (toi, .30 * kk), (toi, .985 * kk)], [0, .55, 1])))
    if rise > .001:
        yy = y + 1000 * (1 - rise)
        _que_diem(g, x, yy, max(0., lua), than, t, tay if lua > .1 else shade(tay, -.72), ao if lua > .1 else shade(ao, -.72))
        if .36 < u < .60:                       # sợi khói sau khi tắt
            e = (u - .36) / .24
            pts = [(x + 46 * v * math.sin(v * 8 - t * 5), yy - 20 - 430 * v * min(1, e * 2)) for v in np.linspace(0, 1, 18)]
            for w_, al in ((26, .10), (11, .26), (5, .45)):
                g.c.drawPath(smooth_path(pts), g.stroke_paint('#b9b4c2', w_, al * math.sin(math.pi * e), 3))


@asset('HC-VFX-108', 'Chuyển: sóng biển tràn rồi rút', era='ALL', basis='sóng lên bãi, rút xuống để lại cảnh khác', tags=('transition',), dur=2.4)
def tr_wave(g, a, b, u, c=('#1f6f80', '#0f3f55'), bot='#f3fbfa'):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    k = ease(u / .47) if u < .5 else 1 - ease((u - .53) / .47)
    top = lerp(H + 260, -330, k)

    def y_at(x, d, amp=1.):
        return top + d + amp * (92 * math.sin(x * .0033 + u * 5) + 40 * math.sin(x * .0081 - u * 9) + 15 * math.sin(x * .021 + u * 14)) + .16 * (x - W / 2) * lerp(1, -.6, ease((u - .40) / .20))
    xs = range(-60, W + 61, 60)
    for d, cc, al in ((-46, mix(c[0], bot, .55), .55), (0, c[0], 1.)):
        p = smooth_path([(x, y_at(x, d)) for x in xs])
        p.lineTo(W + 80, max(H + 60, top + 700))
        p.lineTo(-80, max(H + 60, top + 700))
        p.close()
        g.c.drawPath(p, skia.Paint(AntiAlias=True, Alphaf=al, Shader=linear((0, top), (0, top + 1500), [(cc, 1), (c[1], 1)])))
    for i in range(1, 13):                      # nếp sóng bên trong
        dy = 130 * i + 30 * math.sin(i * 2)
        if top + dy - 160 > H:
            break
        g.c.drawPath(smooth_path([(x, y_at(x, dy, .8) + 26 * math.sin(x * .006 + i * 2 + u * 8)) for x in xs]), g.stroke_paint(mix(c[0], bot, .55), max(5., 15 - 1.4 * i), .50))
        for j in range(5):
            x = (rand('bọt trong', 40, 2)[(i * 5 + j) % 40, 0] * (W + 200) + 160 * u * (1 if i % 2 else -1)) - 100
            y = y_at(x, dy, .8) + 40
            g.c.drawPath(smooth_path([(x - 90, y), (x - 30, y - 14), (x + 40, y + 8), (x + 110, y - 4)]), g.stroke_paint(bot, 8, .55))
    for w_, d, al in ((74, 16, .55), (46, 2, 1.)):          # viền bọt
        g.c.drawPath(smooth_path([(x, y_at(x, d) + 9 * math.sin(x * .05 + u * 30)) for x in range(-60, W + 61, 30)]), g.stroke_paint(bot, w_, al))
    q = rand('bọt sóng', 150, 4)
    x = q[:, 0] * (W + 120) - 60
    y = np.array([y_at(v, 0) for v in x])
    up = (1 if u < .5 else .35) * 130 * q[:, 1] ** 2
    motes(g, x, y - 24 - up + 60 * (q[:, 3] < .3), 6 + 20 * q[:, 2], .96, bot, levels=1, sizes=4)
    motes(g, x + 7, y - 4 + 50 * q[:, 1], 5 + 9 * q[:, 2], .85, mix(c[0], bot, .35), levels=1, sizes=2)


@lru_cache(maxsize=2)
def _nen_cat(c):
    """Mặt cát có gợn gió, cỡ nhỏ."""
    y, x = np.mgrid[0:270, 0:480].astype(np.float32)
    n = tile('cát', 480, 270, 2.2)
    v = .5 + .5 * np.sin(y * .30 + 9 * n + .012 * x)
    sp = tile('hạt cát', 480, 270, .4)
    return np.asarray(rgb(c), np.float32)[None, None] * (.80 + .22 * v + .12 * (sp - .5) + .14 * (n - .5))[..., None]


@asset('HC-VFX-109', 'Chuyển: cát nuốt khung', era='ALL', basis='cát sa mạc đổ xuống lấp kín, rồi gió thổi bay đi lộ cảnh mới', tags=('transition',), dur=2.4)
def tr_sand(g, a, b, u, c='#d8aa62'):
    if ends(g, a, b, u):
        return
    y, x = np.mgrid[0:270, 0:480].astype(np.float32)
    x, y = x / 479, y / 269
    d = x - (.34 + .34 * y + .10 * np.sin(y * 5.2 + .4) + .012 * np.sin(y * 23))          # sống đụn uốn chữ S: bên trái nắng, bên phải khuất
    dune = step(d, -.002, .012) * (.42 + .58 * np.exp(-np.clip(d, 0, 1) / .30))
    base = _nen_cat(c) * (1.06 - .62 * dune)[..., None] * np.stack([np.ones_like(dune), 1 - .06 * dune, 1 + .10 * dune], -1)
    if u < .5:                                  # đống cát dâng, đỉnh nằm dưới các dòng cát đổ
        put(g, a)
        k = clamp(u / .46)
        s = k ** 1.25
        cols = ((.24, .0, 1.), (.70, .10, 1.1), (.47, .26, .9))
        hgt = np.zeros(480, np.float32)
        for cx, t0, z in cols:
            e = clamp((k - t0) / (1 - t0))
            hgt = np.maximum(hgt, e ** 1.1 * (1.75 * z - .95 * np.abs(x[0] - cx) * (1.6 - e)) + .015 * np.sin(x[0] * 40))
        edge = 1 - hgt
        al = step(y - edge[None], -.004, .006)
        lit = np.exp(-np.clip(y - edge[None], 0, 1) / .035)
        cover(g, al, np.clip(base * (1 + .30 * lit[..., None]), 0, 255))
        for i, (cx, t0, z) in enumerate(cols):
            e = clamp((k - t0 * .8) / .06) * (1 - clamp((k - .90) / .08))
            if e <= 0:
                continue
            xx, yb = W * cx, H * float(edge[int(cx * 479)])
            if yb > 0:
                w_ = 58 * z * e
                p = smooth_path([(xx - w_ * .5, -20), (xx - w_ * .62, yb * .5), (xx - w_ * 1.1, yb + 20), (xx + w_ * 1.1, yb + 20), (xx + w_ * .62, yb * .5), (xx + w_ * .5, -20)], True)
                g.c.drawPath(p, g.paint(shade(c, .10)))
                g.c.drawPath(p, g.stroke_paint(shade(c, -.35), 4, .5))
                q = rand(f'dòng cát{i}', 70, 3)
                yy = (q[:, 0] + u * 9) % 1. * yb
                motes(g, xx + (q[:, 1] - .5) * w_ * (1.6 + 1.5 * yy / max(1., yb)), yy, 4 + 5 * q[:, 2], .95, shade(c, .4), levels=1, sizes=2)
                sprite(g, puff('bụi cát đổ', shade(c, -.05), shade(c, .45), 120, .7), xx, yb - 10, 210 * z, .75 * e, 60 * u, .6)
    else:                                       # gió từ trái thổi từng lớp cát đi
        put(g, b)
        k = clamp((u - .53) / .46)
        n = tile('gió cát', 480, 270, 1.7, 3.2)
        f = x * .72 + (n - .5) * .62 + .16 * np.sin(y * 5 + 1)
        d = f - lerp(-.45, 1.32, ease(k) * .3 + k * .7)
        al = step(d, 0, .035)
        rim = np.exp(-np.clip(d, 0, 1) / .05)
        cover(g, al, np.clip(base * (1 - .28 * rim[..., None] + .10 * ease((u - .5) / .06)), 0, 255))
        q = rand('cát bay', 420, 5)             # hạt bị cuốn thành vệt dài
        e = np.clip((k * 1.5 - q[:, 0] * .95) / .5, 0, 1)
        xx = W * (q[:, 0] * 1.05 - .05) + 1500 * e ** 1.3
        yy = H * q[:, 1] + 90 * np.sin(e * 5 + q[:, 2] * TAU) * e - 60 * e
        on = (e > .01) & (e < .98)
        for z, w_ in ((0, 5), (1, 9)):
            i = on & ((q[:, 3] > .6) == bool(z))
            ln = (26 + 110 * e[i]) * (1 - .4 * (1 - z))
            strokes(g, xx[i] - ln, yy[i] + 8 * np.cos(e[i] * 5), xx[i], yy[i], w_, .85 * (1 - ease((u - .9) / .1)), shade(c, .18 if z else -.1))


@lru_cache(maxsize=8)
def _cay_lua(i):
    """Một khóm lúa chín: lá dài và bông trĩu."""
    def draw(p):
        q = rand(f'khóm{i}', 24, 5)
        for a, b, d, e, f in q[:9]:             # lá
            x = 230 + 70 * (a - .5)
            lean = 330 * (b - .5)
            c = mix('#7f8f35', '#c9b04a', d)
            tip = (x + lean, 260 + 330 * e)
            pts = [(x - 13, 1500), (x - 11 + lean * .25, 900), (tip[0], tip[1]), (x + 16 + lean * .30, 930), (x + 14, 1500)]
            p.path(smooth_path(pts, True), c, width=5, shade_k=0)
        for a, b, d, e, f in q[9:15]:           # thân và bông
            x = 230 + 130 * (a - .5)
            s = 1 if b > .5 else -1
            top = 170 + 200 * d
            stem = [(x, 1500), (x + 16 * s, 900), (x + 30 * s, top + 160), (x + 62 * s, top), (x + 120 * s, top + 26), (x + 158 * s, top + 130)]
            p.curve(stem, 11, '#5e5a22')
            p.curve(stem, 7, '#a99a3c')
            m = skia.PathMeasure(smooth_path(stem[2:]), False)
            for j in range(17):
                pos, tan = m.getPosTan(m.getLength() * (.16 + .84 * j / 16))
                ang = math.degrees(math.atan2(tan.y(), tan.x()))
                for z in (-1, 1):
                    with p.at(pos.x(), pos.y(), rot=ang + 34 * z):
                        p.c.drawOval(skia.Rect.MakeLTRB(-2, -8, 33, 8), p.paint('#5c4214'))
                        p.c.drawOval(skia.Rect.MakeLTRB(1, -5.5, 30, 5.5), p.paint(('#e0aa38', '#f1c659')[j % 2]))
    return bake(460, 1500, draw, .5)


@asset('HC-VFX-110', 'Chuyển: lúa phủ kín khung', era='ALL', basis='đi giữa ruộng lúa chín: bông lúa khép trước mặt rồi rẽ ra', tags=('transition',), dur=2.2)
def tr_rice(g, a, b, u, n=30):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    fill = ease((u - .34) / .10) if u < .5 else 1 - ease((u - .58) / .10)
    if fill > 0:
        g.c.drawRect(FULL, skia.Paint(Alphaf=fill, Shader=linear((0, 0), (0, H), [('#a57f2c', 1), ('#574f1c', 1), ('#23240d', 1)])))
    q, out = rand('luống lúa', n, 4), []
    for i in range(n):
        r, col = divmod(i, 10)                  # ba hàng, hàng sau trước
        r += 1
        x = W * (col + .5 + .5 * (r % 2) - .25) / 10 + 60 * (q[i, 0] - .5)
        side = -1 if x < W / 2 else 1
        far = abs(x - W / 2) / (W / 2)
        if u < .5:                              # hai bên khép vào giữa
            k = ease((u - .01 - .13 * (1 - far) - .015 * r) / .27)
            ang, dx, dy = side * 42 * (1 - k), side * 520 * (1 - k), 1250 * (1 - k)
        else:                                   # rẽ từ giữa ra
            k = ease((u - .58 - .11 * far - .015 * (3 - r)) / .30)
            ang, dx, dy = side * 48 * k, side * 640 * k, 1150 * k * k
        if (u < .5 and k <= 0) or (u >= .5 and k >= 1):
            continue
        z = .86 + .16 * r + .10 * q[i, 1]
        out.append((x + dx, H + 150 + 90 * r - 240 * (3 - r) * .55 + dy, ang + 5 * math.sin(u * 13 + i) + 7 * (q[i, 2] - .5), -1 if q[i, 3] > .5 else 1, z, i % 8))
    with veil(g, 0, 0, W, H, .5) as p:          # tiền cảnh sát ống kính: vẽ nửa cỡ rồi phóng lên cho nhanh
        for x, y, ang, s, z, i in out:
            p.c.save()
            p.c.translate(x, y)
            p.c.rotate(ang)
            p.c.scale(s, 1)
            p.c.drawImageRect(_cay_lua(i), skia.Rect.MakeXYWH(-230 * z, -1230 * z, 460 * z, 1500 * z), LIN, skia.Paint())
            p.c.restore()
        p.c.drawRect(FULL, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=linear((0, H * .26), (0, H * .90), [('#10160a', 0), ('#10160a', .86)])))      # gốc lúa khuất sáng


LAU = [(1700, 330), (250, 400), (1690, 560), (240, 690), (1690, 830), (240, 940), (1700, 1010)]


@asset('HC-VFX-111', 'Chuyển: kính mờ hơi thở, ngón tay lau', era='ALL', basis='hà hơi lên kính lạnh rồi lấy tay lau: bên kia đã là nơi khác', tags=('transition',), dur=2.6)
def tr_breath(g, a, b, u, suong='#6d8698', tay='#d3a27c', ao='#4a5866', go='#2b1d16'):
    if ends(g, a, b, u):
        return
    first = u < .46
    put(g, a if first else b)
    src = a if u < .40 else b
    small = src.resize(96, 54, K.MIP)
    base = pixels(soft(small, 3.)) * .34 + np.asarray(rgb(suong), np.float32) * .60
    if .36 < u < .46:                           # đổi nền sau lớp mờ đặc
        k = (u - .36) / .10
        base = (pixels(soft(a.resize(96, 54, K.MIP), 3.)) * (1 - k) + pixels(soft(b.resize(96, 54, K.MIP), 3.)) * k) * .34 + np.asarray(rgb(suong), np.float32) * .60
    fog = opaque(base).resize(480, 270, LIN).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)
    x, y = grid(480, 270)
    n = tile('hơi kính', 480, 270, 1.8)
    if first:                                   # ba hơi thở loang ra
        al = np.zeros((270, 480), np.float32)
        for cx, cy, t0, R0 in ((1000, 560, .0, 1.), (520, 420, .10, .95), (1480, 660, .17, 1.05)):
            e = clamp((u - t0) / .23)
            r = 1500 * R0 * ease(e) ** .8
            if e > 0:
                al = np.maximum(al, (1 - step(np.hypot(x - cx, (y - cy) * 1.2) + 260 * (n - .5), r * .55, r + 1)) * min(1., e * 1.9))
        al = np.maximum(al, ease((u - .34) / .10))
    else:
        al = np.ones((270, 480), np.float32)
    tip = None
    if u > .49:                                 # ngón tay lau ngoằn ngoèo, vệt rộng dần
        k = clamp((u - .49) / .47)
        path, tip = net_dan(smooth_path(LAU), k)
        w_ = 200 + 40 * k
        m = mask_of(W, H, lambda p: p.c.drawPath(path, p.stroke_paint('#ffffff', w_, 1., 9)), 480, 270)
        al = al * (1 - np.clip(m * 1.04, 0, 1)) * (1 - ease((u - .92) / .075))
    cover(g, al, fog)
    if u > .30:                                 # giọt nước tụ chảy từ mép vệt lau
        q = rand('giọt kính', 26, 4)
        for i, (p, r, d, e) in enumerate(q):
            f = (u - .30 - .50 * p) / .35
            if 0 < f < 1:
                xx, y0 = W * r, H * (.05 + .75 * d)
                yy = y0 + (120 + 420 * e) * f
                al_ = min(1, f * 6) * min(1, (1 - f) * 4) * (1 - ease((u - .86) / .10))
                g.line([(xx, y0), (xx, yy)], 9, '#8fa7b2', .40 * al_)
                g.ellipse(xx, yy, 11, 16, '#f4fbfd', width=3, shade_k=0, alpha=.9 * al_)
    fr = ease(min(u / .16, (1 - u) / .10))       # khung cửa kính hiện lên khi mắt chuyển về mặt kính
    if fr > 0:
        o = 150 * (1 - fr)
        bars = [(-20, -20 - o, W + 20, 92 - o), (-20, H - 78 + o, W + 20, H + 20 + o), (-20 - o, -20, 104 - o, H + 20), (W - 104 + o, -20, W + 20 + o, H + 20)]
        for l, t_, r, b_ in bars + [(104, 232, W - 104, 274)] + [(W * j / 4 - 17, 92, W * j / 4 + 17, 232) for j in (1, 2, 3)]:
            g.c.drawRect(skia.Rect.MakeLTRB(l, t_, r, b_), g.paint(go, fr))
            if r - l > b_ - t_:
                g.c.drawRect(skia.Rect.MakeLTRB(l, b_ - 9, r, b_), g.paint(shade(go, .32), .8 * fr))
            else:
                g.c.drawRect(skia.Rect.MakeLTRB(r - 9, t_, r, b_), g.paint(shade(go, .32), .8 * fr))
    if tip is not None and .49 < u < .97:       # bàn tay
        x0, y0 = tip.x(), tip.y()
        g.path(smooth_path([(x0 + 230, y0 + 320), (x0 + 400, y0 + 270), (x0 + 1900, y0 + 1700), (x0 + 1640, y0 + 1840)], True), ao, width=9, shade_k=.2)
        for i, (dx, dy) in enumerate(((150, 60), (104, 24), (50, 6), (-14, 0))):
            g.limb([(x0 + 290 - 18 * i, y0 + 300 - 10 * i), (x0 + 150 + dx * .6, y0 + 170 + dy * .5), (x0 + dx, y0 + dy + 30)], 84, 62, shade(tay, .03 * i))
        g.path(smooth_path([(x0 + 130, y0 + 200), (x0 + 300, y0 + 150), (x0 + 420, y0 + 300), (x0 + 330, y0 + 420), (x0 + 180, y0 + 360)], True), tay, width=8, shade_k=.12)


@lru_cache(maxsize=2)
def _toa_tau(c):
    """Hai toa tàu nối nhau, vẽ một lần ở nửa cỡ rồi nhòe ngang cỡ một khung hình chạy.
    Cửa sổ là dải đèn vàng mờ, cột cửa mảnh, cửa lên xuống không có kính: mỗi toa qua chỉ là một lượt sáng, không chớp theo từng ô."""
    LW, kinh, bong = 4300, '#c3a066', '#a48655'

    def draw(p):
        p.c.drawRect(skia.Rect.MakeWH(LW, H), p.paint('#0b0c0f'))
        for i in range(2):
            x = 40 + 2150 * i
            p.rect(x, 40, 2060, 860, c, width=12, r=34, shade_k=.10)
            p.rect(x, 40, 2060, 92, shade(c, -.45), width=10, r=30)
            p.rect(x, 690, 2060, 26, '#d8b567', width=6)
            for j in range(26):
                p.ellipse(x + 40 + 79 * j, 860, 8, 8, shade(c, .35), outline=False, shade_k=0)
            cua = x + 1790 if i == 0 else x + 40                    # cửa lên xuống ở chỗ hai toa nối nhau
            p.rect(cua, 170, 230, 730, shade(c, -.22), width=9, r=14)
            p.rect(cua + 40, 226, 150, 250, shade(c, -.40), width=8, r=12, shade_k=0)
            p.line([(cua + 198, 540), (cua + 198, 640)], 14, '#d8b567')
            x0 = x + (70 if i == 0 else 330)
            p.rect(x0, 206, 1660, 350, kinh, width=12, r=22, shade_k=0)
            p.c.drawRect(skia.Rect.MakeXYWH(x0 + 8, 212, 1644, 90), p.paint('#dcbd84', .22, 14))     # đèn trần
            for j in range(6):
                wx = x0 + 277 * j
                r = rand(f'khách{i}{j}', 3, 3)
                for z in range(1 + int(r[0, 0] * 2)):
                    p.c.save()
                    p.c.clipRect(skia.Rect.MakeXYWH(x0 + 8, 212, 1644, 338))
                    nguoi(p, wx + 90 + 96 * z, 760, 460, 'dung', bong, hat=('mu', 'khan', 'bui', 'mu_canh', '')[int(r[z, 1] * 5)], face=1 if r[z, 2] > .5 else -1, thick=1.35)
                    p.c.restore()
                if j:
                    p.c.drawRect(skia.Rect.MakeXYWH(wx - 11, 206, 22, 350), p.paint(mix(shade(c, -.30), kinh, .30)))
            p.line([(x0 + 8, 380), (x0 + 1652, 380)], 9, '#7d653f')
            p.rect(x0 - 10, 560, 1680, 22, shade(c, .22), width=6, r=6)
            for j in (150, 480, 1380, 1710):    # bánh
                p.ellipse(x + j + 90, 968, 104, 104, '#2b2e33', width=12, shade_k=.1)
                p.ellipse(x + j + 90, 968, 40, 40, '#6a6f76', width=8, shade_k=0)
        p.rect(2100, 120, 100, 720, '#1b1d21', width=10)
        for j in range(5):
            p.line([(2108 + 21 * j, 126), (2108 + 21 * j, 834)], 6, '#34383f')
        p.c.drawRect(skia.Rect.MakeXYWH(0, 1058, LW, 30), p.paint('#5a5048'))
    img = bake(LW, H, draw, .5)
    s = skia.Surface(img.width(), img.height())
    s.getCanvas().drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(13, 0, skia.TileMode.kClamp)))
    return s.makeImageSnapshot(), LW


@asset('HC-VFX-112', 'Chuyển: toa tàu lướt qua tiền cảnh', era='ALL', basis='tàu khách thời nửa đầu thế kỷ 20, cách điệu; tàu đi qua thì cảnh đã đổi', tags=('transition',), dur=2.2)
def tr_train(g, a, b, u, c='#2f5a4c', huong=-1):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    img, L = _toa_tau(c)
    x = lerp(W + 150, -L - 150, u) if huong < 0 else lerp(-L - 150, W + 150, u)
    j = 5 * math.sin(u * 75)
    g.c.drawImageRect(img, skia.Rect.MakeXYWH(x, j, L, H), LIN, skia.Paint())
    for i, (p, q, r, w_) in enumerate(rand('gió tàu', 22, 4)):
        xx = (p * 2600 - u * 7000 * (1 if huong < 0 else -1)) % 2600 - 340
        if x < xx < x + L:
            g.line([(xx, H * q), (xx + 260 + 300 * r, H * q)], 3 + 6 * w_, '#fff3cf', .30)
    for xx in (x - 40, x + L + 40):             # gió cuốn lá giấy ở hai đầu tàu
        if -300 < xx < W + 300:
            for i, (p, q, r, w_) in enumerate(rand('lá tàu', 18, 4)):
                g.ellipse(xx + 260 * (p - .5) - 90 * huong * (.5 - p), H * (.35 + .6 * q) - 60 * math.sin(u * 40 + i), 9 + 9 * r, 6 + 5 * w_, '#c9b184', width=3, shade_k=0)


def _net_phan(img, giay, phan, mo):
    """Ảnh thành phác phấn trên giấy sẫm: nét viền phấn, chỗ sáng gạch phấn chéo, chỗ tối để giấy. Mảng 360×640×3."""
    l = tone(img, 640, 360)
    gx, gy = np.zeros_like(l), np.zeros_like(l)
    gx[:, 1:-1], gy[1:-1] = l[:, 2:] - l[:, :-2], l[2:] - l[:-2]
    e = np.clip(np.hypot(gx, gy) * 5.2 - .10, 0, 1)
    e = np.maximum(e, .75 * np.roll(np.roll(e, 1, 0), 1, 1))
    y, x = np.mgrid[0:360, 0:640]
    mid = float(np.median(l))
    hot = ((x + 2 * y) % 9 < 5) * np.clip(l - mid - .05, 0, .3) * 3.6
    g_ = tile('hạt phấn', 640, 360, .5)
    k = np.clip(np.maximum(e, hot) * (.55 + .85 * g_), 0, 1)[..., None]
    out = np.asarray(rgb(giay), np.float32) * (.88 + .24 * g_[..., None]) + np.asarray(rgb(mo), np.float32) * (np.clip(l - mid + .10, 0, .3) * .30)[..., None]
    return np.clip(out * (1 - k) + np.asarray(rgb(phan), np.float32) * k, 0, 255)


@asset('HC-VFX-113', 'Chuyển: cảnh tan thành phác phấn rồi lên màu', era='ALL', basis='người trong phim vẽ lại điều nhớ được: cảnh thành phác phấn, phác thành cảnh khác', tags=('transition', 'do_hoa'), dur=2.6)
def tr_pencil(g, a, b, u, giay='#39434d', phan='#f6f1e4', mo='#9fb0bd'):
    if ends(g, a, b, u):
        return
    y, x = np.mgrid[0:360, 0:640].astype(np.float32)
    x, y = x / 639, y / 359
    if u < .5:
        put(g, a)
        k = clamp(u / .34)                      # tay tô xóa theo dải chéo
        n = tile('dải chì', 640, 360, 1.4, .5)
        d = lerp(-.20, 1.75, k) - (x * .9 + y * .55 + .16 * (n - .5) + .035 * np.sin((x - y) * 95))
        sk = _net_phan(a, giay, phan, mo)
        cover(g, step(d, 0, .05), sk)
    else:
        put(g, b)
        sk = _net_phan(b, giay, phan, mo)
        k = clamp((u - .66) / .32)              # màu nước loang từ vài chỗ
        n = tile('màu loang', 640, 360, 1.9)
        f = np.full((360, 640), 9., np.float32)
        for cx, cy, d0 in ((.32, .62, 0.), (.72, .40, .14), (.55, .92, .26), (.08, .12, .32), (.95, .92, .36)):
            f = np.minimum(f, np.hypot((x - cx) * 1.78, y - cy) + d0)
        d = f + .30 * (n - .5) - lerp(-.20, 1.45, k)
        rim = np.exp(-(d / .018) ** 2)[..., None] * min(1., (1 - u) * 14)
        cover(g, np.clip(step(d, -.02, .02) + .25 * rim[..., 0], 0, 1), np.clip(sk * (1 - .30 * rim), 0, 255))
    if .30 < u < .66:                           # giữa chừng: phác cũ tẩy đi, phác mới hiện
        m = ease((u - .40) / .17)
        A, B = _net_phan(a, giay, phan, mo) if m < 1 else 0., _net_phan(b, giay, phan, mo) if m > 0 else 0.
        al = ease((u - .30) / .06) * (1 - ease((u - .60) / .06))
        cover(g, np.full((360, 640), al, np.float32), A * (1 - m) + B * m)
    v = u / .34 if u < .34 else (u - .40) / .18 if .40 < u < .58 else -1
    if 0 < v < 1:                               # viên phấn chạy
        px = W * lerp(-.05, 1.05, v)
        py = H * (.5 + .42 * math.sin(v * 34))
        with g.at(px, py, rot=34):
            g.path(smooth_path([(-24, -4), (-30, -210), (-22, -226), (22, -226), (30, -210), (22, 2)], True), '#f8f4ea', width=7, shade_k=.16)
            g.ellipse(-1, -2, 23, 9, '#ffffff', width=4, shade_k=0)


@asset('HC-VFX-114', 'Chuyển: vải chàm phất che khung', era='ALL', basis='vải nhuộm chàm phơi sân, gió phất qua ống kính; đổi c, bong thành trắng, điều cho cảnh khác', tags=('transition',), dur=2.)
def tr_cloth(g, a, b, u, c='#4a6ea8', bong='#152444', vien='#e9e2cf'):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    f0 = lerp(-.12, 1.30, ease(u / .47) * .6 + clamp(u / .47) * .4)         # mép trước và mép sau, đo theo đường chéo
    f1 = lerp(-.12, 1.34, ease((u - .52) / .48)) if u > .52 else -.4

    def mep(f):                                 # đường lượn vuông góc hướng bay (từ dưới trái lên trên phải)
        out = []
        for i in range(25):
            s = i / 24
            w_ = 105 * math.sin(s * 9 + u * 17) + 48 * math.sin(s * 21 - u * 23)
            x0, y0 = lerp(-700, W + 500, s), lerp(-500, H + 700, s)
            q = (f - .5) * 2500 + w_
            out.append((x0 * .5 + W * .25 + q * .82, y0 * 1.0 - q * .46))
        return out
    p = smooth_path(mep(f0))
    back = mep(f1)[::-1]
    p2 = smooth_path(mep(f0) + back, True) if u > .52 else line_path(mep(f0) + back)
    g.c.save()
    g.c.translate(34, 26)
    g.c.drawPath(p2, g.paint('#0c1020', .36, 24))
    g.c.restore()
    g.c.save()
    g.c.clipPath(p2, skia.ClipOp.kIntersect, True)
    x, y = grid(240, 135)
    s = (x * .82 - y * .46) / 1000
    r = (x * .46 + y * .82) / 1000
    ph = s * 9.5 - u * 16 + 1.5 * np.sin(r * 3.1 + u * 6) + .7 * np.sin(r * 7 - s * 4 + u * 9)
    v = 1 - .85 * (.5 + .5 * np.sin(ph)) ** 3.2 - .32 * (.5 + .5 * np.sin(ph * 2.1 + r * 5)) ** 4      # nếp hẹp, mặt vải phẳng sáng
    v = np.clip(v, 0, 1)[..., None]
    g.c.drawImageRect(opaque(np.asarray(rgb(bong), np.float32) * (1 - v) + np.asarray(rgb(c), np.float32) * v), FULL, LIN, skia.Paint())
    for d, w_ in ((-.075, 26), (-.100, 9)):     # sọc trắng dệt dọc mép
        g.c.drawPath(smooth_path(mep(f0 + d)), g.stroke_paint(vien, w_, .82))
    g.c.restore()
    g.c.drawPath(p, g.stroke_paint(shade(bong, -.3), 10, .95))
    hem = mep(f0 - .030)                        # đường may viền
    for i in range(0, len(hem) - 1):
        for k in (0., .34, .67):
            (x0, y0), (x1, y1) = hem[i], hem[i + 1]
            g.line([(lerp(x0, x1, k), lerp(y0, y1, k)), (lerp(x0, x1, k + .18), lerp(y0, y1, k + .18))], 6, vien, .9)
    if u > .52:
        g.c.drawPath(smooth_path(back), g.stroke_paint(shade(bong, -.3), 10, .95))


@lru_cache(maxsize=2)
def _long_dat(c):
    """Mặt cắt đất: tầng, sỏi, rễ con."""
    n = tile('đất', 480, 270, 2.0)
    m = tile('đất vụn', 480, 270, 1.0)
    v = .72 + .46 * (n - .5) + .34 * (m - .5)
    img = opaque(np.asarray(rgb(c), np.float32)[None, None] * v[..., None])

    def draw(p):
        p.c.drawImageRect(img, skia.Rect.MakeWH(W, H), LIN, skia.Paint())
        for a, b, d, e, f in rand('sỏi đất', 120, 5):
            r = 9 + 34 * d ** 3
            p.ellipse(W * a, H * b, r * (1 + .5 * e), r, mix('#8a7a66', '#b9a88c', f), width=4, shade_k=.15)
        for a, b, d, e, f in rand('rễ đất', 16, 5):
            x, y = W * a, H * b
            p.curve([(x, y), (x + 60 * (d - .5), y + 80), (x + 170 * (e - .5), y + 160), (x + 260 * (f - .5), y + 230)], 5, '#c2a57a', .8)
    return bake(W, H, draw, .5)


@asset('HC-VFX-115', 'Chuyển: đất lấp kín rồi mở', era='ALL', basis='chôn giấu rồi đào lên: hũ thư, hạt giống, đồ kỷ niệm; góc nhìn từ dưới lòng đất', tags=('transition',), dur=2.4)
def tr_earth(g, a, b, u, c='#6b4a31'):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    img = _long_dat(c)
    cc, dark = shade(c, .1), shade(c, -.55)

    def cuc(cx, cy, r, key):                    # một tảng đất méo
        q = rand(key, 14, 1)[:, 0]
        return smooth_path([(cx + r * (.78 + .42 * q[i]) * math.cos(i * TAU / 14), cy + r * (.70 + .40 * q[i]) * math.sin(i * TAU / 14)) for i in range(14)], True)
    if u < .5:
        n = 24
        done = skia.Path()
        done.setFillType(skia.PathFillType.kWinding)
        for i in range(n):                      # từng xẻng đất rơi vào, đập xuống thì bẹt ra
            col, row = i % 6, i // 6
            e = u - .40 * (i * 7 % n) / n
            if e <= 0:
                continue
            cx, cy = W * (col + .5 + .3 * (row % 2) - .15) / 6, H * (row + .5) / 4
            k = clamp(e / .05)
            if k < 1:
                p = cuc(cx + 90 * (1 - k), lerp(-420, cy, k * k), 150, f'tảng{i}')
                g.c.drawPath(p, g.paint(cc))
                g.c.drawPath(p, g.stroke_paint(dark, 9))
            else:
                s = spring((e - .05) * 2.6, .2, 9, 14)
                done.addPath(cuc(cx, cy, 250 + 45 * s, f'tảng{i}'))
                if e < .16:
                    for j, (p, q, r) in enumerate(rand(f'vụn{i}', 8, 3)):
                        z = (e - .05) / .11
                        g.ellipse(cx + 420 * (p - .5) * (1 + z), cy - 150 * 4 * z * (1 - z) * q + 60 * z, 10 + 14 * r, 9 + 11 * r, cc, width=4, shade_k=0)
        if u > .455:
            done.addRect(skia.Rect.MakeLTRB(-10, -10, W + 10, H + 10))
        g.c.save()
        g.c.clipPath(done, skia.ClipOp.kIntersect, True)
        g.c.drawImageRect(img, FULL, LIN, skia.Paint())
        g.c.restore()
        if u <= .455:
            g.c.drawPath(done, g.stroke_paint(dark, 7, .75))
    else:                                       # khoét từ giữa: ánh sáng ùa vào
        k = clamp((u - .55) / .43)
        cx, cy = W * .53, H * .46
        if k <= 0:
            g.c.drawImageRect(img, FULL, LIN, skia.Paint())
            return
        q = rand('miệng hố', 22, 2)
        steps = 5                               # đào từng nhát nên lỗ nở giật nhẹ, vẫn liền mạch
        kk = (math.floor(k * steps) + ease((k * steps) % 1.)) / steps
        r = 30 + 1420 * kk ** 1.25
        hole = [(cx + r * (.84 + .30 * q[i, 0]) * math.cos(i * TAU / 22) * 1.12, cy + r * (.80 + .30 * q[i, 1]) * math.sin(i * TAU / 22)) for i in range(22)]
        h_ = smooth_path(hole, True)
        g.c.save()
        g.c.clipPath(h_, skia.ClipOp.kDifference, True)
        g.c.drawImageRect(img, FULL, LIN, skia.Paint())
        g.c.drawPath(h_, g.stroke_paint('#fff0c4', 130, .50, 40))
        g.c.restore()
        g.c.drawPath(h_, g.stroke_paint(dark, 16))
        g.c.drawPath(h_, g.stroke_paint('#d9b27c', 5, .9))
        g.glow(cx, cy, r * 1.3, '#fff3cf', .55 * (1 - k))
        for i, (p, s, d, w_) in enumerate(rand('đất rơi', 34, 4)):      # đất rơi khỏi mép hố
            z = (k * 1.5 - p) / .42
            if 0 < z < 1:
                an = s * TAU
                rr = 30 + 1420 * clamp(p / 1.5) ** 1.25
                g.ellipse(cx + rr * 1.05 * math.cos(an), cy + rr * .9 * math.sin(an) + 760 * z * z, 10 + 24 * d, 9 + 19 * d, cc, width=5, shade_k=.1, alpha=1 - ease((z - .7) / .3))


@lru_cache(maxsize=1)
def _duong_xe():
    q = rand('đường xé', 40, 2)
    return [(W * .5 + 78 * math.sin(i * .55) + 74 * (q[i, 0] - .5) + (26 if i % 2 else -26), -40 + (H + 80) * i / 39) for i in range(40)]


@asset('HC-VFX-116', 'Chuyển: tờ giấy xé đôi', era='ALL', basis='xé thư, xé giao kèo: cảnh cũ là tờ giấy bị xé làm hai', tags=('transition',), dur=1.9)
def tr_tear(g, a, b, u, giay='#f8f3e6'):
    if ends(g, a, b, u):
        return
    put(g, b)
    J = _duong_xe()
    k = clamp(u / .42) ** 1.2                    # vết xé chạy từ trên xuống
    tip = lerp(-60, H + 60, k)
    fly = max(0., (u - .40) / .60)
    D, E = 170 * k + 170 * fly, (W * .5 + 330) * (.45 * fly + .55 * fly ** 3)
    dim = .74 * (1 - ease(fly))
    g.c.drawRect(FULL, g.paint('#0d0a08', dim))
    whole = tip < H
    for s in (-1, 1):
        lim = min(H + 60., tip)
        side = [(q[0], q[1]) for q in J if q[1] <= lim]
        if len(side) >= 1 and whole:
            i = len(side)
            if i < len(J):
                f = (lim - J[i - 1][1]) / (J[i][1] - J[i - 1][1])
                side.append((lerp(J[i - 1][0], J[i][0], f), lim))
        rim = [(x - s * (13 + 9 * math.sin(i * 1.7)), y) for i, (x, y) in enumerate(side)]        # mép giấy trắng lộ xơ
        g.c.save()
        m = skia.Matrix()                       # nửa giấy ngả ra: phía trên lệch nhiều, chỗ chưa xé đứng yên
        top = lim + 60.
        m.setAll(1, -s * D / max(1., top), s * D * lim / max(1., top) + s * E, .0, 1, 60 * fly * fly, 0, 0, 1)
        g.c.save()
        if whole:
            g.c.clipRect(skia.Rect.MakeLTRB(-10, -10, W + 10, lim))
        g.c.concat(m)
        if fly > 0:
            g.c.rotate(s * 9 * ease(fly), W / 2 + s * W / 4, H)
        g.c.clipRect(skia.Rect.MakeLTRB(-400, -80, W + 400, H - 1))
        if len(side) >= 2:
            far = -200 if s < 0 else W + 200
            shp = line_path([(far, -60)] + rim + [(far, side[-1][1])])
            g.c.save()
            g.c.translate(-s * 14, 10)
            g.c.drawPath(shp, g.paint('#000000', .40, 16))
            g.c.restore()
            g.c.drawPath(shp, g.paint(giay))
            g.c.save()
            g.c.clipPath(line_path([(far, -60)] + [(x + s * 9, y) for x, y in side] + [(far, side[-1][1])]), skia.ClipOp.kIntersect, True)
            g.c.drawImage(a, 0, 0, LIN)
            g.c.restore()
            g.c.drawPath(line_path(rim, False), g.stroke_paint('#9a8f7c', 4))
        g.c.restore()
        g.c.restore()
    if whole:                                   # phần dưới vết xé còn nguyên
        g.c.save()
        g.c.clipRect(skia.Rect.MakeLTRB(0, max(0., tip), W, H))
        g.c.drawImage(a, 0, 0)
        g.c.restore()


@asset('HC-VFX-117', 'Chuyển: khe cửa hẹp còn vệt sáng rồi mở', era='ALL', basis='cửa khép gần kín, chỉ còn một khe sáng hắt xuống sàn, rồi mở ra nơi khác', tags=('transition', 'anh_sang'), dur=2.4)
def tr_slit(g, a, b, u, x=1210, c='#ffdca0', toi='#07060a'):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    k = ease(u / .42) if u < .5 else 1 - ease((u - .57) / .43)
    w_ = 15 + 7 * math.sin(u * 40) * (.42 < u < .57)
    L, R = lerp(-20, x - w_, k), lerp(W + 20, x + w_, k)
    glow = ease((k - .55) / .45)
    san = H * .80
    g.c.drawRect(skia.Rect.MakeLTRB(-10, -10, L, H + 10), g.paint(toi))
    g.c.drawRect(skia.Rect.MakeLTRB(R, -10, W + 10, H + 10), g.paint(toi))
    for s, e in ((-1, L), (1, R)):              # cánh cửa: ván dọc hiện mờ nhờ ánh khe
        for i in range(1, 7):
            xx = e + s * 150 * i
            if -10 < xx < W + 10 and k > .05:
                g.line([(xx, 0), (xx, san)], 6, '#2d2220', .9 * k)
        g.c.drawRect(skia.Rect.MakeLTRB(min(e, e + s * 420), 0, max(e, e + s * 420), san), skia.Paint(Shader=linear((e, 0), (e + s * 420, 0), [(c, .34 * glow), (c, 0)])))
        g.line([(e, 0), (e, H if k < .97 else san)], 12, mix('#3a2a20', c, glow), .95)
    if glow > 0:
        if u > .40:                             # trong khe chỉ còn sáng lóa
            z = ease((u - .38) / .06) * (1 - ease((u - .60) / .10))
            g.c.drawRect(skia.Rect.MakeLTRB(L, -10, R, san), g.paint('#fff4d6', z))
        g.c.drawRect(skia.Rect.MakeLTRB(L - 2, san, R + 2, H + 10), g.paint(toi, glow))
        spread = 260 + 300 * glow
        g.beam([(L, san), (R, san), (R - 170 + spread * .5, H + 40), (L - 170 - spread * .5, H + 40)], c, .85 * glow, 9)
        g.beam([(L + 3, san), (R - 3, san), (R - 170 + spread * .15, H + 40), (L - 170 - spread * .15, H + 40)], '#fff6dc', .55 * glow, 5)
        g.glow(x, H * .42, 560, c, .55 * glow, sy=1.25)
        q = rand('bụi khe', 60, 5)
        yy = san * ((q[:, 0] - u * .5 * (1 + q[:, 1])) % 1.)
        motes(g, x + (q[:, 2] - .5) * 330 + 20 * np.sin(u * 9 + q[:, 3] * TAU), yy, 2.5 + 4 * q[:, 4], .9 * glow, '#fff3d0', levels=1, sizes=3)


@asset('HC-VFX-118', 'Chuyển: gợn nước vòng đồng tâm mở cảnh mới', era='ALL', basis='giọt rơi xuống mặt nước: vòng nào lan qua thì cảnh đổi tới đó', tags=('transition',), dur=2.2)
def tr_ripple(g, a, b, u, x=1140, y=580, vong=4, day=215, sang='#eefaff', nuoc=('#0d3f52', '#03141f')):
    if ends(g, a, b, u):
        return
    put(g, a)
    drop = clamp(u / .10)
    if drop < 1:                                # giọt rơi trước
        yy = lerp(-60, y, drop * drop)
        g.path(smooth_path([(x, yy - 54), (x + 17, yy - 8), (x + 21, yy + 12), (x, yy + 30), (x - 21, yy + 12), (x - 17, yy - 8)], True), '#cfeefa', width=5, shade_k=.1)
        return
    far = math.hypot(max(x, W - x), max(y, H - y) * 1.25) + 60
    k = clamp((u - .10) / .88)
    front = (far + vong * day) * (.80 * k + .20 * ease(k))
    for i in range(vong + 1):                   # xen kẽ cảnh cũ cảnh mới, mỗi vòng một độ phồng
        r = front - i * day
        if r <= 2:
            break
        if front - (i + 1) * day > far:
            continue
        img = b if (i % 2 == 0 or i == vong) else a
        z = 1 + (0 if i == vong else (.085 if i % 2 == 0 else .03) * math.sin(math.pi * (i + 1) / (vong + 1)))
        ry = r / 1.25
        g.c.save()
        cl = skia.Path()
        cl.addOval(skia.Rect.MakeLTRB(x - r, y - ry, x + r, y + ry))
        ri = r - day - 4
        if i < vong and ri > 2:                 # chỉ vẽ vành, ruột để vòng sau vẽ
            cl.addOval(skia.Rect.MakeLTRB(x - ri, y - ri / 1.25, x + ri, y + ri / 1.25))
            cl.setFillType(skia.PathFillType.kEvenOdd)
        g.c.clipPath(cl, skia.ClipOp.kIntersect, True)
        if z == 1:
            g.c.drawImage(img, 0, 0)
        else:
            g.c.drawImageRect(img, skia.Rect.MakeXYWH(x - x * z, y - y * z, W * z, H * z), LIN, skia.Paint())
        if i < vong:                            # trong vòng là nước: nhuốm màu, đậm dần xuống dưới
            a_ = (.74 if i % 2 else .58) * (1 - .06 * i) * min(1., (1 - u) * 5)
            g.c.drawRect(skia.Rect.MakeLTRB(x - r, y - ry, x + r, y + ry), skia.Paint(Shader=linear((x, y - ry), (x, y + ry), [(nuoc[0], a_ * .75), (nuoc[1], a_)])))
        g.c.restore()
        al = 1 - i / (vong + 1)
        g.c.drawOval(skia.Rect.MakeLTRB(x - r - 5, y - ry - 4, x + r + 5, y + ry + 4), g.stroke_paint('#14323f', 15, .55 * al))
        g.c.drawOval(skia.Rect.MakeLTRB(x - r + 6, y - ry + 5, x + r - 6, y + ry - 5), g.stroke_paint(sang, 9, .92 * al))
    e = (u - .10) / .16
    if e < 1:                                   # vương miện nước
        for i in range(11):
            an = math.pi * (i + .5) / 11
            g.ellipse(x + 210 * e * math.cos(an), y - 330 * 4 * e * (1 - e) * .5 * math.sin(an), 15 * (1 - .5 * e), 18 * (1 - .5 * e), '#d9f3fc', width=4, shade_k=0)


@lru_cache(maxsize=12)
def _co_trang(i, vien='#5b7383', lot='#a9bdca'):
    """Con cò bay nhìn chếch, mười hai nhịp cánh; đầu hướng sang phải, cổ rụt chữ S, chân duỗi sau. Lông trắng, viền và bóng xanh xám."""
    f = math.sin(i / 12 * TAU)

    def canh(p, x, y, k, tip, col):             # một cánh: mép trước cong, mép sau xòe lông
        tx, ty = tip
        root0, root1 = (x + 74 * k, y - 14), (x - 78 * k, y + 2)
        nx, ny = -(ty - y), tx - x
        n = math.hypot(nx, ny) or 1.
        nx, ny = nx / n, ny / n
        if nx > 0:
            nx, ny = -nx, -ny                   # phía sau cánh luôn ở bên trái, không trồi lên lưng
        ny = max(ny, -.3)
        be = lerp(.30, 1., min(1., abs(ty - y) / 150))      # cánh ngang tầm mắt chỉ còn thấy mép
        wrist = (lerp(root0[0], tx, .50) + 40 * k, lerp(root0[1], ty, .54))
        lead = [root0, wrist, (tx, ty)]
        trail = []
        for j, v in enumerate((.92, .80, .68, .55, .42, .28, .14)):
            bx, by = lerp(root0[0] * .5 + root1[0] * .5, tx, v), lerp(y, ty, v)
            w = (104 * math.sin(math.pi * min(1., (1 - v) * .62 + .10)) + (15 if j % 2 else -7)) * be
            trail.append((bx + nx * w, by + ny * w))
        p.path(smooth_path(lead + trail + [root1], True), col, vien, width=6, shade_k=.05)
        for j in range(5):                      # khe lông
            q = trail[j]
            p.curve([(lerp(wrist[0], q[0], .45), lerp(wrist[1], q[1], .45)), (lerp(wrist[0], q[0], .86), lerp(wrist[1], q[1], .86))], 4, lot, .9)

    def draw(p):
        c, x, y = '#fefefa', 330, 360
        canh(p, x + 22, y, .8, (x + 40 + 26 * f, y - 210 - 96 * f), '#dfe8ed')      # cánh xa luôn vươn lên
        p.line([(x - 96, y + 10), (x - 300, y + 30)], 11, '#3a4a54')
        p.line([(x - 96, y + 16), (x - 286, y + 42)], 9, '#3a4a54')
        p.path(smooth_path([(x - 158, y + 6), (x - 60, y - 34), (x + 66, y - 32), (x + 128, y - 8), (x + 70, y + 30), (x - 60, y + 32)], True), c, vien, width=6, shade_k=.10)
        p.path(smooth_path([(x + 88, y - 26), (x + 146, y - 40), (x + 170, y - 4), (x + 196, y - 6), (x + 206, y - 32), (x + 236, y - 44), (x + 262, y - 26), (x + 238, y - 4), (x + 212, y + 28), (x + 158, y + 36), (x + 98, y + 22)], True), c, vien, width=6, shade_k=.05)
        p.poly([(x + 252, y - 38), (x + 338, y - 14), (x + 252, y - 16)], '#e8a92a', vien, width=4)
        p.curve([(x + 226, y - 44), (x + 190, y - 62), (x + 158, y - 66)], 6, '#dfe8ed')
        p.ellipse(x + 238, y - 28, 6, 6, '#1f262b', outline=False, shade_k=0)
        dy = -30 - 236 * f                      # cánh gần quạt cả vòng, ngang thì duỗi về phía ống kính
        canh(p, x, y - 4, 1., (x - 92 - 22 * f - 120 * max(0., 1 - abs(dy) / 170), y - 4 + dy), c)
    return bake(700, 700, draw, .9)


@lru_cache(maxsize=2)
def _troi_co(tren, duoi):
    """Nền sau đàn: trời sương sáng dịu, vài dải mây và một hàng cò xa tít chỉ còn nét mờ."""
    def draw(p):
        p.c.drawRect(FULL, skia.Paint(Shader=linear((0, 0), (0, H), [(tren, 1), (duoi, 1)])))
        for x, y, r, k, a, _ in rand('mây đàn cò', 26, 6):
            p.ellipse(W * (1.2 * x - .1), H * (.12 + .86 * y), 260 + 340 * r, 26 + 46 * k, mix(duoi, '#ffffff', .45), outline=False, shade_k=0, alpha=.10 + .16 * a, blur=28)
        for k in range(9):
            x, y, s = 640 + 92 * k + 14 * math.sin(k * 2.4), 300 + 26 * abs(k - 5.2) + 9 * math.sin(k * 3.1), 17 + 4 * math.sin(k * 1.7)
            p.curve([(x - s * 1.5, y - s * .7), (x - s * .6, y - s * .5), (x, y), (x + s * .7, y - s * .6), (x + s * 1.6, y - s * .8)], 4, mix(duoi, '#ffffff', .75), .8)
    return bake(W, H, draw, .5)


# (trễ, độ cao 0..1, cỡ, lệch nhịp cánh), con nhỏ trước. Bộ số này dò theo qa.chop để ít chỗ nào bị quá ba con quét qua trong một giây; đổi thì đo lại.
DAN_CO = ((.16, .33, .45, .60), (.02, .17, .50, .01), (.10, .02, .62, .90), (.02, .54, .70, .41), (.02, 1.10, .85, .17),
          (.38, .02, 1.00, .81), (.24, .02, 1.15, .46), (.14, .98, 1.25, .84), (.38, 1.10, 1.30, .89), (.38, .65, 1.75, .06))


@asset('HC-VFX-119', 'Chuyển: đàn cò trắng bay che khung', era='ALL', basis='cò ruộng bay lên cả đàn khi có người đi qua; loài cò trắng quen ở đồng lúa', tags=('transition',), dur=2.8)
def tr_egrets(g, a, b, u, dan=DAN_CO, troi=('#86a0ae', '#b0c3cb'), nhip=2.9):
    if ends(g, a, b, u):
        return
    put(g, a if u < .5 else b)
    fill = ease((u - .16) / .20) if u < .5 else 1 - ease((u - .54) / .22)
    if fill > 0:                                # trời sương dịu dâng lên sau đàn, đủ sẫm để lông trắng nổi
        put(g, _troi_co(*troi), a=fill)
    for tre, y, z, p in dan:                    # con nhỏ ở xa vẽ trước, con to sát ống kính vẽ sau
        ln = 700 * z
        v = (u - tre) / .60
        if not 0 < v < 1:
            continue
        x, yy = lerp(-ln * 1.02, W + ln * .02, v), H * y - 170 * (v - .5) + 14 * math.sin(v * 6 + p * 9)
        with g.at(x, yy, rot=-9 - 3 * math.sin(p * 20)):
            g.c.drawImageRect(_co_trang(int((u * nhip + p) * 12) % 12), skia.Rect.MakeXYWH(0, -360 * z, ln, ln), LIN)
    for i, (x0, y0, r, s, w_, p) in enumerate(rand('lông cò', 12, 6)):       # vài sợi lông rơi lại
        v = (u - .25 - .3 * x0) / .42
        if 0 < v < 1:
            with g.at(W * y0 + 80 * math.sin(v * 7 + i), H * (.1 + .5 * r) + 420 * v, rot=60 * math.sin(v * 8 + i) + 40):
                g.path(smooth_path([(-46, 0), (0, -13), (50, 0), (0, 11)], True), '#fbfcfa', '#7f95a3', width=3, shade_k=0, alpha=min(1, (1 - v) * 4))
                g.line([(-58, 0), (46, 0)], 2.5, '#9aa8b2', min(1, (1 - v) * 4))


@asset('HC-VFX-120', 'Chuyển: tua ngược', era='ALL', basis='cuộn phim kéo ngược qua cổng máy chiếu: quay về quá khứ', tags=('transition', 'do_hoa'), dur=2.2)
def tr_rewind(g, a, b, u, khung=9, phim='#120d0b'):
    if ends(g, a, b, u):
        return
    k = ease(min(u, 1 - u) / .16)
    s = 1 - .26 * k
    fw, fh = W * s, H * s
    gap = fh + 46 * k
    m = clamp((u - .05) / .90)
    pos = khung * (m * m * m * (m * (m * 6 - 15) + 10))       # chạy êm hai đầu, nhanh ở giữa
    v = 30 * m * m * (1 - m) ** 2 * khung
    x0 = (W - fw) / 2 + 5 * k * math.sin(u * 70)
    cy = H / 2
    g.c.drawRect(FULL, g.paint(phim))
    i0 = math.floor(pos)
    fast = clamp(v / 10) * k
    a1, b1 = (q.resize(120, 1, K.MIP).resize(120, 4, LIN) for q in (a, b))                 # chạy nhanh thì ảnh kéo thành vệt dọc
    qua = ease((pos - khung // 2 + .1) / .8)                                               # vệt cảnh cũ sang vệt cảnh mới
    for i in (i0 - 1, i0, i0 + 1, i0 + 2):
        y = cy - fh / 2 - (i - pos) * gap       # khung kế nằm phía trên, trôi xuống: phim chạy ngược
        if y > H or y + fh < 0:
            continue
        g.c.drawImageRect(a if i <= khung // 2 else b, skia.Rect.MakeXYWH(x0, y, fw, fh), LIN, skia.Paint())
    if fast > .01:
        khe = skia.Rect.MakeXYWH(x0, -10, fw, H + 20)
        g.c.drawImageRect(a1, khe, LIN, skia.Paint(Alphaf=.90 * fast))
        if qua > 0:
            g.c.drawImageRect(b1, khe, LIN, skia.Paint(Alphaf=.90 * fast * qua))
        for i in (i0 - 1, i0, i0 + 1, i0 + 2):  # vạch ngăn khung vẫn thấy lướt qua, nhưng chỉ sẫm nhẹ và nhòe
            y = cy - fh / 2 - (i - pos) * gap - 23 * k
            g.c.drawRect(skia.Rect.MakeXYWH(x0, y - 34, fw, 68), g.paint(phim, .16 * fast, 14))
    if k > .01:
        for sx in (-1, 1):                      # hai dải phim và lỗ kéo
            bx = x0 - 236 if sx < 0 else x0 + fw
            g.c.drawRect(skia.Rect.MakeXYWH(bx, 0, 236, H), g.paint(phim))
            step_ = gap / 4
            off = (pos * gap) % step_
            g.c.drawRect(skia.Rect.MakeXYWH(bx + 72, -20, 92, H + 40), g.paint('#f2e2c0', .30 * fast, 5))       # lỗ kéo nhòe thành dải
            for j in range(-1, int(H / step_) + 2):
                y = j * step_ + off
                cx = bx + 118
                g.c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - 50, y - 38, 100, 76), 18, 18), g.paint('#f2e2c0', .92 * (1 - .90 * fast)))
    if fast > .02:                              # vệt dọc khi chạy nhanh, dấu tua
        for p, q, r, w_ in rand('vệt tua', 34, 4):
            y = ((q + pos * (.8 + .5 * r)) % 1.) * (H + 700) - 500
            g.line([(x0 + fw * p, y), (x0 + fw * p, y + 260 + 420 * r)], 2 + 6 * w_, '#fff4d8' if r > .4 else '#1a100a', .50 * fast)
        for j in (0, 1):
            xx = W / 2 - 30 + 118 * (j - .5)
            p = line_path([(xx + 58, cy - 74), (xx - 52, cy), (xx + 58, cy + 74)])
            g.c.drawPath(p, g.stroke_paint('#1a100a', 20, .8 * fast))
            g.c.drawPath(p, g.paint('#fff4d8', .95 * fast))
