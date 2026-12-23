"""Mẫu cảnh 013–040. Mỗi hàm trả về một Scene dựng được ngay; người, nơi, lời, số lượng đổi qua tham số.

Người là (khóa, mã, vị trí[, tư thế[, {tùy chọn cast}]]). Mã viết 'HC-CHR-045/3' để chọn dáng 3 của nhân vật nhiều dáng.
Mẫu có hai nơi (025) trả một cảnh cho mỗi vế: kit_canh.noi_tiep(fn, 'ABAB', ...) cho cả chuỗi cắt song song.
"""
import math
import random
from functools import partial

from ...core.draw import ease, lerp
from ...core.registry import asset as _asset
from .kit_canh import GIAY, NHO, Canh, cao, cau, do_dai, ma, o_man, san

asset = partial(_asset, era='ALL', source='Tự dựng bằng mã trong repo')
NGHE_ = 'HC-MOT-016'


def _be(text, n=28):
    """Bẻ một câu thành dòng ngắn cho chữ trên trời."""
    out = ['']
    for w in text.split():
        if out[-1] and len(out[-1]) + len(w) >= n:
            out.append('')
        out[-1] = f'{out[-1]} {w}'.strip()
    return out


# ================================================================ 013–016
@asset('HC-TPL-013', 'Mẫu cảnh đọc thư, chữ trôi trên phong cảnh', era='CQ', deps=('HC-CHR-050', 'HC-CHR-057', 'HC-BG-036', 'HC-PRP-043', 'HC-MOT-016', 'HC-MOT-055', 'HC-MOT-062', 'HC-MOT-135', 'HC-CAM-012', 'HC-CAM-018', 'HC-VFX-019'),
       basis='phơi sáng chồng: người đọc rất lớn ở tiền cảnh, người viết rất nhỏ ngoài phong cảnh nơi thư được viết; chữ nằm ở lớp trời nên trôi chậm hơn đất',
       demo=dict(thu=['Mẹ ơi, đêm qua sông có sương.', 'Con nằm nghe, tưởng mẹ đang quạt bếp.'], dap='Sông ấy có rộng không?'), times=[2.6, 5.9, 7.0, 9.0])
def thu_troi(thu, id='T13', bg='HC-BG-036', look='cq_som_mai', doc=('ME', 'HC-CHR-050'), viet=('CON', 'HC-CHR-057/0', 1380, 'HC-MOT-135'), vat='HC-PRP-043', bg_opts=None,
             ben='trai', to=3.3, nho=.62, xa=835, mau='#2a2230', co=80, sau_=None, ngoi=None, dap=None, space='outdoor'):
    """thu: các câu trong thư, nửa đầu đọc trên khung rộng, nửa sau khi máy tới gần người viết. dap: câu người đọc buột miệng nói với tờ thư, có thể bỏ.
    to, nho: cỡ người đọc và người viết; xa: mặt đất nơi người viết ở; ben: người đọc đứng mép trái hay phải.
    mau: màu chữ, tối trên trời sáng, sáng trên nền tối (chữ sáng tự có quầng tối). sau_: lớp sâu của chữ; ngoài trời .34, trong nhà 1 để tường không che. ngoi: (mã, {tùy chọn}) vật ngồi của người viết."""
    s = Canh(id, 'Đọc thư, chữ trôi trên phong cảnh', bg, look, bg_opts, space)
    f, x = (1, 430) if ben == 'trai' else (-1, 1490)
    D = s.nguoi((doc[0], doc[1], x), f, y=1490, scale=to, z=60, hold={'n': vat}, emo='HC-MOT-062')
    s._cho += san(D, at=-9., kenh=s.tay(D, ('n', x + 205 * f, 905), ('f', x + 180 * f, 922)))     # thư nâng ngang ngực, trọn trong khung
    V = s.nguoi(viet, -f, 'HC-MOT-135', y=xa, scale=nho, z=-60)
    vx, nua = s.o(V)[0], (len(thu) + 1) // 2
    toi, sau_ = int(mau[1:3], 16) < 128, sau_ or (.34 if space == 'outdoor' else 1.)
    if ngoi:
        s.prop(ngoi[0], vx, y=xa, z=-62, scale=nho, **(ngoi[1] if len(ngoi) > 1 else {}))
    may = [(960, 566, 1.05), (vx - 210 * f, xa - 175, 2.05), (x + 420 * f, 606, 1.2)]
    s.shot('AT', at=may[0], cam='HC-CAM-012', cam_opts=dict(amount=70., dir=-f, zoom=1.04), lines=[cau((D, q)) for q in thu[:nua]], pre=.8, post=.8, gap=.5, do=[(-.6, D, 'look', (x + 420 * f, 900))])
    if thu[nua:]:
        s.shot('AT', at=may[1], cam='HC-CAM-012', cam_opts=dict(amount=60., dir=f, zoom=1.03), lines=[cau((D, q)) for q in thu[nua:]], pre=.5, post=1., gap=.5, do=[(-.02, D, 'hide'), ('E-.02', D, 'show')])
    s.shot('AT', at=may[2], cam='HC-CAM-018', dur=3.4, lines=[cau((D, dap))] if dap else [], pre=1.5, post=.9, do=[(-.3, D, 'look', V), (.4, D, 'emo', 'HC-MOT-055')])
    cuoi = f'S{1 + bool(thu[nua:])}'
    for o, phan in enumerate((thu[:nua], thu[nua:])):           # chữ ở lớp sâu .4: máy trôi thì chữ trôi chậm hơn đất
        Y, gio, cx = (150, .7, 860 if f > 0 else 190) if o == 0 else (150, .45, 110)
        for j, q in enumerate(phan):
            d = min(1., sau_ + .08 * j)
            wx, wy, k = o_man(may[o], d, cx + 50 * j, Y)
            dong = _be(q, 44 if o else 28)                  # khung gần: chữ một dòng, nằm trên các đầu cờ, đầu cột
            s.vfx('HC-VFX-019', wx, wy, z=-300, depth=d, scale=1 / k, t0=f'S{o}+{gio:.2f}', t1='S1' if o == 0 and thu[nua:] else cuoi, lines=dong, size=co, gap=1.24, speed=len(q) / do_dai(q) * 1.1, pause=.1, c=mau, halo=0. if toi else .8)
            Y, gio = Y + len(dong) * co * 1.24 + 14, gio + do_dai(q) + .5
    return s


@asset('HC-TPL-014', 'Mẫu cảnh trao tay một vật, cắt sang người giữ mới', era='CQ', deps=('HC-CHR-045', 'HC-CHR-060', 'HC-BG-038', 'HC-PRP-045', 'HC-MOT-016', 'HC-MOT-063', 'HC-CAM-001', 'HC-CAM-006', 'HC-CAM-018', 'HC-VFX-008'),
       basis='cắt khớp trên vật: vật đứng yên giữa khung qua nhát cắt, chỉ bàn tay và thời gian đổi',
       demo=dict(loi=[('CU', 'Cán này hơi lệch. Cầm lâu rồi quen.'), ('MOI', 'Còn bác?')], sau=('KE', 'Bác không trả lời. Năm sau, tay tôi quen thật.')))
def trao_tay(loi, id='T14', bg='HC-BG-038', look='cq_ngay_gio', cu=('CU', 'HC-CHR-060'), moi=('MOI', 'HC-CHR-045/9'), vat='HC-PRP-045', vat_opts=None, vat_sau=None, x=860, x_sau=1240,
             sau=None, viec='HC-MOT-016', gio='HC-VFX-008', gio_opts=None, bg_opts=None, cach=190, gan=6.4, space='yard'):
    """loi: lời trước lúc trao. sau: câu nghe khi vật đã ở với người mới (người kể hoặc MOI). vat_opts/vat_sau: trạng thái vật trước và sau (mòn thêm, bóng tay hơn). viec: dáng người mới lúc sau.
    gio: hiệu ứng thời gian trôi trên cảnh sau, None để bỏ."""
    s = Canh(id, 'Trao tay', bg, look, bg_opts, space)
    v0, v1 = (vat, vat_opts or {}), (vat, vat_sau if vat_sau is not None else (vat_opts or {}))
    C, M = s.nguoi((cu[0], cu[1], x - cach / 2, *cu[2:]), 1, hold={'n': v0}), s.nguoi((moi[0], moi[1], x + cach / 2, *moi[2:]), -1)
    hc, hm = s.o(C)[2], s.o(M)[2]
    P = x + 4, s.san - .58 * min(hc, hm)
    s._cho += san(C, at=-9., kenh=s.tay(C, ('n', P[0] - cach * .10, P[1] + 12)))
    s.shot('MS', on=[C, M], cam='HC-CAM-006', lines=[cau(q) for q in loi], post=1.9, pre=.6,
           do=[(0, C, 'look', M), (0, M, 'look', C), ('E-1.7', C, 'set', s.tay(C, ('n', *P)), dict(fade=.7)), ('E-1.3', M, 'look', P), ('E-1.0', M, 'set', s.tay(M, ('n', P[0] + 4, P[1] + 22), ('f', P[0] + 2, P[1] - 18)), dict(fade=.6))])
    x2, f = x_sau, -1
    Q = x2 + cach * .38 * f, P[1]
    s.shot('AT', at=(P[0], P[1], gan), cam='HC-CAM-018', dur=2.4,
           do=[(1.1, C, 'drop', 'n'), (1.1, M, 'hold', {'n': v0}), (1.25, C, 'set', s.tay(C, ('n', P[0] - 110, P[1] + 70)), dict(fade=.8)),
               ('E-.03', C, 'hide'), ('E-.03', M, 'move', x2, dict(dur=.01)), *san(M, viec, face=f, at='E-.01', kenh=s.tay(M, ('n', Q[0], Q[1] + 22), ('f', Q[0] - 2, Q[1] - 18), x=x2, face=f))])
    s.shot('AT', at=(Q[0], Q[1], gan), cam='HC-CAM-001', cam_opts=dict(amount=1.75 / gan - 1, breath=60.), dur=5.6, lines=[cau(sau)] if sau else [], pre=1.6, post=1.2,
           do=[(-.02, M, 'hold', {'n': v1}), (-.5, M, 'look', Q), ('E-2.2', M, 'look', (x2 + 900 * f, s.san - 330)), ('E-2.2', M, 'emo', 'HC-MOT-063')])
    if gio:
        s.vfx(gio, 0, 0, screen=True, t0='S2', **(gio_opts or {}))
    return s


@asset('HC-TPL-015', 'Mẫu cảnh thì thầm chuyền dọc hàng người', era='CQ', deps=('HC-CHR-021', 'HC-CHR-045', 'HC-BG-010', 'HC-MOT-010', 'HC-MOT-017', 'HC-MOT-048', 'HC-MOT-057', 'HC-MOT-059', 'HC-MOT-061', 'HC-MOT-072', 'HC-MOT-200', 'HC-MOT-201', 'HC-CAM-018'),
       basis='trò truyền tin: khung cắt sang phải từng cặp một, câu méo dần, người gác đi qua thì cả hàng cùng ngó đi chỗ khác',
       demo=dict(loi=['Ngày mai phát thêm.', 'Ngày mai phát thêm muối.', 'Ngày mai phát thêm người!'], nga='Phát... người?'))
def thi_tham(loi, id='T15', bg='HC-BG-010', look='cq_ngay_gio', nguoi='HC-CHR-045', kieu=(8, 9, 1, 5), gac='HC-CHR-021', nga=None, x=620, cach=165, bg_opts=None, dang='HC-MOT-010', space='yard'):
    """loi: mỗi người nói một câu cho người đứng sau mình (bên phải); hàng dài hơn số câu một người. nga: câu của người cuối cùng.
    nguoi: mã nhân vật nhiều dáng, kieu: các dáng theo thứ tự, hoặc nguoi là danh sách mã. gac: người đi ngang, None để bỏ."""
    s = Canh(id, 'Thì thầm chuyền hàng', bg, look, bg_opts, space)
    n = len(loi) + 1
    ds = list(nguoi) if isinstance(nguoi, (list, tuple)) else [f'{nguoi}/{kieu[i % len(kieu)]}' for i in range(n)]
    K = [s.nguoi((f'N{i}', ds[i], x + i * cach), -1, dang) for i in range(n)]                      # cả hàng quay mặt về đầu hàng bên trái
    if gac:
        s.cast('GAC', gac, x=-330, face=1, base=dang, z=30)
    for i, q in enumerate(loi):
        a, b = K[i], K[i + 1]
        hoi = do_dai(q)
        do = [(-.02, a, 'face', 1), (.0, a, 'look', b), (.1, a, 'gesture', 'HC-MOT-200', dict(dur=max(3.6, hoi + 1.9))), (.5, b, 'look', a), ('L0e+.05', b, 'gesture', 'HC-MOT-048' if i % 2 == 0 else 'HC-MOT-201', dict(amp=.8)),
              ('L0e', b, 'emo', ('HC-MOT-061', 'HC-MOT-059', 'HC-MOT-057')[min(i, 2)]), ('E-.05', a, 'face', -1), ('E-.05', a, 'look', None)]
        s.shot('MCU', on=[a, b], cam='HC-CAM-018', pre=1.15, post=1.15 if i < len(loi) - 1 else .9, lines=[cau((a, q), vol=.55)], do=do)
    s.shot('MLS', on=K, cam='HC-CAM-018', dur=4.6, pre=2.6 if gac else .8, post=1.3, lines=[cau((K[-1], nga))] if nga else [],
           do=[*([(0, 'GAC', 'move', 2300, dict(speed=1.7, gait='HC-MOT-017'))] if gac else []), *((.35 + .06 * i, k, 'gesture', 'HC-MOT-072', dict(amp=.9)) for i, k in enumerate(K[:-1])),
               (0, K[-1], 'look', K[-2]), *((2.7 + .08 * i, k, 'look', K[-1]) for i, k in enumerate(K[:-1]))])
    return s


