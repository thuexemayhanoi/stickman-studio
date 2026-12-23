"""Khung người và bộ áo dựng sẵn: tỉ lệ theo tuổi, giới, tầm vóc; mỗi nhân vật vẫn tự đổi số để không ai giống ai."""
from ...core import parts as P
from ...core.draw import lerp
from . import kit_ao as A

NAM = dict(h=1., head=.112, neck=.044, torso=.272, thigh=.236, shin=.232, shoulder=.072, hip=.044, arm_w=.031, leg_w=.037, hand=.024, foot=.082, long=1.06, wide=.95, jaw=.80, eye=.92, nose=1.05, brow_w=1.2)
NU = dict(h=.93, head=.119, neck=.046, torso=.262, thigh=.234, shin=.228, shoulder=.056, hip=.050, arm_w=.026, leg_w=.032, hand=.019, foot=.068, long=1.05, wide=.94, jaw=.64, eye=1.08, nose=.78, brow_w=.75, lip=1.15)
ONG = dict(h=.92, head=.118, neck=.050, torso=.258, thigh=.222, shin=.222, shoulder=.058, hip=.044, hunch=16, arm_w=.027, leg_w=.032, hand=.024, foot=.080, age=1., long=1.10, wide=.92, jaw=.68, eye=.82, nose=1.35, brow_w=1.3, lip=.8)
BA = dict(h=.86, head=.126, neck=.046, torso=.250, thigh=.220, shin=.216, shoulder=.052, hip=.050, hunch=15, arm_w=.025, leg_w=.031, hand=.021, foot=.070, age=1., long=1.03, wide=.97, jaw=.64, eye=.84, nose=1.15, brow_w=.8, lip=.85)


def DA(c):
    """Màu da dạng bộ ba số cho tay trần, chân trần, thân trần: bộ nhuộm vải của đám đông (revary) chỉ đổi mã màu dạng chữ nên không nhuộm nhầm da."""
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def be(tuoi, **k):
    """Trẻ 5 → 14 tuổi: đầu to dần nhỏ lại, chân dài ra."""
    q = max(0., min(1., (tuoi - 5) / 9))
    b = dict(h=lerp(.54, .82, q), head=lerp(.192, .138, q), neck=lerp(.018, .038, q), torso=lerp(.262, .258, q), thigh=lerp(.196, .226, q), shin=lerp(.190, .224, q), shoulder=lerp(.050, .054, q), hip=lerp(.048, .044, q),
             upper=lerp(.140, .150, q), fore=lerp(.134, .146, q), arm_w=lerp(.036, .029, q), leg_w=lerp(.044, .034, q), hand=lerp(.031, .024, q), foot=lerp(.098, .082, q), long=1.0, wide=1.0, jaw=.72, eye=lerp(1.16, 1.08, q), nose=.62, brow_w=.75)
    return {**b, **k}


def ng(mau, **k):
    return {**mau, **k}


def giao_linh(c, vien, lung='#4a3a2c', dai=.27, eo=.050, nguc=.058, hong=.058, loe=.072, loe_t=None, co=.020, vat=True, nep=2, bung=.056, that='day', vien_ta=None, cl='#d8cba8'):
    """Áo giao lĩnh vạt chéo, thắt lưng. dai: tà dưới dọc theo chân."""
    w = [('trunk', P.torso, dict(c=c, chest=nguc, waist=eo, hip=hong)),
         ('skirt', A.vay, dict(c=c, dai=dai, eo=eo, hong=hong, loe=loe, loe_t=loe_t, nep=nep, vat=vat, vien=vien_ta)),
         ('collar', P.cross_collar, dict(c=vien, w=co, c2=cl))]
    if that == 'day':
        w.append(('skirt', P.belt, dict(c=lung, u=.12, w=.018, half=bung, knot=True)))
    elif that == 'ban':
        w.append(('skirt', P.sash, dict(c=lung, u=.12, w=.034, half=bung, tail=.14)))
    elif that:
        w.append(('skirt', P.belt, dict(c=lung, u=.12, w=.026, half=bung, buckle='#8a7a4a')))
    return w


def ao_ngan(c, vien=None, dai=.10, nguc=.060, eo=.055, hong=.058, loe=.062, lung=None, co='tron', nep=1, bung=.058):
    """Áo lao động suông, không nhấn eo: thân và tà ngắn liền nhau."""
    w = [('trunk', P.torso, dict(c=c, chest=nguc, waist=eo, hip=hong)), ('skirt', A.vay, dict(c=c, dai=dai, eo=eo, hong=hong, loe=loe, nep=nep, vien=vien))]
    if lung:
        w.append(('skirt', P.belt, dict(c=lung, u=.10, w=.018, half=bung, knot=True)))
    if co == 'cheo':
        w.append(('collar', P.cross_collar, dict(c=vien or '#d8cba8', w=.017)))
    elif co == 'dung':
        w.append(('collar', P.stand_collar, dict(c=c, h=.034)))
    elif co == 've':
        w.append(('collar', P.lapel, dict(c=c, inner=vien or '#e4dcc8', depth=.34)))
    return w


