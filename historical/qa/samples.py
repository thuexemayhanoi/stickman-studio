"""Mẫu kỹ thuật mã 9xx: ví dụ viết đúng hợp đồng cho từng loại. Không tính vào tổng tài sản."""
import math

from ..core import parts as P
from ..core.draw import shade
from ..core.registry import asset


@asset('HC-CHR-901', 'Mẫu: thợ trẻ khăn đỏ', era='ALL', basis='mẫu kỹ thuật')
def chr_worker():
    return dict(build=dict(h=1.), skin='#e9c79b', sleeve='#5d6a78', trouser='#474b52', shoe='#2f2620', hair_c='#231c1b', gait='HC-MOT-903',
                wear=[('trunk', P.torso, dict(c='#5d6a78')), ('skirt', P.skirt, dict(c='#5d6a78', length=.10, flare=.062)), ('trunk', P.buttons, {}),
                      ('collar', P.scarf, dict(c='#8f4a39')), ('hair', P.cap_hair, dict(c='#231c1b'))])


@asset('HC-CHR-902', 'Mẫu: cụ bà tạp dề', era='ALL', basis='mẫu kỹ thuật')
def chr_elder():
    return dict(build=dict(h=.88, hunch=14, age=1., eye=.85, jaw=.8), skin='#e6bf92', sleeve='#7c5f4b', trouser='#544536', shoe='#4a3a2c', cuff=1.4,
                hair_c='#a9a29a', gait='HC-MOT-903',
                wear=[('trunk', P.torso, dict(c='#7c5f4b')), ('skirt', P.skirt, dict(c='#7c5f4b', length=.40, flare=.075)), ('trunk', P.cross_collar, dict(c='#b7a27f')),
                      ('skirt', P.apron, {}), ('hair', P.cap_hair, dict(c='#a9a29a')), ('hair', P.bun, dict(c='#a9a29a', x=-.75, y=.55, r=.30))])


@asset('HC-MOT-901', 'Mẫu: đứng thở', era='ALL', basis='mẫu kỹ thuật')
def mot_stand():
    return dict(kind='base', dur=6., keys=[(0, dict(lean=2, n1=6, n2=16, rx=0.)), (2.8, dict(lean=3, n1=8, n2=19, rx=.012)), (4.4, dict(lean=1.5, n1=6, n2=15, rx=-.006))])


@asset('HC-MOT-902', 'Mẫu: xòe tay phân trần', era='ALL', basis='mẫu kỹ thuật')
def mot_open():
    return dict(kind='gesture', dur=1.8, keys=[(0, dict(n1=8, n2=20, hn='relax', shrug=0.)), (.45, dict(n1=38, n2=62, hn='open', shrug=.5)),
                                               (1.2, dict(n1=33, n2=70, hn='open', shrug=.4)), (1.8, dict(n1=8, n2=20, hn='relax', shrug=0.))])


@asset('HC-MOT-903', 'Mẫu: đi thường', era='ALL', basis='mẫu kỹ thuật')
def mot_walk():
    return dict(kind='gait', gait=dict(stride=.58, lift=.05, bounce=.012, lean=3., arm=24., speed=.62))


@asset('HC-MOT-904', 'Mẫu: buồn nén lại', era='ALL', basis='mẫu kỹ thuật')
def mot_sad():
    return dict(kind='face', dur=1., keys=[(0, dict(sad=.8, smile=-.35, looky=-.3, lid=.82, head=5, brow=.1))])