@asset('HC-TPL-016', 'Mẫu cảnh hai lời khai, hai lớp hình chồng', era='CQ', deps=('HC-CHR-049', 'HC-CHR-050', 'HC-CHR-056', 'HC-BG-041', 'HC-PRP-020', 'HC-MOT-008', 'HC-MOT-016', 'HC-MOT-031', 'HC-MOT-032', 'HC-MOT-061', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-033'),
       basis='cùng một khung đặt cho hai người khai: lời kể thành bóng trên vách sau lưng, lần thứ hai bóng khác đi đúng một chỗ',
       demo=dict(khai=[dict(loi=['Mưa to. Không ai ra khỏi lều.'], bong=[1]), dict(loi=['Có người ra. Dắt theo con ngựa.'], bong=[2])], hoi='Vậy ai trong hai người nhớ nhầm?'))
def hai_loi_khai(khai, id='T16', bg='HC-BG-041', look='cq_dem_vay', nhan=(('A', 'HC-CHR-049'), ('B', 'HC-CHR-050')), ghi=('LAI', 'HC-CHR-056'), x=560, x_ghi=1500, ngoi='HC-MOT-008', ban='HC-PRP-020', bong='HC-VFX-033', bong_opts=None,
                 rong=660, hoi=None, bg_opts=None, space='room'):
    """khai: mỗi người một dict(loi=[câu...], bong=[hình của từng câu]); hình là 0, 1, 2 của HC-VFX-033, hoặc dict(id=..., opts) để dùng hiệu ứng khác, gốc giữa mép dưới màn.
    rong: bề ngang màn bóng treo giữa hai người. ghi: người ghi lời khai, tay dừng khi hai bản không khớp; ngoi, ban: dáng ngồi và bàn của người ấy. hoi: câu người ghi hỏi, có thể bỏ."""
    s = Canh(id, 'Hai lời khai', bg, look, bg_opts if bg_opts is not None else dict(HC_BG_041=dict(bong=0)).get(bg.replace('-', '_')), space)
    x_bong, y_bong = (x + x_ghi) / 2 - 30, s.san - 190
    W = [s.nguoi((k, c, x), 1, NGHE_, hidden=i > 0) for i, (k, c) in enumerate(nhan)]
    L = s.nguoi((ghi[0], ghi[1], x_ghi), -1, ngoi)
    if ban:
        s.prop(ban, x_ghi - 165, z=20)
    may = ((x + x_ghi) / 2 - 10, s.san - 268, 1.56)
    for i, (k, kh) in enumerate(zip(W, khai)):
        doi = [(-.02, W[i - 1], 'hide'), (-.02, k, 'show')] if i else []
        s.shot('AT', at=may, cam='HC-CAM-001', cam_opts=dict(amount=.05), lines=[cau((k, q)) for q in kh['loi']], pre=.9, post=1.0, gap=.6,
               do=[*doi, (-.4, k, 'look', L), *((f'L{j}', L, 'gesture', 'HC-MOT-031') for j in range(len(kh['loi'])))])
        S = len(s.d['shots']) - 1
        for j, h in enumerate(kh['bong']):
            t0, t1 = f'S{S}+{.25 + sum(do_dai(q) + .6 for q in kh["loi"][:j]):.2f}', (f'S{S + 1}' if j == len(kh['bong']) - 1 else f'S{S}+{.25 + sum(do_dai(q) + .6 for q in kh["loi"][:j + 1]):.2f}')
            if isinstance(h, dict):
                h = dict(h)
                s.vfx(h.pop('id'), x_bong, y_bong, z=-200, t0=t0, t1=t1, **h)
            else:
                s.vfx(bong, x_bong, y_bong, z=-200, scale=rong / 1000, t0=t0, t1=t1, doi=((9., 9.), (-1., 9.), (-1., -1.))[h], **(bong_opts or {}))
    s.shot('MCU', on=[L], cam='HC-CAM-018', pre=1.7, post=.9, dur=3.2, lines=[cau((L, hoi))] if hoi else [],
           do=[(-.02, L, 'gesture', 'HC-MOT-032'), (.5, L, 'emo', 'HC-MOT-061'), (1.3, L, 'look', W[-1])])
    return s


# ================================================================ 017–020
@asset('HC-TPL-017', 'Mẫu cảnh đếm ngày chờ, cùng một khung hình đổi ánh sáng', era='CQ', deps=('HC-CHR-045', 'HC-CHR-050', 'HC-CHR-057', 'HC-BG-010', 'HC-MOT-007', 'HC-MOT-016', 'HC-MOT-017', 'HC-MOT-059', 'HC-CAM-018', 'HC-VFX-013', 'HC-VFX-098'),
       basis='máy đóng đinh không cắt; mỗi đêm là một cái chớp tối, mọi thay đổi xảy ra trong lúc tối, ngày sau ngắn hơn ngày trước cho tới ngày có người đến',
       demo=dict(ngay=[dict(qua='HC-CHR-045/6', loi='Nó bảo xong mùa là về.'), dict(dang='HC-MOT-007', qua='HC-CHR-045/8'), dict(dang='HC-MOT-007'), dict(dang='HC-MOT-016')], den=('CON', 'HC-CHR-057/0', 'Mẹ đứng đây từ bao giờ thế?')))
def dem_ngay(ngay, id='T17', bg='HC-BG-010', look='cq_ngay_gio', cho=('ME', 'HC-CHR-050', 830), den=None, dap=None, vach=(1090, 520, 350, 190), so=24, dai=4.2, giam=.62, nhin=1, mau='#efe6d2', zoom=1.62, bg_opts=None, space='yard'):
    """ngay: mỗi ngày một dict(dang=tư thế người chờ, qua=mã người đi ngang, loi=câu người chờ nói, vat=[(mã đạo cụ, x, {tùy chọn}), ...] chỉ có mặt trong ngày ấy).
    dai: số giây của ngày đầu, mỗi ngày sau nhân với giam (không ngắn hơn 1,3 giây). den: (khóa, mã, lời) người cuối cùng dừng lại; dap: câu đáp của người chờ. vach: (x, y, rộng, cao) khoảng vách ghi vạch đếm, None để bỏ; so: tổng số vạch.
    nhin: 1 nếu người chờ nhìn về bên phải."""
    s = Canh(id, 'Đếm ngày chờ', bg, look, bg_opts, space)
    C = s.nguoi(cho, nhin, (ngay[0].get('dang') or NGHE_))
    x, dd, T = s.o(C)[0], [], 0.
    for i, d in enumerate(ngay):
        n = max(1.3, dai * giam ** i, (do_dai(d['loi']) + 1.6) if d.get('loi') else 0)
        dd.append((T, n))
        T += n
    do, keys, lines, lap = [], [(0., .12), (.55, 1.)], [], 0
    for i, ((t, n), d) in enumerate(zip(dd, ngay)):
        if i:
            do += san(C, d.get('dang') or NGHE_, at=t)
        if d.get('qua'):
            q = s.nguoi((f'Q{i}', d['qua'], -330 if nhin > 0 else 2250), nhin, NGHE_, z=40 if i % 2 else -40, hidden=True)
            do += [(t + .05, q, 'show'), (t + .05, q, 'move', 2300 if nhin > 0 else -400, dict(speed=2620 / max(1.1, n - .3) / 330, gait='HC-MOT-017')), (t + n - .02, q, 'hide'), (t + .45, C, 'look', q), (t + n * .62, C, 'look', (x + 900 * nhin, s.san - 330))]
        for v in d.get('vat', ()):
            s.prop(v[0], s.cho(v[1]), t0=t, t1=t + n, **(v[2] if len(v) > 2 else {}))
        keys += [(t + n - .5, 1.), (t + n - .06, .0), (t + n + .06, .0), (t + n + .45, 1.)]
    if den:
        k = s.nguoi((den[0], den[1], x + 1250 * nhin), -nhin, NGHE_)
        v = (1250 - 215) / 330 / 2.6
        do += [(T + .2, k, 'move', x + 215 * nhin, dict(speed=v, gait='HC-MOT-017')), (T + .9, C, 'look', k), (T + 1.3, C, 'emo', 'HC-MOT-059'), (T + 2.2, k, 'look', C)]
        lines = [cau((den[0], den[2]))] + ([cau((C, dap))] if dap else [])
    dau = next((i for i, d in enumerate(ngay) if d.get('loi')), None)
    s.shot('AT', at=(x + 250 * nhin, s.san - 235, zoom), cam='HC-CAM-018', dur=T + .1, pre=(dd[dau][0] + .9) if dau is not None else .5, post=.1, lines=[cau((C, ngay[dau]['loi']))] if dau is not None else [], do=do)
    cuoi = 3.2 + sum(do_dai(q[1]) + .5 for q in lines) + .9 if den else 1.4
    s.shot('AT', at=(x + 250 * nhin, s.san - 235, zoom), cam='HC-CAM-018', dur=cuoi, pre=3.1, post=.9, gap=.5, lines=lines)
    s.vfx('HC-VFX-013', 0, 0, screen=True, opts=dict(keys=tuple(keys), x=960, y=60, reach=2300, c='#fff0d0', dark='#070a16'))
    if vach:
        s.vfx('HC-VFX-098', 0, 0, z=-450, vung=vach, so=so, tu=.4, het=T, c=mau, co=.52)
    return s


@asset('HC-TPL-018', 'Mẫu cảnh mở bằng ngày tháng lùi dần', era='MED', deps=('HC-CHR-018', 'HC-CHR-022', 'HC-CHR-023', 'HC-CHR-024', 'HC-BG-017', 'HC-PRP-056', 'HC-MOT-008', 'HC-MOT-054', 'HC-MOT-062', 'HC-MOT-079', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-013'),
       basis='đếm ngược: một mâm cơm khóa khung, mỗi lần lùi ngày thì thêm một người, thêm cơm, thêm sáng; rồi cắt thẳng về hôm nay chỉ còn một người',
       demo=dict(lui=[('Rằm tháng Chạp', 1, None), ('Mồng một tháng Mười', 2, None), ('Tháng Tám, trước hôm nhập ngũ', 4, ('CHA', 'Năm nay lúa tốt, ăn thêm đi con.'))], cuoi='Nay tôi vẫn bày đủ bát.'))
def ngay_lui(lui, id='T18', bg='HC-BG-017', look='cq_som_mai', quanh=(('ME', 'HC-CHR-023', -1), ('CHA', 'HC-CHR-022', 1), ('ANH', 'HC-CHR-024', 2), ('BE', 'HC-CHR-018', -2)), x=960, mam='HC-PRP-056', mam_opts=None, ngoi='HC-MOT-008', dang=None,
             cuoi=None, bg_opts=None, gian=235, lap=2.2, space='room'):
    """lui: từ gần tới xa, mỗi mốc (chữ ngày tháng, số người có mặt, câu thoại (khóa, lời) hoặc None). Người có mặt lấy theo thứ tự trong quanh; người đầu là người còn lại hôm nay.
    quanh: (khóa, mã, chỗ): chỗ âm là bên trái mâm, dương là bên phải, 1 gần 2 xa. mam_opts: hàm nhận tỉ lệ người có mặt 0..1 trả tùy chọn của đạo cụ mam. cuoi: câu nói khi trở về hôm nay."""
    s = Canh(id, 'Ngày tháng lùi dần', bg, look, dict(dict(mam=False) if bg == 'HC-BG-017' else {}, **(bg_opts or {})), space)
    K = [s.nguoi((k, c, x + (1 if p > 0 else -1) * (gian * abs(p) - (gian * .28 if abs(p) > 1 else 0))), 1 if p < 0 else -1, dang or ngoi, z=-30 if abs(p) > 1 else 10, hidden=i > 0) for i, (k, c, p) in enumerate(quanh)]
    N = len(K)
    opt = mam_opts or (lambda u: dict(long_='dung' if u < .3 else None, com=tuple(1. if j < round(u * 5) else .0 for j in range(5)), hoi=u > .5, bui=max(0., .8 - u)))
    may = dict(at=(x, s.san - 235, 1.72), cam='HC-CAM-018')
    truoc, keys, T = 1, [], 0.
    for i, (chu, n, noi) in enumerate(lui):
        do = [(-.02, k, 'show') for k in K[truoc:n]] + [(-.3, k, 'look', (x, s.san - 60)) for k in K[:n]] + ([(.5, k, 'gesture', 'HC-MOT-079') for k in K[1:n]] if n > 2 else []) + [(-.3, k, 'emo', 'HC-MOT-062') for k in K[:n] if n > 1]
        d = lap if not noi else lap + do_dai(noi[1]) + .6
        s.shot(**{'frame': 'AT', **may}, dur=d, pre=1.5, post=.6, lines=[cau(noi)] if noi else [], do=do)
        s.text(chu, f'S{i}+.05', f'S{i + 1}-.02', x=960, y=140, size=76, fade=.12, c=GIAY)
        u = (n - 1) / max(1, N - 1)
        s.prop(mam, x, z=40, t0=f'S{i}', t1=f'S{i + 1}', **opt(u))
        keys += [(T, .62 + .38 * u), (T + d - .02, .62 + .38 * u)]
        T, truoc = T + d, n
    s.shot(**{'frame': 'AT', **may}, dur=1.7, do=[*((-.02, k, 'hide') for k in K[1:]), (-.02, K[0], 'emo', 'HC-MOT-054'), (.3, K[0], 'look', (x, s.san - 60))])
    s.shot('MCU', on=[K[0]], cam='HC-CAM-001', cam_opts=dict(amount=.07), dur=2.6, pre=.9, post=1.2, lines=[cau((K[0], cuoi))] if cuoi else [], do=[(.2, K[0], 'look', K[1])])
    s.prop(mam, x, z=40, t0=f'S{len(lui)}', **opt(0.))
    s.vfx('HC-VFX-013', 0, 0, screen=True, opts=dict(keys=(*keys, (T, .55), (T + 60, .55)), x=960, y=430, reach=1500, c='#ffcf8a', dark='#0a0814'))
    return s


@asset('HC-TPL-019', 'Mẫu cảnh một sự việc thấy bằng mắt rồi nghe bằng tai', era='MED', deps=('HC-CHR-066', 'HC-CHR-153', 'HC-CHR-160', 'HC-BG-051', 'HC-MOT-004', 'HC-MOT-009', 'HC-MOT-016', 'HC-MOT-019', 'HC-MOT-048', 'HC-MOT-057', 'HC-MOT-064', 'HC-MOT-199', 'HC-MOT-234', 'HC-CAM-006', 'HC-CAM-018', 'HC-VFX-002', 'HC-VFX-013', 'HC-VFX-036'),
       basis='ba lần cùng một khung: mắt sợ nên thấy người to gấp rưỡi trong sương; tai nghe ra từng tiếng gậy, tiếng dép; đèn lên thì họ nhỏ như thường và đứng đúng chỗ tiếng phát ra',
       demo=dict(so=('Có ma! Hai con!', 'Thử nhắm mắt lại xem nào.'), tieng=[('Tiếng gậy tre.', 0), ('Dép mòn một bên.', 0), ('Vải ướt nhỏ giọt.', 1)], chao=(0, 'Khuya rồi còn ngồi đây à cháu?')))
def mat_roi_tai(so, tieng, id='T19', bg='HC-BG-051', look='cq_dem_vay', nguoi=('BE', 'HC-CHR-066'), ngoi='HC-MOT-009', nhac='ONG', chao=None, giua=990,
                la=(('A', 'HC-CHR-160', 'HC-MOT-004'), ('B', 'HC-CHR-153/4', 'HC-MOT-016')), to=1.42, mu='#26314a', den='#ffcf8a', bg_opts=None, space='outdoor'):
    """so: câu của người sợ, và (có thể bỏ) câu nhắc của giọng ngoài hình `nhac`. la: hai người lạ, người đầu đi tới, người sau đứng yên. Đúng hai người vì dáng vẽ bằng tiếng trong HC-VFX-036 đứng cố định.
    tieng: từng câu nghe được, kèm 0 hoặc 1 là người phát ra tiếng. chao: (0 hoặc 1, câu chào) khi đèn lên. giua: giữa khung; mu: màu tối của sương; den: màu ánh đèn cuối cảnh."""
    s = Canh(id, 'Thấy bằng mắt rồi nghe bằng tai', bg, look, bg_opts, space)
    z = 1.56                                                    # khung khớp với HC-VFX-036: người nghe ở 420, người đi 1180→1470, người đứng 1690, chân ở 905 trên màn
    W = lambda X: giua + (X - 960) / z
    may, dich = (giua, s.san - 365 / z, z), (W(1470), W(1690))
    N = s.nguoi((nguoi[0], nguoi[1], W(420)), 1)
    ma_ = [s.nguoi((k + '_ma', c, dich[i] - (120 if i == 0 else 0), b), -1, scale=to, z=-60 - 10 * i) for i, (k, c, b) in enumerate(la)]
    that = [s.nguoi((k, c, dich[i], b), -1, hidden=True, z=-40 + 10 * i) for i, (k, c, b) in enumerate(la)]
    s.shot('MCU', on=[N], cam='HC-CAM-006', cam_opts=dict(amount=.6), pre=.6, post=.4, lines=[cau((N, so[0]))], do=[(-.4, N, 'emo', 'HC-MOT-057'), (-.3, N, 'look', ma_[0]), (.1, N, 'gesture', 'HC-MOT-048', dict(dur=1.4)), *((-.02, k, 'hide') for k in ma_)])
    s.shot('AT', at=may, cam='HC-CAM-006', cam_opts=dict(amount=.7), dur=3.2, pre=1.6, post=.5, lines=[cau((nhac, so[1]))] if len(so) > 1 else [],
           do=[*san(N, ngoi), *((-.02, k, 'show') for k in ma_), (-.02, ma_[0], 'move', W(1180), dict(speed=.22, gait='HC-MOT-019')), ('E-.3', N, 'emo', 'HC-MOT-064')])
    hits, t = [], .7
    for q, i in tieng:
        hits.append((t + .15, 1180 + 145 * min(2, len(hits)) if i == 0 else 1690, 905))
        t += do_dai(q) + .85
    s.shot('AT', at=may, cam='HC-CAM-018', pre=.7, post=.9, gap=.85, lines=[cau((N, q), vol=.7) for q, _ in tieng], do=[(-.02, k, 'hide') for k in ma_])
    s.vfx('HC-VFX-036', 0, 0, z=90, screen=True, t0='S2-.45', t1='S3', hits=tuple(hits), dark=.95)
    k = that[chao[0] if chao else 0]
    s.shot('AT', at=may, cam='HC-CAM-018', dur=3.4, pre=1.1, post=1.2, lines=[cau((k, chao[1]))] if chao else [],
           do=[*((-.02, q, 'show') for q in that), *((-.4, q, 'look', N) for q in that), (.4, k, 'gesture', 'HC-MOT-199'), (-.02, N, 'look', k), (.9, N, 'emo', 'HC-MOT-234')])
    s.vfx('HC-VFX-002', may[0], s.san + 20, z=80, t0='S1', t1='S2', h=560, density=.9, speed=40., c='#8fa0c4', under=160)
    s.vfx('HC-VFX-002', may[0], s.san + 10, z=-80, t0='S1', t1='S2', h=640, density=.8, speed=-30., c='#8fa0c4', under=60)
    s.vfx('HC-VFX-013', 0, 0, screen=True, t0='S0', t1='S2', opts=dict(keys=((0, .6), (90, .6)), x=700, y=300, reach=1100, c='#9fb4e8', dark=mu))
    s.vfx('HC-VFX-013', 0, 0, screen=True, t0='S3', opts=dict(keys=((0, .0), (.5, 1.), (90, 1.)), x=1150, y=430, reach=1900, c=den, dark=mu))
    return s


@asset('HC-TPL-020', 'Mẫu cảnh một vết ố mở ra một chuyện nhỏ', era='MED', deps=('HC-CHR-069', 'HC-CHR-071', 'HC-BG-032', 'HC-PRP-075', 'HC-MOT-016', 'HC-MOT-027', 'HC-MOT-037', 'HC-MOT-048', 'HC-MOT-061', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-018', 'HC-VFX-019'),
       basis='trang giấy là sân khấu: vết ố loang đủ to thì người bé bằng ngón tay hiện ra trong lòng vết, cãi nhau xong thì để lại đúng vết ấy',
       demo=dict(trang=['Chương ba, nói về đường đi của sao.', 'Sao hôm và sao mai vốn là một.'], loi=[('THAY', 'Ai lại đặt bát súp lên sách?'), ('TRO', 'Con đánh dấu trang thôi mà.')], ket='Vậy ra vết này là súp đậu.', vat=('HC-PRP-075', dict(goc=False, hoi=.6, do=dict(day_=0., hoi=0.)))))
def vet_o(trang, loi, id='T20', bg='HC-BG-032', look='med_lang_chieu', hai=(('THAY', 'HC-CHR-071'), ('TRO', 'HC-CHR-069')), ket=None, nguoi_doc='DOC', vet=(1180, 690), rong=820, mau=('#7a5428', '#b98a4c'), nho=.58, vat=None, muc='#3a2a20', bg_opts=None, space='room'):
    """trang: vài dòng chữ có sẵn trên trang. loi: chuyện của hai người trong vết ố. ket: câu người đọc thời nay nói khi nhìn lại vết. vet: tâm vết trên trang; rong: bề ngang vết; mau: (đậm, nhạt). vat: (mã đạo cụ, {tùy chọn}) nhỏ đặt giữa hai người, thứ đã làm ra vết ố; khóa do trong tùy chọn: {tham số của đạo cụ lúc đã đổ hết}."""
    s = Canh(id, 'Một vết ố mở ra một chuyện nhỏ', bg, look, bg_opts, space)
    vx, vy = vet
    a, b = (s.nguoi((k, c, vx + 14 + d * rong * .125), -1 if d > 0 else 1, y=vy + rong * .17, scale=nho, hidden=True) for (k, c), d in zip(hai, (-1, 1)))
    yb, xb, may = vy + rong * .17, vx + rong * .035, (vx, vy + 22, 2.35)
    s.shot('AT', at=(960, 540, 1.0), cam='HC-CAM-018', dur=2.6)
    s.shot('AT', at=may, cam='HC-CAM-001', cam_opts=dict(amount=.06), pre=.7, post=.35, lines=[cau(loi[0])],
           do=[(-.02, a, 'show'), (-.02, b, 'show'), (-.4, a, 'look', (xb, yb - 20)), (-.4, b, 'look', a), (.1, a, 'emo', 'HC-MOT-061'), ('L0-.1', a, 'look', b), ('L0', a, 'gesture', 'HC-MOT-027'), ('L0e-.1', b, 'gesture', 'HC-MOT-048')])
    if vat:                                                     # khung chèn mở bằng đầu cỡ máy, nên lúc bát đổ không lệch dù câu thoại dài ngắn
        s.shot('AT', at=(xb + 6, yb - 34, 5.4), cam='HC-CAM-018', dur=1.7, do=[(-.02, b, 'set', s.tay(b, ('n', xb + 34, yb - 38)), dict(fade=.01)), (.34, b, 'set', s.tay(b, ('n', xb + 78, yb - 92)), dict(fade=.16)), (.3, a, 'look', (xb, yb)), (-.02, b, 'look', (xb, yb))])
        d = f'S{len(s.d["shots"]) - 1}'
        op = dict(vat[1]) if len(vat) > 1 else {}
        co_, do_ = nho * op.pop('scale', .8), op.pop('do', {})
        for t0, t1, q, dx in (('S1', d + '+.34', 0, 0), (d + '+.34', d + '+.42', -26, -5), (d + '+.42', d + '+.5', -58, -13), (d + '+.5', d + '+.62', -100, -24), (d + '+.62', 'E', -84, -20)):
            s.prop(vat[0], xb + dx, yb - (0 if q == 0 else 7), z=10, scale=co_, rot=q, t0=t0, t1=t1 if t1 != 'E' else None, **{**op, **(do_ if abs(q) > 45 else {})})
        s.vfx('HC-VFX-018', xb - rong * .10, yb + rong * .02, z=-150, w=rong * .34, h=rong * .13, grow=1.5, t0=d + '+.46', drops=((.72, .5, 1.2, 0.), (.45, .55, 1., .12), (.24, .5, .7, .3)), c=mau[0], wash=mau[0], paper=None)
    s.shot('AT', at=(vx + rong * .07, vy + 14, 3.0), cam='HC-CAM-018', dur=None if loi[1:] else 1.5, pre=.45, post=.75, lines=[cau(q) for q in loi[1:]],
           do=[(-.02, b, 'set', dict(nw=0.), dict(fade=.01)), (-.3, a, 'look', b), (-.3, b, 'look', a), *([('L0', b, 'gesture', 'HC-MOT-037'), ('L0e+.05', a, 'look', (xb, yb)), ('L0e+.2', b, 'look', (xb, yb))] if loi[1:] else [(.05, a, 'look', 'cam'), (.25, b, 'look', 'cam')])])
    s.shot('AT', at=(960, 540, 1.0), cam='HC-CAM-018', dur=2.0, pre=.5, post=.7, lines=[cau((nguoi_doc, ket))] if ket else [], do=[(-.02, a, 'hide'), (-.02, b, 'hide')])
    cuoi = f'S{len(s.d["shots"]) - 1}'
    for v in (*s.d['props'], *s.d['vfx']):                       # sang trang giấy bây giờ thì chỉ còn vết, không còn bát
        v['t1'] = v['t1'] or cuoi
    s.vfx('HC-VFX-019', 330, 330, z=-300, lines=list(trang), size=66, gap=1.6, speed=400., pause=0., c=muc, halo=0.)
    s.vfx('HC-VFX-018', vx, vy, z=-200, w=rong, h=rong * .70, grow=2.8, drops=((.5, .5, 1.2, .15), (.30, .52, 1., .35), (.70, .48, 1., .3), (.12, .26, .28, .9)), c=mau[0], wash=mau[1], paper=None)
    return s


# ================================================================ 021–024
@asset('HC-TPL-021', 'Mẫu cảnh đoàn người đi ngang đường chân trời', era='MED', deps=('HC-CHR-073', 'HC-CHR-074', 'HC-CHR-075', 'HC-BG-057', 'HC-MOT-016', 'HC-MOT-017', 'HC-MOT-018', 'HC-MOT-043', 'HC-MOT-060', 'HC-MOT-062', 'HC-CAM-018'),
       basis='đoàn không bao giờ dừng: khung rất rộng để người chỉ là chấm nhỏ, một chấm tụt lại, một chấm khác quay về; chỉ một câu nói cho cả cảnh',
       demo=dict(loi='Đi cạnh tôi. Đừng nhìn mặt trời.'))
def chan_troi(loi, id='T21', bg='HC-BG-057', look='med_lang_chieu', doan=('HC-CHR-074', 'HC-CHR-073', 'HC-CHR-075'), so=13, tut=('EM', 'HC-CHR-074'), ve=('BAC', 'HC-CHR-073'), y=868, co=.31, may=(960, 640, 1.0), huong=1, dap=None, bg_opts=None, suong=None, space='outdoor'):
    """loi: câu của người quay lại đón người tụt sau; dap: câu đáp, có thể bỏ. doan: mã người trong đoàn, so: số người. y, co: mặt đất và cỡ người ở đường chân trời của bối cảnh; may: khung toàn (x, y, zoom).
    huong: 1 đoàn đi sang phải, -1 sang trái. suong: màu sương đất phủ chân trời, None để bỏ."""
    s = Canh(id, 'Đoàn người ngang chân trời', bg, look, bg_opts if bg_opts is not None else (dict(doan=False) if bg == 'HC-BG-057' else {}), space)
    f, cx, nua = huong, may[0], 960 / may[2]
    yc = y - 400 * co - 184                                     # cú cận đặt máy cao hơn mọi chỏm đầu của đoàn xa
    for (k, c), x0 in ((tut, cx - f * nua * .62), (ve, cx - f * nua * .22)):
        s.nguoi((k, c, x0), f, 'HC-MOT-016', y=y, scale=co, z=-300)
        s.nguoi((k + '_gan', c, 960 + (-165 if k == tut[0] else 165) * f), f if k == tut[0] else -f, 'HC-MOT-016', y=s.san + 390 - y + yc, scale=1.5, hidden=True)
    A, B = tut[0], ve[0]
    s.crowd(doan, so, cx - f * nua * .12 if f > 0 else cx - nua * 1.5, cx + nua * 1.5 if f > 0 else cx + f * -nua * .12, y - 3, y + 3, ['HC-MOT-017'], faces=f, seed=5, s0=co * .96, s1=co * 1.04, drift=26. * f, dim=0.)
    s.shot('AT', at=may, cam='HC-CAM-018', dur=4.4, do=[(0, A, 'move', cx - f * nua * .40, dict(speed=.55, gait='HC-MOT-018')), (0, B, 'move', cx + f * nua * .02, dict(speed=1.05, gait='HC-MOT-017')), ('E-1.2', B, 'face', -f), ('E-1.1', B, 'look', A)])
    s.shot('AT', at=(960, yc, 3.0), cam='HC-CAM-018', pre=1.0, post=1.1, gap=.7, lines=[cau((B + '_gan', loi))] + ([cau((A + '_gan', dap))] if dap else []),
           do=[*((-.02, k, 'hide') for k in (A, B)), *((-.02, k + '_gan', 'show') for k in (A, B)), (-.4, A + '_gan', 'look', B + '_gan'), (-.4, B + '_gan', 'look', A + '_gan'), (-.4, A + '_gan', 'emo', 'HC-MOT-060'), ('L0', B + '_gan', 'emo', 'HC-MOT-062'), ('L0+.2', B + '_gan', 'gesture', 'HC-MOT-043')])
    hen = cx - f * nua * .30
    s.shot('AT', at=may, cam='HC-CAM-018', dur=4.4,
           do=[*((-.02, k + '_gan', 'hide') for k in (A, B)), *((-.02, k, 'show') for k in (A, B)), (-.05, A, 'move', hen, dict(dur=.02)), (-.05, B, 'move', hen + f * 58, dict(dur=.02)), (-.01, B, 'face', f),
               (.1, A, 'move', cx + f * nua * .34, dict(speed=.95, gait='HC-MOT-017')), (.1, B, 'move', cx + f * nua * .34 + f * 58, dict(speed=.95, gait='HC-MOT-017'))])
    if suong:
        s.vfx('HC-VFX-002', cx, y + 40, z=-310, h=120, density=.5, c=suong, under=90)
    return s


@asset('HC-TPL-022', 'Mẫu cảnh lặp cùng thoại đổi nghĩa', era='MED', deps=('HC-CHR-076', 'HC-CHR-077', 'HC-BG-060', 'HC-MOT-016', 'HC-MOT-030', 'HC-MOT-037', 'HC-MOT-041', 'HC-MOT-044', 'HC-MOT-052', 'HC-MOT-054', 'HC-MOT-057', 'HC-MOT-058', 'HC-CAM-023', 'HC-VFX-040'),
       basis='ba lần kể: đúng từng chữ, đúng khung, đúng đường máy; chỉ nét mặt, cử chỉ, quãng im và màu phim đổi nên câu cũ mang nghĩa khác',
       demo=dict(loi=[('THAY', 'Ai xây bức tường này?'), ('TRO', 'Con không nhớ nữa.')]))
def lap_thoai(loi, id='T22', bg='HC-BG-060', look='med_lang_chieu', hai=(('THAY', 'HC-CHR-076'), ('TRO', 'HC-CHR-077')), x=830, cach=300, lan=None, sac=(1, 0, 2), bg_opts=None, cuoi=None, space='room'):
    """loi: các câu, lặp nguyên văn mỗi lần kể. lan: mỗi lần kể một dict(mat={khóa: mã cảm xúc}, tay={số câu: (khóa, mã cử chỉ)}, nhin=(khóa, ...) những người nhìn thẳng vào nhau, im=giây im giữa hai câu, gan=thu hẹp khoảng cách).
    sac: màu phim của HC-VFX-040 cho từng lần (0 đỏ, 1 nâu, 2 xanh, None giữ nguyên). cuoi: câu chỉ có ở lần cuối, (khóa, lời)."""
    s = Canh(id, 'Lặp cùng thoại đổi nghĩa', bg, look, bg_opts, space)
    A, B = s.nguoi((*hai[0], x), 1, NGHE_), s.nguoi((*hai[1], x + cach), -1, NGHE_)
    lan = lan or [dict(mat={A: 'HC-MOT-052', B: 'HC-MOT-052'}, tay={1: (B, 'HC-MOT-044')}, nhin=(A, B), im=.35),
                  dict(mat={A: 'HC-MOT-058', B: 'HC-MOT-057'}, tay={0: (A, 'HC-MOT-030'), 1: (B, 'HC-MOT-037')}, nhin=(A,), im=.8),
                  dict(mat={A: 'HC-MOT-054', B: 'HC-MOT-054'}, tay={1: (B, 'HC-MOT-041')}, nhin=(), im=1.7)]
    for i, q in enumerate(lan):
        het = i == len(lan) - 1
        them = [cuoi] if cuoi and het else []
        do = [(-.4, k, 'emo', m) for k, m in q['mat'].items()] + [(-.4, k, 'look', (B if k == A else A) if k in q.get('nhin', ()) else (x + cach / 2 + (700 if k == A else -700), s.san - 60)) for k in (A, B)]
        do += [(f'L{j}', k, 'gesture', m) for j, (k, m) in q.get('tay', {}).items()]
        if het:
            do += [('E-1.3', B, 'look', A), ('E-.8', A, 'look', B)]
        s.shot('AT', at=(x + cach / 2, s.san - 232, 2.2), cam='HC-CAM-023', cam_opts=dict(amount=.55, lan=3 if het else 1, lech=2.2), pre=.95, post=1.9 if het else .75, gap=q.get('im', .4), lines=[cau(w) for w in [*loi, *them]], do=do)
        k = sac[i % len(sac)] if sac else None
        if k is not None:
            s.vfx('HC-VFX-040', 0, 0, z=80, screen=True, t0=f'S{i}', t1=f'S{i + 1}' if not het else None, doi=(9., 9.), thu_tu=(k, k, k), amount=.34)
    return s


@asset('HC-TPL-023', 'Mẫu cảnh ghép mảnh, nghĩa cả câu thay đổi', era='MED', deps=('HC-CHR-079', 'HC-BG-061', 'HC-MOT-016', 'HC-MOT-037', 'HC-MOT-052', 'HC-MOT-059', 'HC-MOT-061', 'HC-MOT-062', 'HC-MOT-201', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-013', 'HC-VFX-041'),
       basis='mỗi mảnh ghép thêm thì đọc lại cả câu từ đầu; hai người đứng hai bên nhìn cùng một chỗ, mặt đổi theo nghĩa mới trước khi ai kịp nói',
       demo=dict(manh=['Đêm qua em nhớ anh', 'quên nồi trên bếp lửa', 'nên sáng nay ăn nguội']))
def ghep_manh(manh, id='T23', bg='HC-BG-061', look='med_lang_chieu', trai=('CHI', 'HC-CHR-079/0'), phai=('EM', 'HC-CHR-079/1'), doc=None, mat=('HC-MOT-062', 'HC-MOT-059', 'HC-MOT-061'), tay=(None, 'HC-MOT-201', 'HC-MOT-037'), ket=None, vo_cay=True, muc='#fff1d6', bg_opts=None, x=960, to=2.3, space='outdoor'):
    """manh: hai hoặc ba mẩu chữ, mỗi mẩu tối đa khoảng 20 chữ cái. vo_cay: chữ khắc vỏ bạch dương, mảnh hai bén lửa, mảnh ba kết băng (hợp Novgorod); False thì chữ viết tay màu `muc`, dùng cho thời khác. doc: khóa giọng đọc, mặc định là người bên trái. mat, tay: vẻ mặt và cử chỉ của hai người sau từng mảnh. ket: (khóa, câu) nói sau cùng."""
    s = Canh(id, 'Ghép mảnh, nghĩa đổi', bg, look, bg_opts, space)
    A, B = s.nguoi((*trai, x - 700), 1, NGHE_, y=s.san + 175 * to, scale=to), s.nguoi((*phai, x + 700), -1, NGHE_, y=s.san + 175 * to, scale=to)
    cy = 455
    for i in range(len(manh)):
        cau_day = ' '.join(manh[:i + 1])
        s.shot('AT', at=(x, 540, 1.0), cam='HC-CAM-018', pre=1.55, post=1.5, lines=[cau((doc or A, cau_day + ('...' if i < len(manh) - 1 else '.')))],
               do=[*((-.4 if i == 0 else 0, k, 'look', (x, cy + (i - 1) * 180)) for k in (A, B)), *(('L0e-.15', k, 'emo', mat[i % len(mat)]) for k in (A, B)), *([('L0e', B, 'gesture', tay[i])] if i < len(tay) and tay[i] else []), ('E-.7', A, 'look', B), ('E-.6', B, 'look', A)])
        if vo_cay:
            s.vfx('HC-VFX-041', x, cy, z=60, scale=1.12, t0=f'S{i}', t1=f'S{i + 1}', manh=tuple(manh[:i + 1]), starts=tuple([-9.] * i + [.15]))
    s.shot('MCU', on=[A, B], cam='HC-CAM-001', cam_opts=dict(amount=.05), dur=2.6, pre=.9, post=1.1, lines=[cau(ket)] if ket else [],
           do=[(-.02, A, 'move', x - 210, dict(dur=.01)), (-.02, B, 'move', x + 210, dict(dur=.01)), (-.01, A, 'face', 1), (-.01, B, 'face', -1), (-.02, A, 'look', B), (-.02, B, 'look', A), (.6, B, 'emo', 'HC-MOT-052')])
    s.vfx('HC-VFX-013', 0, 0, screen=True, t0='S0', t1=f'S{len(manh)}', opts=dict(keys=((0, .62), (90, .62)), x=960, y=470, reach=1500, c='#ffe0b0', dark='#0c0a10'))
    for i, q in enumerate([] if vo_cay else manh):              # sau lớp tối để chữ không bị xỉn
        s.vfx('HC-VFX-019', x, cy + (i - (len(manh) - 1) / 2) * 190 - 60, z=60, t0=f'S{i}+.1', t1=f'S{len(manh)}', lines=[q], size=112, speed=len(q) / 1.3, c=muc, halo=.8, align='center')
    return s


@asset('HC-TPL-024', 'Mẫu cảnh khám bệnh, ghế đối mặt, ba người chứng', era='MED', deps=('HC-CHR-082', 'HC-CHR-083', 'HC-CHR-084', 'HC-BG-029', 'HC-PRP-019', 'HC-PRP-109', 'HC-MOT-005', 'HC-MOT-010', 'HC-MOT-037', 'HC-MOT-056', 'HC-MOT-057', 'HC-MOT-088', 'HC-MOT-235', 'HC-CAM-018'),
       basis='lệ khám ở trại phong: người bị khám nhắm mắt, ba lần chạm, ba người chứng đứng sau; khung chỉ ở lại trên mu bàn tay và trên hàng mặt người nghe',
       demo=dict(tra=['Có.', 'Có.', None], ket='Lần thứ ba, tôi chạm hai cái.'))
def kham(tra, id='T24', bg='HC-BG-029', look='med_lang_chieu', thay=('THAY', 'HC-CHR-083'), benh=('JOAN', 'HC-CHR-082'), chung=(('C0', 'HC-CHR-084/4'), ('C1', 'HC-CHR-084/0'), ('C2', 'HC-CHR-084/6')), x=1010, que='HC-PRP-019', dau=(91.3, -11.6), ghe='HC-PRP-109', hoi='Nhắm mắt lại. Thấy gì thì nói.', ket=None, bg_opts=None, space='room'):
    """tra: câu đáp sau từng lần chạm, None là im lặng (đúng ba lượt theo nhịp HC-MOT-088, lượt cuối đầu que gõ hai cái). hoi, ket: câu của người khám trước và sau. chung: người chứng đứng sau, số người tùy ý. ghe: ghế ngồi.
    que: vật chạm tay, mã hoặc (mã, {tùy chọn}); dau: đầu que tính từ chỗ nắm khi que chưa xoay. Que là đạo cụ đặt trong cảnh, bám bàn tay từng khung, để góc que không phụ thuộc cẳng tay: lúc nào cũng nằm dưới cằm người bệnh."""
    s = Canh(id, 'Khám bệnh trước người chứng', bg, look, bg_opts, space)
    c = 148
    for i, q in enumerate(chung):
        s.nguoi((*q, x + (i - (len(chung) - 1) / 2) * 226), 1 if i < len(chung) / 2 else -1, 'HC-MOT-010', y=s.san - 26, z=-120 + i, scale=.97)
    T, J = s.nguoi((*thay, x - c), 1, 'HC-MOT-005', z=2.), s.nguoi((*benh, x + c), -1, 'HC-MOT-005')
    K = [q[0] for q in chung]
    if ghe:
        for t0, t1 in ((None, 'S3'), ('S4', None)):             # khung hàng người chứng không còn ai ngồi thì ghế cũng khuất
            s.prop(ghe, x - c, z=-10, t0=t0, t1=t1)
            s.prop(ghe, x + c, z=-10, flip=True, t0=t0, t1=t1)
    xj, _, hj, _ = s.o(J)
    gan_, xa_ = ((xj - k * hj - d, s.san - v * hj - 5) for k, v, d in ((.255, .437, 9), (.305, .440, 5)))          # mu bàn tay gần và mu bàn tay xa của người bị khám
    dai, lech = math.hypot(*dau), math.degrees(math.atan2(dau[1], dau[0]))
    ma_que, op = (que, {}) if isinstance(que, str) else que

    def cam_(dich, goc, len_=0.):
        """Thế cầm (x nắm, y nắm, góc que) để đầu que nằm trên điểm dich, nhấc len_ px."""
        q = math.radians(goc)
        return dich[0] - dai * math.cos(q) - len_ * .3, dich[1] - dai * math.sin(q) - len_, goc
    cho, nghi = cam_(gan_, 8, 15), (x - c + 62, s.san - 168, -74)
    buoc = [(gan_, 1.0, .20), (gan_, 2.35, .20), (xa_, 3.80, .12), (xa_, 4.34, .20)]                      # (chỗ chạm, giây chạm kể từ S1, giây giữ)
    moc = [(0, cho)]                                                                                     # (khung hình kể từ S1, thế cầm); giữa hai mốc khác thế thì đi êm
    for dich, t, giu in buoc:
        n = round(t * 24)
        moc += [(n - 5, moc[-1][1]), (n, cam_(dich, 18)), (n + round(giu * 24), cam_(dich, 18)), (n + round(giu * 24) + 5, cam_(dich, 8, 15))]

    def dat(p, t0, t1):
        s.prop(ma_que, p[0], p[1], z=1., rot=p[2] - lech, t0=t0, t1=t1, **op)
    tay_ = []
    dat(nghi, None, 'S1-.02'), dat(nghi, 'S4-.02', None)
    for (n0, p0), (n1, p1) in zip(moc, moc[1:]):
        if p0 != p1:
            tay_.append((n0 / 24, T, 'set', s.tay(T, ('f', p1[0], p1[1])), dict(fade=(n1 - n0) / 24)))
        for n in range(n0, n1, 1 if p0 != p1 else max(1, n1 - n0)):
            k = ease((n - n0) / (n1 - n0))
            dat([lerp(a, b, k) for a, b in zip(p0, p1)], f'S1{(n - .5) / 24:+.4f}', f'S1{(n + .5 if p0 != p1 else n1 - .5) / 24:+.4f}')
    dat(moc[-1][1], f'S1{(moc[-1][0] - .5) / 24:+.4f}', 'S3-.02')
    H = xj - .255 * hj, s.san - .437 * hj
    s._cho += san(T, at=-9., kenh={**s.tay(T, ('n', x - c - 34, s.san - 62), ('f', *nghi[:2])), 'hf': 'hold'})
    s.shot('AT', at=(x, s.san - 215, 1.9), cam='HC-CAM-018', pre=.7, post=.6, lines=[cau((T, hoi))] if hoi else [], do=[(-.4, T, 'look', J), (-.4, J, 'look', T), *((-.4, k, 'look', J) for k in K)])
    dap = [[cau((J, q), vol=.6)] if q else [] for q in (*tra, None, None, None)[:3]]
    s.shot('AT', at=(H[0] - 26, H[1] + 13, 9.), cam='HC-CAM-018', dur=2.0, pre=1.2, post=.1, lines=dap[0], do=[*((-.02, k, 'hide') for k in K), (-.02, J, 'gesture', 'HC-MOT-088'), *san(T, kenh=s.tay(T, ('f', *cho[:2])), nhin=H), *tay_])
    s.shot('AT', at=(x, s.san - 196, 3.5), cam='HC-CAM-018', dur=3.6, pre=.75, post=1.0, gap=1.5, lines=dap[1] + dap[2])
    s.shot('AT', at=(x, s.san - 292, 3.1), cam='HC-CAM-018', dur=2.8, do=[*((-.02, k, 'hide') for k in (T, J)), *((-.02, k, 'show') for k in K), *((.5 + .35 * i, k, 'emo', ('HC-MOT-056', 'HC-MOT-057', 'HC-MOT-235')[i % 3]) for i, k in enumerate(K)), *((1.5 + .2 * i, k, 'look', K[(i + 1) % len(K)]) for i, k in enumerate(K)), *(('E-.02', k, 'show') for k in (T, J))])
    s.shot('MS', on=[T, J], cam='HC-CAM-018', dur=3.4, pre=1.2, post=1.3, lines=[cau((T, ket))] if ket else [], do=[*san(T, at=-.02, nhin=J, kenh=s.tay(T, ('f', *nghi[:2]))), ('L0e' if ket else 1.2, J, 'look', T), (-.02, J, 'gesture', 'HC-MOT-037', dict(amp=.0))])
    return s


# ================================================================ 025–028
@asset('HC-TPL-025', 'Mẫu cảnh cắt song song hai nơi khớp động tác', era='WW3', deps=('HC-CHR-090', 'HC-CHR-096', 'HC-BG-070', 'HC-MOT-016', 'HC-MOT-041', 'HC-MOT-064', 'HC-MOT-187', 'HC-CAM-018'),
       basis='khớp động tác: cử chỉ bắt đầu ở nơi này được nối tiếp đúng pha ở nơi kia, cùng cỡ người, cùng độ cao mắt, hai mặt hướng vào nhau qua nhát cắt; ảnh mẫu là chuỗi ABAB hai nơi trong cùng một bối cảnh, còn hai nơi khác bối cảnh thì nối các vế bằng kit_canh.noi_tiep vì một cảnh chỉ mang một bối cảnh',
       demo=dict(phan='ABAB', het=True, nhip=('HC-MOT-187', 'HC-MOT-041', 'HC-MOT-187'), loi=('Giờ này chắc chị tới đèo rồi.', None, None, 'Giờ này chắc nó đóng sổ rồi.'),
                 noi=dict(A=dict(bg='HC-BG-070', look='ww1_lan_dem', nguoi=('EM', 'HC-CHR-096'), x=560, face=1), B=dict(bg='HC-BG-070', look='ww1_lan_dem', nguoi=('CHI', 'HC-CHR-090'), x=1490, face=-1))), times=[3.4, 3.9, 8.6, 9.2])
def khop_dong_tac(phan='A', nhat=0, id='T25', noi=None, nhip=('HC-MOT-187', 'HC-MOT-039', 'HC-MOT-045', 'HC-MOT-041'), loi=(), het=False, cat=1.0, dai=2.6, xa=3.4, lech=70):
    """phan: 'A' hoặc 'B' là một vế; hai nơi khác bối cảnh thì cả chuỗi là kit_canh.noi_tiep(khop_dong_tac, 'ABAB', loi=[...]), trả danh sách cảnh. Hai nơi cùng nằm trong một bối cảnh (trong nhà và ngoài cửa) thì phan='ABAB' dựng cả chuỗi thành một cảnh.
    noi: {'A': dict(bg, look, nguoi=(khóa, mã), x=chỗ đứng, face=1 hoặc -1, dang, bg_opts, space), 'B': ...}. nhip: cử chỉ nối qua nhát cắt thứ nhat; loi: câu nói theo thứ tự vế, None là im. cat: cử chỉ đã đi được bao nhiêu giây thì cắt.
    het: True nếu là vế cuối, giữ lâu hơn và không mở cử chỉ mới."""
    noi = noi or dict(A=dict(bg='HC-BG-020', look='ww3_ga_dem', nguoi=('AN', 'HC-CHR-031'), x=880, face=1, space='room'), B=dict(bg='HC-BG-022', look='ww3_ga_dem', nguoi=('KHOI', 'HC-CHR-035'), x=1010, face=-1, space='room'))
    q = noi[phan[0]]
    if any((noi[p]['bg'], noi[p].get('look'), noi[p].get('bg_opts')) != (q['bg'], q.get('look'), q.get('bg_opts')) for p in phan):
        raise ValueError(f"{id}: hai nơi khác bối cảnh hay khác sắc thái thì ghép bằng kit_canh.noi_tiep(get('HC-TPL-025').fn, {phan!r}, ...)")
    s = Canh(id, f'Cắt song song, vế {phan}', q['bg'], q.get('look', 'trung_tinh'), q.get('bg_opts'), q.get('space', 'room'))
    F = {p: noi[p].get('face', 1 if p == 'A' else -1) for p in phan}
    K = {p: s.nguoi((*noi[p]['nguoi'], noi[p].get('x', 960)), F[p], noi[p].get('dang', NGHE_), hold=noi[p].get('hold')) for p in F}
    for i, p in enumerate(phan, nhat):
        k, f, cuoi = K[p], F[p], het and i == nhat + len(phan) - 1
        x, y, h, _ = s.o(k)
        cau_ = loi[i] if i < len(loi) else None
        vao = [(-cat, k, 'gesture', nhip[(i - 1) % len(nhip)])] if i else []
        ra = [] if cuoi else [(f'E-{cat}', k, 'gesture', nhip[i % len(nhip)])]
        s.shot('AT', at=(x + lech * f, y - .74 * h, xa), cam='HC-CAM-018', dur=dai + (1.4 if cuoi else 0), pre=1.5 if i else .8, post=cat + (.8 if cuoi else .25), lines=[cau((k, cau_))] if cau_ else [],
               do=[(-.4, k, 'look', (x + 700 * f, y - .8 * h)), (-.4, k, 'emo', noi[p].get('mat', 'HC-MOT-064')), *vao, *ra])
    return s


@asset('HC-TPL-026', 'Mẫu cảnh lặp một khoảnh khắc từ điểm nhìn khác', era='WW3', deps=('HC-CHR-033', 'HC-CHR-037', 'HC-CHR-042', 'HC-BG-027', 'HC-PRP-035', 'HC-MOT-016', 'HC-MOT-037', 'HC-MOT-052', 'HC-MOT-059', 'HC-MOT-062', 'HC-CAM-018'),
       basis='lần đầu khung cắt ngang ngực nên câu nói nghe như nói dối; đứa trẻ đứng sau nhìn cùng giây ấy và thấy thứ giấu sau lưng',
       demo=dict(loi=[('CHI', 'Còn hộp bút nào không em?'), ('EM', 'Hết rồi chị ạ.')], sau=('EM', 'Phần cháu đây. Suỵt.')))
def nhin_lai(loi, id='T26', bg='HC-BG-027', look='ww3_ga_dem', giau_=('EM', 'HC-CHR-037'), hoi=('CHI', 'HC-CHR-042'), xem=('BE', 'HC-CHR-033'), vat=('HC-PRP-035',), x=1010, sau=None, lui=250, chu=None, bg_opts=None, space='room'):
    """loi: đoạn thoại, được nói lại nguyên văn ở lần hai. giau_: người giấu vật sau lưng (đứng bên trái, mặt sang phải); hoi: người hỏi đứng đối diện; xem: người thấy từ phía sau. vat: (mã đạo cụ cầm tay, tùy chọn).
    sau: câu nói khi quay lại với người xem. chu: dòng chữ nhỏ mở lần hai, có thể bỏ. lui: khoảng cách người xem đứng sau lưng."""
    s = Canh(id, 'Khoảnh khắc nhìn lại', bg, look, bg_opts, space)
    A, B = s.nguoi((*giau_, x - 95), 1, NGHE_, hold={'f': (vat[0], vat[1] if len(vat) > 1 else {})}), s.nguoi((*hoi, x + 95), -1, NGHE_)
    C = s.nguoi((*xem, x - 95 - lui), 1, NGHE_, z=30)
    ha, hb = s.o(A)[2], s.o(B)[2]
    P = x - 95 - .20 * ha, s.san - .47 * ha
    lung = s.tay(A, ('f', *P))
    s._cho += san(A, at=-9., kenh=lung)
    dien = lambda t: [(t - .4, A, 'look', B), (t - .4, B, 'look', A), ('L1', A, 'gesture', 'HC-MOT-037', dict(amp=.7))]
    s.shot('AT', at=(x + 8, s.san - .97 * (ha + hb) / 2, 5.2), cam='HC-CAM-018', pre=.6, post=.9, gap=.45, lines=[cau(q) for q in loi], do=[*dien(0), (-.02, C, 'hide'), ('E-.02', C, 'show')])
    s.shot('MCU', on=[C], cam='HC-CAM-018', dur=1.7, do=[(-.02, C, 'look', P), (.25, C, 'emo', 'HC-MOT-059')])
    s.shot('AT', at=(x - 175, s.san - 190, 2.15), cam='HC-CAM-018', pre=.6, post=.9, gap=.45, lines=[cau(q) for q in loi], do=[*dien(0), (-.02, C, 'look', P)])
    s.shot('AT', at=(x - 215, s.san - 190, 2.5), cam='HC-CAM-018', dur=3.0, pre=1.5, post=1.2, lines=[cau(sau)] if sau else [],
           do=[(-.02, B, 'move', x + 900, dict(speed=.9)), (.35, A, 'face', -1), (.35, A, 'look', C), (.45, A, 'set', s.tay(A, ('f', x - 95 - .30 * ha, s.san - .46 * ha), face=-1), dict(fade=.7)), (1.0, C, 'emo', 'HC-MOT-052'), (.5, C, 'look', A), (1.0, A, 'emo', 'HC-MOT-062')])
    if chu:
        s.text(chu, 'S2+.05', 'S2+1.6', y=950, fade=.25, **NHO)
    return s


@asset('HC-TPL-027', 'Mẫu cảnh vòng lặp, cùng khung cửa đổi mùa', era='WW3', deps=('HC-CHR-033', 'HC-CHR-149', 'HC-BG-023', 'HC-MOT-016', 'HC-MOT-052', 'HC-MOT-053', 'HC-MOT-061', 'HC-MOT-064', 'HC-CAM-018', 'HC-VFX-073', 'HC-VFX-095', 'HC-VFX-098'),
       basis='mỗi vòng cùng một khung, bóng cầu quét qua là hết một vòng; ngoài cửa đổi mùa, trong toa thêm hoặc bớt một người, vạch phấn dài ra',
       demo=dict(vong=[dict(mua=0, ai=('MAY', 'BAN'), loi=('MAY', 'Qua cầu rồi kìa!')), dict(mua=1, ai=('MAY', 'BAN')), dict(mua=2, ai=('MAY',)), dict(mua=3, ai=('MAY',), loi=('MAY', 'Mình qua cầu này rồi mà.'))]))
def vong_lap(vong, id='T27', bg='HC-BG-023', look='ww3_ga_dem', bg_opts=None, ngoi=(('MAY', 'HC-CHR-033', 745, 'HC-MOT-016', dict(face=1)), ('BAN', 'HC-CHR-149/4', 1075, 'HC-MOT-016', dict(face=-1))), cua=(905, 655, 1700, 330, .5), may=(910, 640, 2.0), vach=(800, 655, 260, 80), so=20, dai=3.3, giam=.72, bong='HC-VFX-073', space='metro'):
    """vong: mỗi vòng một dict(mua=0 xuân..3 đông, ai=các khóa có mặt, loi=(khóa, câu), cu_chi=(khóa, mã)). ngoi: người có thể ngồi trong khung (khóa, mã, x, tư thế, {tùy chọn}).
    cua: (x giữa, y chân, rộng, cao, độ sâu) của khung cửa nhìn ra ngoài; độ sâu nhỏ hơn 1 thì cảnh mùa nằm sau vách. bong: hiệu ứng quét ngang ngăn hai vòng, None để cắt thẳng. vach: khoảng ghi vạch đếm vòng, None để bỏ; so: tổng số vạch."""
    s = Canh(id, 'Vòng lặp cùng khung cửa', bg, look, bg_opts if bg_opts is not None else (dict(ngoai='dong') if bg == 'HC-BG-023' else {}), space)
    K = [s.nguoi(q) for q in ngoi]
    cx, cy, cw, ch, d = cua
    wx, wy, k = o_man(may, d, (cx - may[0]) * may[2] + 960, (cy - may[1]) * may[2] + 540)
    tong = 0.
    for i, v in enumerate(vong):
        het = i == len(vong) - 1
        loi = [cau(v['loi'])] if v.get('loi') else []
        n = max(1.7, dai * giam ** i, (do_dai(v['loi'][1]) + 1.9 + (.9 if het else 0)) if loi else 0)
        s.shot('AT', at=may, cam='HC-CAM-018', dur=n, pre=.95, post=.6, lines=loi,
               do=[*((-.02, q, 'show' if q in v['ai'] else 'hide') for q in K), *((-.4, q, 'look', (cx, cy - ch * .6)) for q in K), *([(.4, v['cu_chi'][0], 'gesture', v['cu_chi'][1])] if v.get('cu_chi') else []),
                   *((-.4, q, 'emo', ('HC-MOT-052', 'HC-MOT-064', 'HC-MOT-053', 'HC-MOT-061')[min(3, i * 4 // len(vong))]) for q in K)])
        s.vfx('HC-VFX-095', wx, wy, z=0 if d < 1 else -420, depth=d, scale=may[2] / k * (ch / 720), t0=f'S{i}', t1=None if het else f'S{i + 1}', mua=(v['mua'],), w=cw * 720 / ch, h=720)
        if bong and i:
            s.vfx(bong, 0, 0, z=90, screen=True, t0=f'S{i}-.45', t1=f'S{i}+.75', tu=.05, den=.75, nhip=.9)          # dưới ba lần sáng tối mỗi giây, đo bằng qa/chop.py
        tong += n
    if vach:
        s.vfx('HC-VFX-098', 0, 0, z=-450, vung=vach, so=so, tu=.3, het=max(1., tong - 1.2), c='#e9efe6', co=.40)
    return s


@asset('HC-TPL-028', 'Mẫu cảnh cả phố lần lượt chào một người', era='WW3', deps=('HC-CHR-151', 'HC-CHR-152', 'HC-BG-030', 'HC-PRP-101', 'HC-MOT-016', 'HC-MOT-023', 'HC-MOT-028', 'HC-MOT-044', 'HC-MOT-056', 'HC-MOT-057', 'HC-MOT-059', 'HC-MOT-199', 'HC-CAM-002', 'HC-CAM-018'),
       basis='người muốn đi lén qua phố, cửa nào cũng có người còn thức và dúi cho một thứ; hai tay đầy dần tới khi không còn tay nào mở cổng',
       demo=dict(chao=[('Đi dạo hả bác? Cầm lấy ít trứng.', 'HC-CHR-151/1', 'n', ('HC-PRP-101', dict(chi='trung'))), ('Hành nhà em trồng đấy.', 'HC-CHR-151/5', 'f', ('HC-PRP-101', dict(chi='hanh'))), ('Cầm thêm bánh nhé. Ơ, hết tay rồi à?', 'HC-CHR-151/8', None, None)], ket='Tôi... chỉ định đi ngang thôi.'))
def ca_pho_chao(chao, id='T28', bg='HC-BG-030', look='ww2_pho_mua', di=('LAM', 'HC-CHR-152'), bg_opts=None, cua=(520, 960, 1400), gait='HC-MOT-023', ket=None, dong=None, space='street'):
    """chao: từng người ở cửa (câu, mã, tay nhận 'n' hoặc 'f' hoặc None, vật (mã, tùy chọn) hoặc None). cua: x từng cửa, lần lượt từ trái sang phải; nhiều người hơn thì tự chia đều. ket: câu người đi nói sau cùng.
    dong: mã đám người đứng lại vẫy sau lưng ở khung cuối, None thì dùng chính những người đã chào."""
    s = Canh(id, 'Cả phố lần lượt chào', bg, look, bg_opts if bg_opts is not None else (dict(mua=False) if bg == 'HC-BG-030' else {}), space)
    n = len(chao)
    X = [s.cho(q) for q in cua] if len(cua) >= n else [420 + 1080 * i / max(1, n - 1) for i in range(n)]
    L = s.nguoi((*di, X[0] - 620), 1, NGHE_, z=20)
    G = [s.nguoi((f'P{i}', q[1], X[i] + 105), -1, NGHE_, z=-60, hold={'n': q[3]} if q[3] else None) for i, q in enumerate(chao)]
    for i, (noi, _, tay, vat) in enumerate(chao):
        do = [(-.02, L, 'move', X[i] - 105, dict(dur=1.35, gait=gait)), (.75, L, 'look', G[i]), (-.3, G[i], 'look', L), (.9, L, 'gesture', 'HC-MOT-044', dict(amp=.5)), (1.0, L, 'emo', ('HC-MOT-057', 'HC-MOT-059', 'HC-MOT-056')[min(i, 2)])]
        if vat:
            do += [('L0e-.55', G[i], 'gesture', 'HC-MOT-028'), ('L0e+.2', L, 'hold', {tay: vat}), ('L0e+.2', G[i], 'drop', 'n')]
        else:
            do += [('L0', G[i], 'gesture', 'HC-MOT-199')]
        s.shot('AT', at=(X[i] - 10, s.san - 215, 1.95), cam='HC-CAM-018', pre=1.25, post=.95, lines=[cau((G[i], noi))], do=do)
    s.shot('AT', at=(X[-1] + 60, s.san - 235, 1.35), cam='HC-CAM-002', cam_opts=dict(amount=.55, sink=20.), dur=4.0, pre=1.7, post=1.3, lines=[cau((L, ket))] if ket else [],
           do=[(-.02, L, 'move', X[-1] + 330, dict(dur=1.4, gait=gait)), *((.2 + .15 * i, k, 'face', 1) for i, k in enumerate(G)), *((.2 + .15 * i, k, 'look', L) for i, k in enumerate(G)), *((.5 + .25 * i, k, 'gesture', 'HC-MOT-199') for i, k in enumerate(G)), (1.5, L, 'look', 'cam')])
    if dong:
        s.crowd(dong, 7, 200, X[-1] - 200, s.san - 30, s.san - 12, [NGHE_], faces=1, seed=3)
    return s


# ================================================================ 029–034
@asset('HC-TPL-029', 'Bữa cơm còn một chỗ trống', deps=('HC-CHR-095', 'HC-CHR-134', 'HC-CHR-135', 'HC-BG-031', 'HC-PRP-009', 'HC-PRP-109', 'HC-MOT-005', 'HC-MOT-054', 'HC-MOT-061', 'HC-MOT-235', 'HC-CAM-001', 'HC-CAM-018'),
       basis='chỗ trống luôn ở giữa khung, câu chuyện đi vòng qua nó; không ai nhắc tới cho đến khi đứa nhỏ nhất hỏi, rồi cả bàn cùng nhìn vào một chỗ',
       demo=dict(loi=[('ME', 'Canh hôm nay hơi nhạt.'), ('BA', 'Nhạt mới ăn được nhiều.')], hoi=('BE', 'Ghế này còn để dành ạ?'), dap=('ME', 'Ừ. Còn để dành.')))
def cho_trong(loi, hoi, id='T29', bg='HC-BG-031', look='ww1_van_phong', quanh=(('ME', 'HC-CHR-134', -1), ('BA', 'HC-CHR-095', -2), ('BE', 'HC-CHR-135', 1)), x=960, dap=None, ban=('HC-PRP-009', dict(noi=False)), ghe='HC-PRP-109', dang='HC-MOT-005', gian=300, nang=150, an=(118, 20), dat=None, bg_opts=None, space='room'):
    """loi: chuyện vặt nói ngang qua chỗ trống. hoi: câu của người nhỏ nhất, dap: câu đáp sau quãng im, có thể bỏ. quanh: (khóa, mã, chỗ): -1 và 1 là hai đầu bàn, -2 và 2 ngồi sau bàn hai bên chỗ trống.
    ban, ghe: mã bàn và ghế (None nếu ngồi chiếu, khi đó dang='HC-MOT-008' và ban là mâm); nang: độ cao mặt bàn; an: tay người đầu bàn cầm thìa ở đâu, (tới trước, cao hơn mặt bàn), None thì tay để yên; dat: (mã đạo cụ, {tùy chọn, kể cả x, y, z}) để ở chỗ trống: bát trên mặt bàn, hay với người ngồi chiếu là cái nón, tấm áo đặt đúng chỗ người vắng."""
    s = Canh(id, 'Bữa cơm còn một chỗ trống', bg, look, bg_opts, space)
    sau = .52 if ghe else .42
    vt = {-1: (-gian, 1, 0, 5), 1: (gian, -1, 0, 5), -2: (-gian * sau, 1, -46, -60), 2: (gian * sau, -1, -46, -60)}
    K = {}
    for k, c, p in quanh:
        dx, f, dy, z = vt[p]
        K[k] = s.nguoi((k, c, x + dx), f, dang, y=s.san + dy, z=z)
        if ghe:
            s.prop(ghe, x + dx, y=s.san + dy, z=z - 1, flip=f < 0)
    if ghe:
        s.prop(ghe, x - 18, y=s.san - 46, z=-70)
    if ban:
        s.prop(ban[0], x, z=0, **(ban[1] if len(ban) > 1 else {}))
    if dat:
        s.prop(dat[0], **{**dict(x=x, y=s.san - nang, z=2), **(dat[1] if len(dat) > 1 else {})})
    xt = dat[1].get('x', x) if dat and len(dat) > 1 else x
    ks, trong_ = list(K), (xt, s.san - nang - 70)
    be, rong = hoi[0], min(2.3, 1650 / (2 * gian + 150))
    lon = [k for k in ks if k != be]
    dau_ban = [k for k, _, p in quanh if abs(p) == 1 and k != hoi[0]] if an else []       # đứa nhỏ ngồi thấp hơn bàn, với lên là tay che miệng: để tay trên lòng

    def thia(k, d=0):                                          # tay đặt trên cán thìa cắm trong bát, khuấy một vòng nhỏ, không đưa lên che mặt
        X, Y, _, f = s.o(k)
        return s.tay(k, ('n', X + (an[0] + d) * f, s.san - nang - an[1] - abs(d) * .4))
    s._cho += [q for k in dau_ban for q in san(k, at=-9., kenh=thia(k))]
    khuay = [(.25 + .32 * i, k, 'set', thia(k, (9, -7, 8, 0)[i]), dict(fade=.3)) for k in dau_ban for i in range(3)]
    s.shot('AT', at=(x, s.san - 175, rong), cam='HC-CAM-018', pre=1.4, post=.7, gap=.6, lines=[cau(q) for q in loi],
           do=khuay + [(f'L{i}', q[0], 'look', next((p[0] for p in loi if p[0] != q[0]), lon[0])) for i, q in enumerate(loi)] + [('E-.6', be, 'look', trong_)])
    s.shot('MCU', on=[be], cam='HC-CAM-018', pre=.7, post=.5, lines=[cau(hoi)], do=[(-.4, be, 'look', trong_), (-.4, be, 'emo', 'HC-MOT-061'), ('L0e', be, 'look', lon[0])])
    s.shot('AT', at=(xt, s.san - nang - 62, 3.9 if ghe else 3.2), cam='HC-CAM-018', dur=2.4, do=[(-.4, k, 'look', trong_) for k in ks] + [(-.4, k, 'emo', 'HC-MOT-235') for k in lon])
    s.shot('AT', at=(x, s.san - 175, rong), cam='HC-CAM-001', cam_opts=dict(amount=.09), dur=4.0, pre=1.8, post=1.7, lines=[cau(dap)] if dap else [], do=[(-.4, k, 'look', trong_) for k in ks] + [(-.4, k, 'emo', 'HC-MOT-054') for k in lon] + ([('L0e', dap[0], 'look', be)] if dap else []))
    return s


@asset('HC-TPL-030', 'Hai người hai bên một vách ngăn', deps=('HC-CHR-119', 'HC-CHR-120', 'HC-BG-094', 'HC-MOT-009', 'HC-MOT-052', 'HC-MOT-054', 'HC-MOT-064', 'HC-CAM-002', 'HC-CAM-018'),
       basis='tường nằm đúng giữa khung toàn, hai người tựa lưng vào nhau mà không thấy nhau; khung cận chỉ có một bên, bên kia chỉ còn là tiếng',
       demo=dict(loi=[('A', 'Bên ấy còn thức không?'), ('B', 'Còn. Bên này nghe rõ lắm.'), ('A', 'Thế thì tôi ngủ được rồi.')]))
def vach_ngan(loi, id='T30', bg='HC-BG-094', look='ww1_lan_dem', trai=('A', 'HC-CHR-119'), phai=('B', 'HC-CHR-120'), x=960, day=72, dang='HC-MOT-009', tua=54, vach=None, bg_opts=dict(gio='dem'), toi=None, space='hut'):
    """loi: lời qua vách, ai nói thì tiếng ở bên ấy; khung cận ở lại bên người NGHE khi bên kia nói. x: tim vách, day: nửa bề dày vách, tua: lưng cách mặt vách. vach: (mã đạo cụ, {tùy chọn}) nếu bối cảnh chưa có vách. dang: dáng tựa lưng.
    Chọn bối cảnh có vách khác màu hẳn tường sau và hai bên hai màu sáng (HC-BG-094; HC-BG-065 với x=1430, day=26, bg_opts={}); vách cùng màu tường như HC-BG-043 dễ đọc nhầm thành cột sáng."""
    s = Canh(id, 'Hai người hai bên vách', bg, look, bg_opts, space)
    A, B = s.nguoi((*trai, x - day - tua), -1, dang), s.nguoi((*phai, x + day + tua), 1, dang)
    if vach:
        s.prop(vach[0], x, z=-90, **(vach[1] if len(vach) > 1 else {}))
    toan = dict(at=(x, s.san - 178, 2.3), cam='HC-CAM-018')
    kia = {A: B, B: A}
    s.shot(**{'frame': 'AT', **toan}, dur=2.6, pre=1.3, post=.6, lines=[cau(loi[0], vol=.7)], do=[(-.4, k, 'emo', 'HC-MOT-054') for k in (A, B)] + [('L0', kia[loi[0][0]], 'look', (x, s.san - 160)), ('L0+.2', kia[loi[0][0]], 'emo', 'HC-MOT-064')])
    for q in loi[1:-1]:
        n = kia[q[0]]
        d = -1 if n == A else 1
        s.shot('AT', at=(s.o(n)[0] + d * 92, s.san - 130, 4.4), cam='HC-CAM-018', pre=.7, post=1.2, lines=[cau(q, vol=.6)], do=[(-.02, kia[n], 'hide'), ('E-.02', kia[n], 'show'), (-.4, n, 'look', (x, s.san - 160)), ('L0+.4', n, 'emo', 'HC-MOT-052')])
    cuoi, n = loi[-1], kia[loi[-1][0]]
    s.shot(**{'frame': 'AT', **toan, 'cam': 'HC-CAM-002'}, cam_opts=dict(amount=.22, sink=10.), pre=.9, post=2.6, lines=[cau(cuoi, vol=.7)], do=[*((-.4, k, 'look', None) for k in (A, B)), ('L0e+.2', cuoi[0], 'emo', 'HC-MOT-052'), ('L0e+.6', cuoi[0], 'set', {'lid': .06, 'head': 14.}, dict(fade=.9)), ('L0e+.9', n, 'look', (x, s.san - 160))])
    if toi:
        s.vfx('HC-VFX-013', 0, 0, screen=True, opts=dict(keys=((0, .9), (90, .9)), x=960, y=560, reach=1700, c='#ffcf8a', dark=toi))
    return s


@asset('HC-TPL-031', 'Một vật đi hết vòng tay rồi về chỗ cũ', deps=('HC-CHR-095', 'HC-CHR-115', 'HC-CHR-118', 'HC-CHR-134', 'HC-BG-031', 'HC-PRP-006', 'HC-PRP-091', 'HC-MOT-016', 'HC-MOT-054', 'HC-MOT-059', 'HC-MOT-061', 'HC-MOT-062', 'HC-CAM-018'),
       basis='vật luôn nằm giữa khung, người chỉ đi qua hai bên nó; mỗi tay cầm một nhịp bằng nhau, người cuối đặt nó về đúng chỗ người đầu đã nhấc lên',
       demo=dict(loi=[('N0', 'Thật đấy à?'), ('N1', 'Bằng sáp thôi.'), ('N2', 'Mà vẫn thơm.')]))
def vong_tay(loi=(), id='T31', bg='HC-BG-031', look='ww1_lan_dem', nguoi=(('N0', 'HC-CHR-095'), ('N1', 'HC-CHR-134'), ('N2', 'HC-CHR-115'), ('N3', 'HC-CHR-118')), vat=('HC-PRP-091', {}), be_=('HC-PRP-006', {}), cao_be=88, x=720, cach=185, y_tay=.47, gan=4.2, nhip=2.3, bg_opts=None, ket=None, space='room'):
    """nguoi: vòng người theo thứ tự chuyền, trái sang phải. loi: (khóa, câu) người đang cầm nói, thiếu ai thì người ấy im. vat: (mã đạo cụ cầm tay, tùy chọn). be_: (mã, tùy chọn) chỗ đặt vật, cao_be là độ cao mặt đặt. Đừng chọn người luôn đút tay túi áo như HC-CHR-117, vật sẽ lơ lửng trước ngực.
    y_tay: độ cao trao tay theo chiều cao người; nhip: giây mỗi người cầm. ket: (khóa, câu) nói khi vật đã về chỗ cũ."""
    s = Canh(id, 'Một vật đi hết vòng tay', bg, look, bg_opts, space)
    n, ds = len(nguoi), dict((q[0], q) for q in loi)
    X = [x + i * cach for i in range(n)]
    K = [s.nguoi((*q, X[i]), 1 if i < n / 2 else -1, NGHE_, z=i) for i, q in enumerate(nguoi)]
    v, xb = (vat[0], vat[1] if len(vat) > 1 else {}), X[0] - 120
    cho_ = xb, s.san - cao_be
    if be_:
        s.prop(be_[0], xb, z=-5, **(be_[1] if len(be_) > 1 else {}))
    s.prop(v[0], *cho_, z=6, t1='S1', **v[1])
    H = [s.san - y_tay * s.o(k)[2] for k in K]
    s.shot('AT', at=(xb + 70, s.san - .5 * s.o(K[0])[2] - 14, gan * .66), cam='HC-CAM-018', dur=2.0, do=[(-.4, K[0], 'look', cho_), (-.02, K[0], 'face', -1), ('E-.8', K[0], 'set', s.tay(K[0], ('n', cho_[0] + 12, cho_[1] - 6), face=-1), dict(fade=.7))])
    for i, k in enumerate(K):
        f = 1 if i < n - 1 else -1
        cam_ = X[i] + 74 * f, H[i]                              # cầm xa thân, bàn tay kia đỡ dưới: vật không dính vào ngực
        q = ds.get(k)
        trao = X[i] + cach * .5, (H[i] + H[min(i + 1, n - 1)]) / 2
        do = [(-.02, k, 'face', f), (-.02, k, 'hold', {'n': v}), *san(k, kenh=s.tay(k, ('n', *cam_), ('f', cam_[0] - 4 * f, cam_[1] + 13), face=f)), (-.4, k, 'look', cam_), (.15, k, 'emo', ('HC-MOT-059', 'HC-MOT-062', 'HC-MOT-061', 'HC-MOT-054')[i % 4])]
        if i:
            do += [(-.02, K[i - 1], 'drop', 'n'), (-.02, K[i - 1], 'set', dict(nw=0., fw=0.), dict(fade=.3)), (-.3, K[i - 1], 'look', k)]
        if i < n - 1:
            do += [('E-.75', k, 'set', s.tay(k, ('n', *trao), face=f) | dict(fw=0.), dict(fade=.6)), ('E-.7', K[i + 1], 'face', -1), ('E-.7', K[i + 1], 'look', trao), ('E-.6', K[i + 1], 'set', s.tay(K[i + 1], ('n', trao[0] + 14, trao[1] + 8), face=-1), dict(fade=.5))]
        cao_ = max(s.o(q)[2] for q in K[max(0, i - 1):i + 2])      # người cao đứng cạnh trẻ con: nâng máy để không ai mất trán
        s.shot('AT', at=(cam_[0], min(cam_[1] - 34, s.san - cao_ - 14 + 540 / (gan * .82)), gan * .82), cam='HC-CAM-018', dur=nhip, pre=.6, post=.95, lines=[cau(q)] if q else [], do=do)
    cu, z = K[-1], xb + 95
    s.shot('AT', at=((xb + X[-1]) / 2, s.san - 200, min(1.75, 1500 / (X[-1] - xb + 330))), cam='HC-CAM-018', dur=5.0, pre=3.4, post=1.3, lines=[cau(ket)] if ket else [],
           do=[(-.02, cu, 'set', dict(nw=0., fw=0.), dict(fade=.01)), (0, cu, 'move', z, dict(dur=2.1)), *((.1, k, 'look', cu) for k in K[:-1]), *((.1 + .3 * i, k, 'face', -1) for i, k in enumerate(K[:-1]) if i), (2.15, cu, 'set', s.tay(cu, ('n', cho_[0] + 10, cho_[1] - 4), x=z, face=-1), dict(fade=.5)), (2.75, cu, 'drop', 'n'), (2.9, cu, 'set', dict(nw=0.), dict(fade=.6)), *((2.9, k, 'look', cho_) for k in K)])
    s.prop(v[0], *cho_, z=6, t0=f'S{n + 1}+2.75', **v[1])
    return s


@asset('HC-TPL-032', 'Một người đi ngược dòng người', deps=('HC-CHR-024', 'HC-CHR-045', 'HC-CHR-048', 'HC-BG-018', 'HC-MOT-016', 'HC-MOT-017', 'HC-MOT-024', 'HC-MOT-061', 'HC-MOT-063', 'HC-CAM-002', 'HC-CAM-018'),
       basis='trục ngang đối nhau: cả khung trôi về một phía, chỉ một người đi phía kia; người lướt qua tiền cảnh che rồi lại mở mặt người ấy',
       demo=dict(goi=('LINH', 'Cậu ơi, đường này mới là đường về!'), dap='Cháu có thư phải đưa.'))
def nguoc_dong(goi=None, dap=None, id='T32', bg='HC-BG-018', look='cq_ngay_gio', di=('DAU', 'HC-CHR-048'), dong=('HC-CHR-045',), so=16, huong=1, goi_ai='HC-CHR-024', toc=75, bg_opts=None, gait='HC-MOT-024', space='outdoor'):
    """goi: (khóa, câu) người trong dòng gọi với theo; dap: câu của người đi ngược. dong: mã người trong dòng (mã nhiều dáng là tốt nhất), so: số người mỗi lớp. huong: 1 dòng người trôi sang phải và người kia đi sang trái. toc: tốc độ dòng người, đơn vị cảnh mỗi giây."""
    s = Canh(id, 'Ngược dòng người', bg, look, bg_opts, space)
    f = -huong
    D = s.nguoi((*di, 960 - f * 620), f, NGHE_, z=0)
    G = s.nguoi((goi[0], goi_ai, 960 - f * 60), huong, NGHE_, z=-40, hidden=True) if goi else None
    s.crowd(dong, so, -160, 2080, s.san - 60, s.san - 34, ['HC-MOT-017'], faces=huong, seed=4, depth=.96, s0=.9, s1=.95, drift=toc * huong, dim=.18)
    s.crowd(dong, max(3, so // 4), -700, 2620, s.san + 120, s.san + 150, ['HC-MOT-017'], faces=huong, seed=9, depth=1.12, s0=1.3, s1=1.36, drift=toc * 1.5 * huong, dim=0.)
    s.shot('AT', at=(960, s.san - 300, 1.12), cam='HC-CAM-018', dur=4.2, do=[(0, D, 'move', 960 - f * 60, dict(dur=4.4, gait=gait)), (0, D, 'emo', 'HC-MOT-063')])
    s.shot('MCU', on=[D], cam='HC-CAM-018', dur=2.8, dy=-10, follow=True, pre=1.2, post=.9, lines=[cau(goi, vol=.8)] if goi else [], do=[(0, D, 'move', 960 + f * 130, dict(dur=3.4, gait=gait)), *([('L0+.3', D, 'emo', 'HC-MOT-061')] if goi else [])])
    if goi:
        s.shot('AT', at=(960 + f * 60, s.san - 235, 2.1), cam='HC-CAM-018', pre=1.0, post=1.2, lines=[cau((D, dap))] if dap else [],
               do=[(-.02, G, 'show'), (-.02, G, 'move', 960 - f * 120, dict(dur=.01)), (-.01, G, 'face', f), (-.4, G, 'look', D), (-.02, D, 'move', 960 + f * 150, dict(dur=.01)), (.2, D, 'face', -f), (.2, D, 'look', G), ('L0e+.2' if dap else 1.4, D, 'face', f), ('L0e+.3' if dap else 1.5, D, 'move', 960 + f * 420, dict(speed=1.0, gait=gait))])
    s.shot('AT', at=(960, s.san - 300, 1.12), cam='HC-CAM-002', cam_opts=dict(amount=.12, sink=0.), dur=4.4, do=[(-.02, D, 'move', 960 + f * 330, dict(dur=.01)), (0, D, 'move', 960 + f * 640, dict(dur=4.6, gait=gait)), *([(-.02, G, 'show'), (0, G, 'look', D)] if G else [])])
    return s


@asset('HC-TPL-033', 'Điểm danh, một chỗ trống trong hàng', deps=('HC-CHR-153', 'HC-CHR-160', 'HC-BG-065', 'HC-MOT-016', 'HC-MOT-038', 'HC-MOT-054', 'HC-MOT-056', 'HC-CAM-018'),
       basis='mỗi tên một khung bằng nhau, khung của người vắng cũng dài đúng bằng khung của người có mặt; sau đó mới tới khoảng im',
       demo=dict(ten=['Tí.', 'Sửu.', 'Dần.', 'Mão.'], trong=2, ket=('N3', 'Bạn ấy... đi lấy nước ạ.')))
def diem_danh(ten, trong, id='T33', bg='HC-BG-065', look='ww1_binh_minh', goi=('THAY', 'HC-CHR-160'), hang='HC-CHR-153', kieu=(4, 6, 0, 2, 5, 7), dap='Có!', so_='HC-PRP-070', ket=None, x=640, cach=190, nhip=1.55, bg_opts=None, space='yard'):
    """ten: các tên được gọi theo thứ tự hàng từ trái sang phải; trong: số thứ tự của chỗ trống. hang: mã nhiều dáng (kieu chọn dáng) hoặc danh sách mã. dap: câu đáp của người có mặt. ket: (khóa Nk hoặc khóa người gọi, câu) nói sau khoảng im. so_: sổ cầm tay người gọi, None để bỏ."""
    s = Canh(id, 'Điểm danh', bg, look, bg_opts, space)
    n = len(ten)
    ds = list(hang) if isinstance(hang, (list, tuple)) else [f'{hang}/{kieu[i % len(kieu)]}' for i in range(n)]
    X = [x + 250 + i * cach for i in range(n)]
    T = s.nguoi((*goi, x - 60), 1, NGHE_)
    K = [None if i == trong else s.nguoi((f'N{i}', ds[i], X[i]), -1, NGHE_) for i in range(n)]
    co = [k for k in K if k]
    y = s.san - .74 * sum(s.o(k)[2] for k in co) / len(co)
    s.shot('AT', at=((x - 60 + X[-1]) / 2, s.san - 215, min(1.7, 1650 / (X[-1] - x + 420))), cam='HC-CAM-018', dur=2.2, pre=1.2, post=.5, lines=[cau((T, ten[0]))], do=[(-.4, k, 'look', T) for k in co] + [(-.4, T, 'look', co[0])])
    for i in range(n):
        lines = ([cau((K[i], dap))] if K[i] else []) + ([cau((T, ten[i + 1]), vol=.75)] if i + 1 < n and i != trong else [])
        s.shot('AT', at=(X[i], y, 3.6), cam='HC-CAM-018', dur=nhip + .6 if i != trong else nhip + 1.0, pre=.25, post=.45, gap=.5, lines=lines, do=[(-.4, k, 'look', T) for k in co] + ([(.2, K[i], 'gesture', 'HC-MOT-038')] if K[i] else []))
        if i == trong:
            s.shot('MCU', on=[T], cam='HC-CAM-018', pre=1.0, post=1.1, lines=[cau((T, ten[i]))], do=[(-.4, T, 'look', (X[i], y)), ('L0e+.2', T, 'emo', 'HC-MOT-056')])
            s.shot('AT', at=(X[i], s.san - 215, 1.9), cam='HC-CAM-018', dur=3.4, pre=2.0, post=1.0, lines=[cau(ket)] if ket else [], do=[(.3 + .15 * abs(j - i), k, 'look', (X[i], y)) for j, k in enumerate(K) if k] + [(.3, k, 'emo', 'HC-MOT-054') for k in co] + ([(1.7, ket[0], 'look', T)] if ket and ket[0] != T else []))
            break
    return s


@asset('HC-TPL-034', 'Người nghe lén ở tiền cảnh', deps=('HC-CHR-066', 'HC-CHR-082', 'HC-CHR-083', 'HC-BG-029', 'HC-PRP-095', 'HC-MOT-016', 'HC-MOT-027', 'HC-MOT-037', 'HC-MOT-057', 'HC-MOT-064', 'HC-MOT-201', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-013'),
       basis='ba lớp sâu: người nghe to và tối ở mép khung, người nói nhỏ và sáng ở xa; mặt chính là mặt người nghe, lời là của người khác',
       demo=dict(loi=[('THAY', 'Đừng nói cho thằng bé biết vội.'), ('BA', 'Nó lớn rồi. Nó đoán ra mất.')], sau='Đoán ra gì cơ?'), times=[3.0, 6.6, 8.3, 10.8])
def nghe_len(loi, id='T34', bg='HC-BG-029', look='med_lang_chieu', nghe=('BE', 'HC-CHR-066'), hai=(('THAY', 'HC-CHR-083'), ('BA', 'HC-CHR-082')), x=1200, ben='trai', to=2.5, nho=1.12, che=('HC-PRP-095', dict(do_dai=1, cot=False)), sau=None, toi='#0a0810', bg_opts=None, space='room'):
    """loi: đoạn hai người ở xa nói về người đang nghe. sau: câu người nghe lẩm bẩm khi họ đã đi. nghe: người nấp ở mép khung, cỡ `to`; hai: hai người ở xa quanh x, cỡ `nho`. ben: người nghe nấp mép trái hay phải."""
    s = Canh(id, 'Nghe lén ở tiền cảnh', bg, look, bg_opts, space)
    f = 1 if ben == 'trai' else -1
    X = x if f > 0 else 1920 - x
    h0 = cao(nghe[1], to)
    N = s.nguoi((*nghe, 330 if f > 0 else 1590), f, NGHE_, y=620 + .86 * h0, scale=to, z=90)
    A, B = s.nguoi((*hai[0], X - 130), 1, NGHE_, y=s.san + 40, scale=nho, z=-80), s.nguoi((*hai[1], X + 130), -1, NGHE_, y=s.san + 40, scale=nho, z=-80)
    nd = s.dau(N)
    if che:
        s.prop(che[0], nd[0] - f * 470 * .5 * to, y=620 + .86 * h0, z=95, scale=to, **(che[1] if len(che) > 1 else {}))
    s.shot('AT', at=(960, 560, 1.03), cam='HC-CAM-001', cam_opts=dict(amount=.05), pre=1.2, post=.5, gap=.5, lines=[cau(q, vol=.75) for q in loi],
           do=[(-.4, N, 'look', A), (-.4, N, 'emo', 'HC-MOT-064'), (-.4, A, 'look', B), (-.4, B, 'look', A), ('L0', A, 'gesture', 'HC-MOT-027'), *([('L1', B, 'gesture', 'HC-MOT-037')] if len(loi) > 1 else [])])
    s.shot('AT', at=(nd[0] + 215 * f, nd[1] + 20, 1.75), cam='HC-CAM-018', dur=2.0, do=[(-.02, k, 'hide') for k in (A, B)] + [(.2, N, 'emo', 'HC-MOT-057'), (.35, N, 'look', (nd[0] + 500 * f, nd[1] + 200))])
    s.shot('AT', at=(960, 560, 1.03), cam='HC-CAM-018', dur=3.6, pre=2.0, post=1.2, lines=[cau((N, sau))] if sau else [],
           do=[(-.02, k, 'show') for k in (A, B)] + [(.1, A, 'look', N), (.1, N, 'gesture', 'HC-MOT-201'), (.5, B, 'move', X + 900 * f, dict(speed=.95)), (.7, A, 'move', X + 700 * f, dict(speed=.95)), (1.6, N, 'look', 'cam')])
    if toi:
        s.vfx('HC-VFX-013', 0, 0, screen=True, opts=dict(keys=((0, .8), (90, .8)), x=1300 if f > 0 else 620, y=470, reach=1500, c='#ffcf8a', dark=toi))
    return s


# ================================================================ 035–040
@asset('HC-TPL-035', 'Kể chuyện quanh bếp lửa', deps=('HC-CHR-018', 'HC-CHR-020', 'HC-CHR-022', 'HC-CHR-023', 'HC-BG-047', 'HC-MOT-009', 'HC-MOT-027', 'HC-MOT-056', 'HC-MOT-061', 'HC-MOT-064', 'HC-MOT-135', 'HC-CAM-001', 'HC-CAM-002', 'HC-CAM-018', 'HC-VFX-076'),
       basis='chuyện chỉ có trong giọng kể, hình ở lại trên mặt người nghe; mỗi câu lửa thấp đi một nấc, câu cuối kể cho người đã ngủ',
       demo=dict(loi=['Hồi ấy con kênh chưa có nước.', 'Bọn ta đào tới gốc dâu già thì hết gạo.', 'Có người chia nắm cơm cuối, rồi bảo mình no.'], hoi=('NHO', 'Người ấy no thật không ạ?'), ket='Ngủ đi. Mai ta kể nốt.'))
def quanh_lua(loi, id='T35', bg='HC-BG-047', look='cq_dem_vay', ke=('KE', 'HC-CHR-022'), nghe=(('N1', 'HC-CHR-020'), ('N2', 'HC-CHR-023'), ('NHO', 'HC-CHR-018')), x=960, hoi=None, ket=None, dang='HC-MOT-135', lua=(1.15, .3), bg_opts=None, space='outdoor'):
    """loi: các câu kể. Câu đầu ở khung toàn, mỗi câu sau ở lại trên mặt một người nghe (lần lượt). hoi: (khóa, câu) người nghe cắt ngang. ket: câu cuối, nói khi người ấy đã ngủ gục.
    ke: người kể, ngồi bên trái; nghe: từ một tới bốn người. lua: sức lửa lúc đầu và lúc cuối (HC-VFX-076)."""
    s = Canh(id, 'Quanh bếp lửa', bg, look, bg_opts, space)
    y0 = s.san + 40
    K = s.nguoi((*ke, x - 275), 1, dang, y=y0)
    cho_ = [(x + 360, -1, y0 - 12, -30), (x - 125, 1, y0 - 36, -60), (x + 195, -1, y0, 0), (x + 85, -1, y0 - 40, -70)]
    N = [s.nguoi((*q, cho_[i][0]), cho_[i][1], dang if i % 2 == 0 else 'HC-MOT-009', y=cho_[i][2], z=cho_[i][3]) for i, q in enumerate(nghe)]
    nho, so = (hoi[0] if hoi else N[-1]), len(loi)
    lua_ = (x, y0 - 40)
    muc = [lua[0] + (lua[1] - lua[0]) * i / so for i in range(so + 1)]
    rong = dict(frame='AT', at=(x + 40, y0 - 165, 2.1))
    s.shot(**rong, cam='HC-CAM-001', cam_opts=dict(amount=.06), pre=1.4, post=.9, lines=[cau((K, loi[0]))], do=[(-.4, K, 'look', lua_), *((-.4, k, 'look', K) for k in N), *((-.4, k, 'emo', 'HC-MOT-064') for k in N), ('L0', K, 'gesture', 'HC-MOT-027', dict(amp=.7))])
    for i, q in enumerate(loi[1:]):
        k = N[i % len(N)]
        kx, ky, kh, kf = s.o(k)
        s.shot('AT', at=(kx + 24 * kf, ky - .50 * kh, 5.0), cam='HC-CAM-018', pre=.6, post=1.0, lines=[cau((K, q))], do=[(-.4, k, 'look', K), ('L0+.4', k, 'emo', ('HC-MOT-061', 'HC-MOT-056', 'HC-MOT-054')[i % 3]), ('L0e+.1', k, 'look', lua_)])
    if hoi:
        kx, ky, kh, kf = s.o(nho)
        s.shot('AT', at=(kx + 24 * kf, ky - .50 * kh, 5.0), cam='HC-CAM-018', pre=.4, post=.5, lines=[cau(hoi)], do=[(-.4, nho, 'look', K), (-.2, nho, 'emo', 'HC-MOT-061')])
    s.shot(**rong, cam='HC-CAM-002', cam_opts=dict(amount=.10, sink=8.), dur=5.0, pre=2.3, post=1.8, lines=[cau((K, ket), vol=.7)] if ket else [],
           do=[(-.02, nho, 'base', 'HC-MOT-012' if dang == 'HC-MOT-005' else dang, dict(fade=.01)), (-.02, nho, 'set', dict(lid=0., head=20., neck=16., bend=26.), dict(fade=.01)), *((-.4, k, 'look', lua_) for k in N if k != nho), (.3, K, 'look', nho), *([('L0e+.4', K, 'look', lua_)] if ket else [])])
    n = so + (1 if hoi else 0)
    moc = [*range(so), n]                                                                                              # sức lửa đổi ở mỗi nhát cắt, không đổi giữa hình
    for i, m in enumerate(moc):
        s.vfx('HC-VFX-076', x, y0 + 6, z=5, t0=f'S{m}', t1=f'S{moc[i + 1]}' if i + 1 < len(moc) else None, lua=muc[i], s=.72)
    return s


@asset('HC-TPL-036', 'Hai người làm việc cạnh nhau, nói mà không nhìn nhau', deps=('HC-CHR-082', 'HC-CHR-083', 'HC-BG-028', 'HC-PRP-006', 'HC-PRP-044', 'HC-PRP-057', 'HC-MOT-054', 'HC-MOT-062', 'HC-MOT-169', 'HC-CAM-001', 'HC-CAM-018'),
       basis='hai người cùng quay một phía, tay không nghỉ; lời khó nói làm một đôi tay dừng, hai cái nhìn lệch nhau một nhịp nên không ai biết người kia đã nhìn',
       demo=dict(loi=[('A', 'Mai lấy cỏ khô về sớm nhé.'), ('B', 'Vâng.')], nang=('A', 'Thằng con tôi cũng hay ngồi chỗ ấy.')))
def canh_nhau(loi, nang, id='T36', bg='HC-BG-028', look='med_lang_chieu', hai=(('A', 'HC-CHR-082'), ('B', 'HC-CHR-083')), viec=(('HC-MOT-169', {'f': ('HC-PRP-057', dict(gio=.2))}), ('HC-MOT-169', {'f': ('HC-PRP-044', dict(chiec=4, gio=.2))})), x=960, cach=230, huong=(1, 1), ngoi=('HC-PRP-006', {}), truoc=None, bg_opts=None, space='outdoor'):
    """loi: chuyện việc, nói trống. nang: (khóa, câu) câu nặng nhất, nói ngoài khung trong lúc đôi tay người kia dừng. viec: (mã cử chỉ làm việc, vật cầm tay {'n':…, 'f':…}) của từng người, chọn mã tự lặp (162, 163, 167, 169...).
    huong: (1, 1) cùng nhìn một phía, (-1, 1) tựa lưng. ngoi: vật ngồi, None nếu đứng hay ngồi xổm. truoc: (mã, y so với sàn, {tùy chọn}) vật việc chung đặt trước hai người."""
    s = Canh(id, 'Làm việc cạnh nhau', bg, look, bg_opts, space)
    X = x - cach / 2, x + cach / 2
    A, B = (s.nguoi((*hai[i], X[i]), huong[i], viec[i][0], hold=viec[i][1], z=i * 2) for i in (0, 1))
    if ngoi:
        for i in (0, 1):
            s.prop(ngoi[0], X[i], z=-10 + i, **(ngoi[1] if len(ngoi) > 1 else {}))
    if truoc:
        s.prop(truoc[0], x + 30, y=s.san + truoc[1], z=20, **(truoc[2] if len(truoc) > 2 else {}))
    n = nang[0]
    im = B if n == A else A
    viec_ = {k: (s.o(k)[0] + .28 * s.o(k)[2] * s.o(k)[3], s.san - .42 * s.o(k)[2]) for k in (A, B)}
    doi = dict(frame='AT', at=(x + 20, s.san - 170, 2.35), cam='HC-CAM-018')
    nghi = do_dai(nang[1]) + 5.7                                       # tay dừng từ câu nặng cho tới nửa sau cảnh cuối rồi mới làm tiếp
    s.shot(**doi, pre=1.6, post=1.1, gap=.9, lines=[cau(q) for q in loi], do=[(-.4, k, 'look', viec_[k]) for k in (A, B)])
    kx, ky, kh, f = s.o(im)
    s.shot('AT', at=(kx + .20 * kh * f, ky - .55 * kh, 4.9), cam='HC-CAM-018', pre=.7, post=1.5, lines=[cau(nang, vol=.75)], do=[('L0+.6', im, 'set', dict(nw=1., nx=.235, ny=.40, fw=1., fx=.255, fy=.395), dict(fade=.3, dur=nghi)), ('L0+.2', im, 'emo', 'HC-MOT-054')])
    s.shot(**{**doi, 'cam': 'HC-CAM-001'}, cam_opts=dict(amount=.06), dur=6.4, do=[(.5, im, 'look', n), (2.0, im, 'look', viec_[im]), (2.7, n, 'look', im), (2.7, n, 'emo', 'HC-MOT-062'), (4.2, n, 'look', viec_[n])])
    return s


@asset('HC-TPL-037', 'Đèn các nhà bật lên lần lượt', deps=('HC-CHR-040', 'HC-CHR-043', 'HC-BG-052', 'HC-MOT-009', 'HC-MOT-052', 'HC-MOT-054', 'HC-MOT-064', 'HC-MOT-135', 'HC-CAM-002', 'HC-CAM-018', 'HC-VFX-062', 'HC-VFX-076'),
       basis='đèn bật tới đâu người ngồi trên cao gọi tên nhà tới đó; ngọn cuối cùng là của chính họ',
       demo=dict(ten=[('BE', 'Nhà bà Tư kìa!'), ('ONG', 'Nhà thầy giáo.'), ('BE', 'Lò bánh. Rồi cả xóm dưới!')], minh=('ONG', 'Còn nhà mình nữa.')))
def den_lan_luot(ten, minh=None, id='T37', bg='HC-BG-052', look='ww3_mat_dien', ngoi=(('BE', 'HC-CHR-043'), ('ONG', 'HC-CHR-040')), x=(300, 610), y=1012, co=1.7, dau=(860, 720), dat='#141a26', lua=.55, bg_opts=None, space='outdoor'):
    """ten: các câu gọi tên nhà theo thứ tự đèn bật. minh: câu trước khi thắp ngọn của chính mình (một bếp lửa nhỏ giữa hai người; lua=0 thì bỏ). ngoi: người ngồi trên cao, x là chỗ ngồi, y là chân, co là cỡ người.
    dau: ngôi nhà sáng đầu tiên. dat: màu núi, chọn gần màu trời của bối cảnh; bối cảnh chỉ còn lộ phần trời phía trên."""
    s = Canh(id, 'Đèn bật lần lượt', bg, look, bg_opts, space)
    K = [s.nguoi((*q, x[i]), 1, 'HC-MOT-009' if i % 2 == 0 else 'HC-MOT-135', y=y - 14 * i, scale=co, z=10 - i) for i, q in enumerate(ngoi)]
    lang = 1180, 760
    toan = dict(frame='AT', at=(960, 560, 1.12))
    s.shot(**toan, cam='HC-CAM-018', dur=2.6, do=[(-.4, k, 'look', lang) for k in K] + [(-.4, k, 'emo', 'HC-MOT-054') for k in K])
    s.shot(**toan, cam='HC-CAM-018', pre=1.5, post=.6, gap=1.0, lines=[cau(q) for q in ten[:2]], do=[(.6, k, 'emo', 'HC-MOT-064') for k in K])
    giua = (x[0] + x[-1]) / 2
    s.shot('AT', at=(giua + 110, y - 165 * co, 1.9), cam='HC-CAM-018', pre=.8, post=1.0, gap=.8, lines=[cau(q) for q in ten[2:]], dur=2.6, do=[(.3 + .5 * i, k, 'emo', 'HC-MOT-052') for i, k in enumerate(K)])
    s.shot(**toan, cam='HC-CAM-002', cam_opts=dict(amount=.08, sink=0.), dur=5.6, pre=1.2, post=3.2, lines=[cau(minh)] if minh else [], do=[*([('L0+.2', k, 'look', minh[0]) for k in K if k != minh[0]] if minh else []), *(('L0e+1.6' if minh else 2.5, k, 'look', lang) for k in K)])
    s.vfx('HC-VFX-062', 0, 0, z=-300, t0='S0', t1='S1', tu=99., xong=120., dau=dau, dat=dat)
    s.vfx('HC-VFX-062', 0, 0, z=-300, t0='S1', tu=.6, xong=.6 + 3.4 + sum(do_dai(q[1]) + .9 for q in ten), dau=dau, dat=dat)
    if lua:
        s.vfx('HC-VFX-076', giua - 8, y - 14, z=12, t0='S3+' + str(round(1.8 + (do_dai(minh[1]) if minh else 0), 2)), lua=lua, s=.72)
    return s


@asset('HC-TPL-038', 'Tiếng gõ cửa đêm, cả nhà nín lặng', deps=('HC-CHR-095', 'HC-CHR-096', 'HC-CHR-097', 'HC-CHR-118', 'HC-BG-075', 'HC-MOT-016', 'HC-MOT-042', 'HC-MOT-057', 'HC-MOT-062', 'HC-MOT-234', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-013', 'HC-SFX-162'),
       basis='ba giây không tiếng động nào dài hơn mọi câu thoại; các đầu quay từng người một, đèn hạ xuống, rồi người ngoài cửa hóa ra chỉ trả cái rổ',
       demo=dict(loi=[('BA', 'Lửa còn đủ tới sáng đấy.')], ngoai='Bà ơi, cháu trả cái rổ.', ra=('BE', 'Cháu ra mở cho.')))
def go_cua(loi, ngoai=None, id='T38', bg='HC-BG-075', look='ww1_lan_dem', nha=(('BA', 'HC-CHR-095', 1330), ('BE', 'HC-CHR-096', 1190), ('CHU', 'HC-CHR-097', 1480)), khach=('KHACH', 'HC-CHR-118'), cua=(965, 520), tieng='Cộc. Cộc. Cộc.', go='HC-SFX-162', suyt=None, ra=None, den=(.95, .52), im=3.2, bg_opts=None, space='room'):
    """loi: chuyện đang dở thì có tiếng gõ. nha: (khóa, mã, x[, dáng]) người trong nhà, đứng một bên cửa. cua: (x, y) giữa cánh cửa trên bối cảnh. tieng: chữ nhỏ báo tiếng gõ, None để chỉ dùng tiếng `go`. suyt: khóa người ra hiệu im, mặc định là người đầu.
    ngoai: câu của người ngoài cửa, làm cả nhà thở ra; None thì cảnh dừng ở quãng im. ra: (khóa, câu) người ra mở cửa. den: độ sáng trước và sau khi vặn nhỏ đèn; im: số giây không tiếng động."""
    s = Canh(id, 'Tiếng gõ cửa đêm', bg, look, bg_opts, space)
    f = -1 if s.cho(nha[0][2]) > cua[0] else 1
    K = [s.nguoi(q, f if i else -f, NGHE_, z=-i) for i, q in enumerate(nha)]
    s.cast(khach[0], ma(khach[1])[0], x=cua[0], hidden=True)
    gan = min(K, key=lambda k: abs(s.o(k)[0] - cua[0]))
    chu, bx = suyt or K[0], sum(s.o(k)[0] for k in K) / len(K)
    nhom = dict(frame='AT', at=(bx, s.san - 200, 2.2))
    chung_ = dict(frame='AT', at=((bx + cua[0]) / 2, s.san - 285, 1.5))
    goc = lambda t0, dai: s.text(tieng, t0, dai, x=960, y=930, fade=.12, **NHO) if tieng else None
    s.shot(**nhom, cam='HC-CAM-018', pre=.8, post=1.1, lines=[cau(q) for q in loi], do=[(-.4, k, 'look', loi[0][0]) for k in K if k != loi[0][0]] + [(-.4, loi[0][0], 'look', K[1] if len(K) > 1 else cua)], sfx=[('E-.85', go, 0)])
    s.shot(**chung_, cam='HC-CAM-018', dur=im, do=[*((.15 + .32 * i, k, 'face', f) for i, k in enumerate(K)), *((.12 + .32 * i, k, 'look', cua) for i, k in enumerate(K)), *((.2 + .32 * i, k, 'emo', 'HC-MOT-057') for i, k in enumerate(K)), (.7 + .32 * len(K), chu, 'gesture', 'HC-MOT-042')])
    s.shot('AT', at=(cua[0], cua[1] + 40, 2.5), cam='HC-CAM-001', cam_opts=dict(amount=.05), dur=2.3, sfx=[(1.0, go, 1)], do=[(-.02, k, 'hide') for k in K] + [('E-.02', k, 'show') for k in K])
    s.shot(**nhom, cam='HC-CAM-018', dur=2.2, pre=.7, post=.9, lines=[cau((khach[0], ngoai), space='phone')] if ngoai else [], do=[*san(chu, at=-.02), *((-.4, k, 'look', cua) for k in K), *([('L0e-.3', k, 'emo', 'HC-MOT-062') for k in K] + [('L0e+.05', chu, 'gesture', 'HC-MOT-234')] if ngoai else [])])
    if ngoai:
        s.shot(**chung_, cam='HC-CAM-018', dur=3.0, pre=.6, post=1.4, lines=[cau(ra)] if ra else [], do=[(.2, ra[0] if ra else gan, 'move', cua[0] - 70 * f, dict(speed=1.1)), *((.4, k, 'look', chu) for k in K if k != (ra[0] if ra else gan))])
    goc('S0+' + str(round(.8 + sum(do_dai(q[1]) for q in loi) + .3 * (len(loi) - 1) + .4, 2)), 'S1+.5')
    goc('S2+1.0', 'S3-.1')
    s.quiet('S1', 'S2+.9')
    if den:
        s.vfx('HC-VFX-013', 0, 0, screen=True, t0='S1', opts=dict(keys=((0, den[0]), (1.6, den[0]), (2.3, den[1]), (90, den[1])), x=1150 if f < 0 else 770, y=560, reach=1250, c='#4a2a14', dark='#07070d'))
    return s


@asset('HC-TPL-039', 'Đồ vật cũ dưới đèn bảo tàng, người xem chỉ là bóng', deps=('HC-CHR-033', 'HC-CHR-040', 'HC-CHR-042', 'HC-CHR-151', 'HC-CHR-152', 'HC-BG-053', 'HC-PRP-160', 'HC-MOT-016', 'HC-MOT-017', 'HC-MOT-054', 'HC-CAM-001', 'HC-CAM-018', 'HC-VFX-013'),
       basis='đồ vật là thứ duy nhất rõ màu; người xem chỉ còn là bóng, vài bóng dừng lại quay mặt về tủ, vài bóng đi ngang; bóng nhỏ nhất là người duy nhất hỏi',
       demo=dict(nhan='Thư viết trên thẻ gỗ, không rõ ai viết', hoi='Người viết có về nhà không ạ?'))
def tu_kinh(nhan, hoi=None, id='T39', bg='HC-BG-053', look='trung_tinh', vat=('HC-PRP-160', dict(vat='go')), cao_vat=262, x=960, be_=None, xem=(('HC-CHR-042', -505, 1), ('HC-CHR-152', 520, -1)), qua=('HC-CHR-040', 'HC-CHR-151'), so=2, nho=('HC-CHR-033', -352), dap=None, gan=3.2, toc=120, den='#fff1d0', toi='#05070b', bg_opts=None, space='hall'):
    """nhan: dòng chữ trên nhãn (ngắn hơn 45 chữ cái). hoi: câu của đứa trẻ đứng xem; dap: câu người lớn đáp, None thì chỉ có im lặng. vat: (mã đạo cụ, {tùy chọn}), tủ kính đứng sẵn dưới sàn hoặc vật rời đặt trên bệ be_; cao_vat: tâm vật cao hơn sàn bao nhiêu, có bệ thì là độ cao mặt bệ.
    xem: (mã, lệch ngang, hướng mặt) những người đã dừng lại trước tủ, quay về hiện vật; nho: (mã, lệch ngang) đứa trẻ; qua: mã những người đi ngang phía sau mà không dừng, so: số người ấy, toc: tốc độ. Mọi người chỉ còn là bóng nên chọn vóc khác nhau."""
    s = Canh(id, 'Đồ vật dưới đèn bảo tàng', bg, look, bg_opts, space)
    if be_:
        s.prop(be_[0], x, z=-30, **(be_[1] if len(be_) > 1 else {}))
    s.prop(vat[0], x, y=s.san - (cao_vat if be_ else 0), z=-20, **(vat[1] if len(vat) > 1 else {}))
    s.cast('BE_XEM', nho[0], x=x + nho[1], hidden=True), s.cast('NGUOI', ma(xem[0][0])[0], x=x + xem[0][1], hidden=True)
    bong = dict(dim=.96)                                                                                               # mỗi bóng một đám riêng ở hàng xa nhất: chỉ hàng xa mới tối hết cỡ
    for i in range(so):
        lech = random.Random(f'{id}{20 + i}').uniform(-.26, .26)                                                       # lõi xê dịch chỗ đứng theo hạt giống; bù lại để các bóng cách đều, không dính nhau
        x0 = x - 185 - (toc * 8.2 + 40) * i - (.25 + lech) * 6000                                                            # người sau qua lưng khách xem trong lúc khung đang cận: về khung toàn thì đã ở khoảng trống cạnh tủ, hai bóng đen không chập làm một
        s.crowd([qua[i % len(qua)]], 1, x0, x0 + 6000, s.san - 34, s.san + 5966, ['HC-MOT-017'], faces=1, seed=20 + i, s0=.92, s1=.92, drift=toc, **bong)
    for i, (c, dx, f) in enumerate((*xem, (nho[0], nho[1], 1 if nho[1] < 0 else -1))):
        s.crowd([c], 1, x + dx, x + dx + 1, s.san + 58 - (10 if i == len(xem) else 0), s.san + 240, ['HC-MOT-016'], faces=f, seed=40 + i, s0=1.3, s1=1.3, emo=['HC-MOT-054'], **bong)
    toan = dict(at=(x, s.san - 250, 1.5))
    s.shot('AT', **toan, cam='HC-CAM-001', cam_opts=dict(amount=.05), dur=4.0)
    s.shot('AT', at=(x, s.san - cao_vat - (40 if be_ else 0), gan), cam='HC-CAM-001', cam_opts=dict(amount=.10), dur=4.2)
    s.shot('AT', **toan, cam='HC-CAM-018', dur=4.6, pre=1.3, post=2.2, lines=([cau(('BE_XEM', hoi))] if hoi else []) + ([cau(('NGUOI', dap), wait=1.4)] if dap else []))
    s.text(nhan, 'S1+.5', 'S1+3.9', y=965, fade=.4, **NHO)
    s.vfx('HC-VFX-013', 0, 0, screen=True, opts=dict(keys=((0, .80), (90, .80)), x=960, y=540, reach=760, c=den, dark=toi))
    return s


@asset('HC-TPL-040', 'Người ghi sổ dừng bút trước một dòng', deps=('HC-CHR-123', 'HC-CHR-140', 'HC-BG-031', 'HC-PRP-003', 'HC-PRP-009', 'HC-PRP-070', 'HC-PRP-109', 'HC-MOT-005', 'HC-MOT-031', 'HC-MOT-032', 'HC-MOT-041', 'HC-MOT-054', 'HC-CAM-018', 'HC-VFX-013', 'HC-VFX-019'),
       basis='tên hiện đều theo nhịp đọc; tới một dòng thì nhịp gãy, trang chỉ có dấu chấm mực; người đọc giục, người ghi vẫn không viết',
       demo=dict(ten=['Nhà số một, đủ.', 'Nhà số ba, đủ.', 'Nhà số năm, đủ.'], dung='Nhà số bảy.', giuc='Sao không ghi?', ket='Để tôi đếm lại đã.'))
def dung_but(ten, dung, id='T40', bg='HC-BG-031', look='ww1_lan_dem', ghi=('GHI', 'HC-CHR-123'), doc=('DOC', 'HC-CHR-140'), x=600, giuc=None, ket=None, viet_=None, ban=('HC-PRP-009', dict(bat=0, noi=False)), xa_ban=300, ghe='HC-PRP-109', so_=('HC-PRP-070', {}), nang=150, xa_so=205, but='HC-PRP-003', dang='HC-MOT-005', chu='#fff6e2', bg_opts=None, toi='#0a0a10', space='room'):
    """ten: các dòng đã đọc và ghi xong (ba tới năm dòng ngắn). dung: dòng đọc lên mà không ghi được. giuc: câu người đọc giục; ket: câu người ghi. viet_: chữ cuối cùng ghi vào chỗ trống, None thì bỏ trắng.
    ghi: người ghi, ngồi bên trái khung; doc: người đọc, chỉ có tiếng. ban, ghe, so_, but: bàn, ghế, sổ, bút cầm tay (ngồi chiếu ghi thẻ tre: dang='HC-MOT-008', ban=('HC-PRP-020', {}), xa_ban=170, ghe=None, so_=None, nang=72, xa_so=150, but='HC-PRP-016'); xa_ban: tim bàn cách người ghi, nang: độ cao mặt bàn, xa_so: sổ cách người ghi. Nửa phải khung là trang sổ: chữ viết hiện trên nền tối."""
    s = Canh(id, 'Dừng bút trước một dòng', bg, look, bg_opts, space)
    G = s.nguoi((*ghi, x), 1, dang, hold={'n': but} if but else None)
    s.cast(doc[0], ma(doc[1])[0], x=x + 1200, hidden=True)
    if ghe:
        s.prop(ghe, x, z=-5)
    if ban:
        s.prop(ban[0], x + xa_ban, z=6, **(ban[1] if len(ban) > 1 else {}))
    so_dat = x + xa_so, s.san - nang
    if so_:
        s.prop(so_[0], so_dat[0], y=so_dat[1], z=7, scale=.62, **(so_[1] if len(so_) > 1 else {}))
    h = s.o(G)[2]
    khung = dict(frame='AT', at=(x + 245, s.san - 185, 2.35), cam='HC-CAM-018')
    n = len(ten)
    buoc = min(108, 330 / n)                                    # càng nhiều dòng càng sít, để hàng chấm luôn nằm trên mọi thứ bày trên bàn
    c0, size = 142, min(82, round(buoc * .8))
    nhip = [do_dai(q) + 1.0 for q in ten]
    tay_ = s.tay(G, ('n', min(so_dat[0] - 40, x + .36 * h), so_dat[1] - 22), ('f', min(so_dat[0] - 70, x + .28 * h), so_dat[1] - 8))
    s._cho += san(G, at=-9., kenh=tay_)
    s.shot(**khung, pre=.7, post=.8, gap=1.0, lines=[cau((doc[0], q), vol=.8) for q in ten], do=[(-.4, G, 'look', so_dat), *((f'L{i}+.1', G, 'gesture', 'HC-MOT-031') for i in range(n))])
    s.shot('MCU', on=[G], cam='HC-CAM-018', dx=70, pre=.6, post=1.9, lines=[cau((doc[0], dung), vol=.8)], do=[(-.4, G, 'look', so_dat), ('L0e', G, 'gesture', 'HC-MOT-032'), ('L0e+.2', G, 'emo', 'HC-MOT-054')])
    s.shot(**khung, dur=4.4, pre=1.1, post=1.5, gap=.8, lines=([cau((doc[0], giuc), vol=.8)] if giuc else []) + ([cau((G, ket))] if ket else []), do=[*san(G, kenh=tay_), (-.4, G, 'look', so_dat), *([('L0e+.2', G, 'look', (x + 700, s.san - 260))] if giuc else []),
               ('E-1.7', G, 'set', s.tay(G, ('n', so_dat[0] - 58, so_dat[1] - 7), ('f', so_dat[0] - 78, so_dat[1] - 8)), dict(fade=.5)), ('E-1.5', G, 'look', so_dat), ('E-1.2', G, 'gesture', 'HC-MOT-041')])          # bút hạ hẳn xuống mặt bàn
    if toi:
        s.vfx('HC-VFX-013', 0, 0, z=40, screen=True, opts=dict(keys=((0, .84), (90, .84)), x=430, y=640, reach=760, c='#4a2a14', dark=toi))
    X, chan_ = 1090, lambda i: c0 + i * buoc
    t = .7
    for i, q in enumerate(ten):
        for a, b, k in (('S0+' + str(round(t + .1, 2)), 'S1', dict(speed=13.)), ('S2-.155', None, dict(speed=4e5, nib=False))):
            s.vfx('HC-VFX-019', X, chan_(i), z=60, screen=True, t0=a, t1=b, lines=[q], size=size, c=chu, **k)
        t += nhip[i]
    s.vfx('HC-VFX-019', X, chan_(n), z=60, screen=True, t0='S2-.155', t1='E-1.6' if viet_ else None, lines=['. . . . . . . .'], size=size, c=chu, speed=4e5, nib=False)          # chữ hiệu ứng chờ .15 giây mới ra: gọi sớm chừng ấy để đủ chữ ngay khung đầu sau nhát cắt
    if viet_:
        s.vfx('HC-VFX-019', X, chan_(n), z=60, screen=True, t0='E-1.6', lines=[viet_], size=size, c=chu, speed=13.)
    return s