def dam(c, dai=.40, eo=.040, nguc=.050, hong=.058, loe=.092, nep=3, vien=None, co=None):
    """Váy liền thân của đàn bà: eo thon, tà xòe theo chân."""
    w = [('trunk', P.torso, dict(c=c, chest=nguc, waist=eo, hip=.050)), ('skirt', A.vay, dict(c=c, dai=dai, u=.16, eo=eo + .004, hong=hong, loe=loe, nep=nep, vien=vien))]
    if co:
        w.append(('collar', P.lapel, dict(c=co, inner=co, depth=.16)))
    return w


def hai_quan(c, **k):
    return [('far_leg', A.quan, dict(side='f', c=c, **k)), ('near_leg', A.quan, dict(side='n', c=c, **k))]


def hai_ung(c, **k):
    return [('far_leg', A.ung, dict(side='f', c=c, **k)), ('near_leg', A.ung, dict(side='n', c=c, **k))]


def hai_tay(fn, **k):
    return [('far_arm', fn, dict(side='f', **k)), ('near_arm', fn, dict(side='n', **k))]


def hai_ong(c, **k):
    """Tay áo rộng hai bên."""
    return hai_tay(P.wide_sleeve, c=c, **k)


def ao_khoac(c, inner='#e4dcc8', dai=.13, nguc=.064, eo=.058, hong=.060, loe=.066, ve=.34, cuc='#3a3029', n=3, tui=True, khoa=None, nep=0, lung=None, bung=.060, vien=None):
    """Áo khoác, vét, bành tô: thân suông, ve lật hoặc cổ đứng (ve=0), khuy, túi. dai .13 = vét, .24 = quá gối nửa đùi, .36 = bành tô dài."""
    w = [('trunk', P.torso, dict(c=c, chest=nguc, waist=eo, hip=hong)), ('skirt', A.vay, dict(c=c, dai=dai, eo=eo, hong=hong, loe=loe, nep=nep, vat=True, vien=vien))]
    if tui:
        w.append(('skirt', P.pockets, dict(c=tui if isinstance(tui, str) else c, at=((-.02, .040), (-.02, -.034)), w=.036, h=.036)))
    if cuc:
        w.append(('trunk', P.buttons, dict(c=cuc, n=n, v=.020, lo=.10, hi=.90 - ve * 1.1)))
    w.append(('collar', P.lapel, dict(c=c, inner=inner, depth=ve)) if ve else ('collar', P.stand_collar, dict(c=c, h=.038)))
    if lung:
        w.append(('skirt', P.belt, dict(c=lung, u=.12, w=.026, half=bung, buckle='#a8935a')))
    return w


def so_mi(c='#e8e2d4', nguc=.056, eo=.048, hong=.050, cuc='#8a7f6c', co=True, lung='#3a2e26', dai=0.):
    """Áo sơ mi bỏ trong quần."""
    w = [('trunk', P.torso, dict(c=c, chest=nguc, waist=eo, hip=hong))]
    if dai:
        w.append(('skirt', A.vay, dict(c=c, dai=dai, eo=eo, hong=hong, loe=hong + .006, nep=1)))
    if cuc:
        w.append(('trunk', P.buttons, dict(c=cuc, n=4, v=.018, r=.0045)))
    if co:
        w.append(('collar', P.lapel, dict(c=c, inner=c, depth=.10)))
    if lung:
        w.append(('skirt', P.belt, dict(c=lung, u=.02, w=.022, half=hong, buckle='#b7a06a')))
    return w


def quan_yem(g, S, c='#4d5f73', hong=.058):
    """Yếm quần thợ: mảng ngực, hai dây vai, túi giữa. Quần đặt bằng trouser cùng màu. Lớp collar."""
    from ...core.draw import INK, shade
    k = A.quay(S)
    g.poly([S.trunk(.66, -.034 * k), S.trunk(.66, .044 * k), S.trunk(.22, hong * k), S.trunk(-.10, hong * k), S.trunk(-.10, -hong * k), S.trunk(.22, -hong * k)], c)
    for v0, v1 in ((-.028, -.034), (.038, .038)):
        g.curve([S.trunk(.64, v0 * k), S.trunk(.88, v1 * k), S.trunk(1.02, v1 * .9)], S.h * .015 + g.width, INK, cap='butt')
        g.curve([S.trunk(.64, v0 * k), S.trunk(.88, v1 * k), S.trunk(1.02, v1 * .9)], S.h * .015, c, cap='butt')
        g.ellipse(*S.trunk(.62, v0 * k), S.h * .007, S.h * .007, '#c9b06a', width=g.width * .5)
    if g.detail > .25:
        g.poly([S.trunk(.50, -.012 * k), S.trunk(.50, .030 * k), S.trunk(.30, .030 * k), S.trunk(.30, -.012 * k)], shade(c, .10), width=g.width * .7)