@asset('HC-BG-901', 'Mẫu: gian lán gỗ', era='ALL', basis='mẫu kỹ thuật')
def bg_room(b):
    b.floor = 900
    b.mark('ban', 1050)

    def wall(g):
        g.vgrad(-500, -300, 2920, 1220, ['#8d7a62', '#a08a6d', '#7d6a54'])
        rnd = g.rng('ván')
        for i in range(34):
            x = -480 + i * 88
            g.line([(x, -300), (x + rnd.uniform(-3, 3), 905)], 4, shade('#7d6a54', -.35), .6)
        g.rect(1250, 330, 260, 230, '#c9d6de', outline='#4b3c2e', width=12, shade_k=0)
        g.line([(1380, 330), (1380, 560)], 8, '#4b3c2e')
        g.line([(1250, 445), (1510, 445)], 8, '#4b3c2e')

    def bunks(g):
        for x in (80, 560, 1640):
            for y in (560, 740):
                g.rect(x, y, 330, 26, '#6a5138', outline=False)
                g.poly([(x + 6, y), (x + 40, y - 34), (x + 290, y - 30), (x + 326, y)], '#8c8d86', outline=False, smooth=True)
            for px in (x - 6, x + 322):
                g.rect(px, 470, 18, 430, '#5a432e', outline=False)

    def floor(g):
        g.vgrad(-500, 880, 2920, 520, ['#6b5540', '#4a3a2c'])
        for i in range(9):
            y = 890 + i * i * 6
            g.line([(-500, y), (2420, y)], 2 + i * .5, '#3c2f24', .55)

    def post(g):
        g.rect(-60, -300, 120, 1700, '#3b2c20', outline=False)
        g.rect(1850, -300, 150, 1700, '#3b2c20', outline=False)
    b.layer(.55, wall)
    b.layer(.78, bunks)
    b.layer(1., floor)
    b.layer(1.6, post, blur=7)
    b.light(1050, 640, 430, '#ffb25e', .55, flicker=.25)


@asset('HC-PRP-901', 'Mẫu: bàn thấp có đèn dầu', era='ALL', basis='mẫu kỹ thuật')
def prp_table(g):
    g.rect(-110, -112, 220, 14, '#7a5b3c')
    for x in (-98, 84):
        g.rect(x, -98, 14, 98, '#634830')
    g.rect(-16, -140, 32, 28, '#8f7a4a', r=5)
    g.ellipse(0, -158, 13, 20, '#ffdf9a')
    f = 1 + .12 * math.sin(g.t * 11)
    g.ellipse(0, -158, 4, 9 * f, '#fff6d8', outline=False, shade_k=0)
    g.glow(0, -158, 90, '#ffb25e', .5 * f)


@asset('HC-CAM-901', 'Mẫu: đẩy vào chậm', era='ALL', basis='mẫu kỹ thuật')
def cam_push(u, t, amount=.10):
    k = u * u * (3 - 2 * u)
    return dict(zoom=1 + amount * k, dx=6 * math.sin(t * .9), dy=4 * math.sin(t * .7 + 1))


@asset('HC-VFX-901', 'Mẫu: bụi sáng lơ lửng', era='ALL', basis='mẫu kỹ thuật')
def vfx_dust(g, dur, w=1600, h=700, n=46):
    rnd = g.rng('bụi')
    for _ in range(n):
        x, y, s, a, p = rnd.uniform(-w / 2, w / 2), rnd.uniform(-h, 0), rnd.uniform(1., 3.2), rnd.uniform(.12, .5), rnd.uniform(0, 6.28)
        g.ellipse(x + 26 * math.sin(g.t * .23 + p), y - (g.t * 9 * a) % h * .3, s, s, '#ffe9c4', outline=False, shade_k=0, alpha=a * (.6 + .4 * math.sin(g.t * .8 + p)))


@asset('HC-VFX-902', 'Mẫu: chuyển cảnh gạt mềm', era='ALL', basis='mẫu kỹ thuật', tags=('transition',))
def vfx_wipe(g, a, b, u):
    import skia
    g.c.drawImage(a, 0, 0)
    x = -400 + u * 2320
    if x > -400:
        fade = skia.GradientShader.MakeLinear([(x, 0), (x + 400, 0)], [0xFF000000, 0x00000000])
        g.c.saveLayer(None, None)
        g.c.drawImage(b, 0, 0)
        g.c.drawRect(skia.Rect.MakeWH(1920, 1080), skia.Paint(Shader=fade, BlendMode=skia.BlendMode.kDstIn))
        g.c.restore()
