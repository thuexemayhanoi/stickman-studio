"""Original rig drawings, room layers and small procedural overlays."""
from math import cos, pi, sin, tau
from random import Random

from PIL import Image, ImageDraw
from assets.odd_gym_250 import INK, CREAM, MINT, GOLD, BLUE, TAN, DARK
from .motion import NEUTRAL

EXPRESSIONS = ('neutral', 'happy', 'laugh', 'surprise', 'confused', 'sad', 'angry', 'tired')
LAYERS = ('back', 'mid', 'floor', 'foreground')
DRESSING = ('peg rail', 'stacked trays', 'small pennant', 'bolt tin', 'padded block',
            'paper rosette', 'floor cones', 'thread spool', 'bunting', 'reed jar',
            'peg rack', 'nested bowls')
PLOT_PROPS = {
    'pull sled': ('vật kéo',), 'fabric strip': ('dải',),
    'folded paper': ('giấy gấp',), 'missing-corner tile': ('vuông khuyết',),
}


def character(asset, channels=None, size=256, *, view=None, expression=None):
    p = asset['params']
    view = view or p['view']
    expression = expression or p['expression']
    a = p['rig'] == 'A'
    body, suit, accent = ('#783d35', '#b65742', '#f2a253') if a else ('#294657', '#3c677b', '#91ccbf')
    im = Image.new('RGBA', (256, 256))
    d = ImageDraw.Draw(im)

    dx, dy, lean, lx, ly, rx, ry, fx, fy, gx, gy = channels or NEUTRAL
    hip = (128+dx, 148+dy)
    chest = (hip[0]+lean, hip[1]-(54 if a else 64))
    x, y = chest[0], chest[1]-22
    profile = view == 'side'
    feet = ((128+fx, 208+fy), (128+gx, 208+gy))
    shoulder = 5 if profile else (13 if a else 18)
    for i, sign in enumerate((-1, 1)):
        foot = feet[i]
        origin = (hip[0]+sign*4, hip[1])
        knee = ((origin[0]+foot[0])/2+sign*5, (origin[1]+foot[1])/2)
        hand_dx, hand_dy = ((lx, ly), (rx, ry))[i]
        hand = (chest[0]+hand_dx, chest[1]+hand_dy+12)
        sh = (chest[0]+sign*shoulder, chest[1]+4)
        elbow = ((sh[0]+hand[0])/2+sign*5, (sh[1]+hand[1])/2+8)
        limb = body if i == 0 else suit
        d.line((origin, knee, foot), fill=limb, width=10 if a else 8, joint='curve')
        d.line((foot, (foot[0]+(1 if profile else sign)*(13 if a else 17), foot[1])),
               fill=body, width=8)
        d.line((sh, elbow, hand), fill=limb, width=9, joint='curve')
        d.ellipse((hand[0]-4, hand[1]-4, hand[0]+4, hand[1]+4), fill=accent)
    d.line((hip, chest), fill=suit, width=(19 if a else 25) if not profile else 14)
    d.line((chest[0]-shoulder, chest[1]+4, chest[0]+shoulder, chest[1]+4), fill=suit, width=12)
    if a:
        d.line((chest[0]-12, chest[1]+8, chest[0]+12, chest[1]+12), fill=accent, width=5)
        if view != 'back':
            d.polygon([(chest[0]-9,chest[1]+8),(chest[0]-20,chest[1]+16),
                       (chest[0]-8,chest[1]+20)], fill=accent)
    else:
        for off in (-6, 6) if not profile else (2,):
            d.line((chest[0]+off,chest[1]+12,hip[0]+off,hip[1]-5), fill=accent, width=3)
        if view == 'back':
            d.rounded_rectangle((chest[0]-15,chest[1]+10,chest[0]+15,chest[1]+37),
                                7, fill=body, outline=accent, width=2)
    w = (16 if a else 15) if profile else (23 if a else 19)
    h = 21 if a else 24
    box = (x-w, y-h, x+w, y+h)
    if a:
        d.ellipse(box, fill=body, outline=INK, width=2)
    else:
        d.rounded_rectangle(box, 8, fill=body, outline=INK, width=2)
    if view == 'back':
        d.arc((x-w+4, y-h+4, x+w-4, y+h-4), 194, 340, fill=accent, width=3)
    else:
        d.rounded_rectangle((x-w+4, y-12, x+w-3, y+13), 10 if a else 5, fill=CREAM)
        face(d, x+(4 if profile else 0), y, expression, profile)
        if profile:
            d.polygon([(x+w-1,y-4),(x+w+5,y),(x+w-1,y+4)], fill=CREAM)
    return im.resize((size, size), Image.Resampling.LANCZOS)


def face(d, x, y, expression, profile):
    for sign in ((1,) if profile else (-1, 1)):
        q = x + (0 if profile else sign*7)
        if expression == 'laugh':
            d.arc((q-4, y-6, q+4, y+1), 180, 360, fill=INK, width=2)
        elif expression == 'tired':
            d.line((q-3,y-2,q+3,y-2), fill=INK, width=2)
        else:
            radius = 2 if expression != 'surprise' else 3
            d.ellipse((q-radius,y-3-radius,q+radius,y-3+radius), fill=INK)
        tilt = {'angry':sign*3, 'sad':-sign*2, 'confused':3*sign}.get(expression, 0)
        if tilt:
            brow = y-9-(2 if expression == 'confused' and sign == 1 else 0)
            d.line((q-3, brow-tilt, q+3, brow+tilt), fill=INK, width=2)
    if expression == 'happy':
        d.arc((x-6,y-1,x+6,y+8), 0, 180, fill=INK, width=2)
    elif expression in ('sad', 'angry'):
        d.arc((x-5,y+4,x+5,y+12), 180, 360, fill=INK, width=2)
    elif expression in ('laugh', 'surprise', 'tired'):
        w, h = {'laugh':(7,7),'surprise':(4,7),'tired':(5,4)}[expression]
        d.ellipse((x-w,y+4,x+w,y+4+h), fill=INK)
    else:
        d.line((x-4,y+6,x+4,y+(8 if expression == 'confused' else 6)), fill=INK, width=2)


def layers(asset, size=256):
    p = asset['params']
    wall, trim, floor, layout = (p[k] for k in ('wall', 'trim', 'floor', 'layout'))
    images = {name: Image.new('RGBA', (270,480)) for name in LAYERS}
    d = ImageDraw.Draw(images['back'])
    d.rectangle((0,0,269,479), fill=wall)
    d.polygon(((0,0),(112,0),(243,288),(88,288)), fill='#fff8e9')
    d = ImageDraw.Draw(images['mid'])
    if layout in ('gym', 'hall', 'rest'):
        for x in (16,110,204):
            d.rounded_rectangle((x,60,x+49,220),19,fill=CREAM,outline=trim,width=3)
            d.line((x+24,66,x+24,214), fill=trim, width=2)
    elif layout in ('lab', 'workshop', 'craft', 'shelf'):
        for y in (94,180,249):
            d.rounded_rectangle((11,y,259,y+7),3,fill=trim)
            for x in (26,77,131,193):
                d.rounded_rectangle((x,y-25-(x%3)*6,x+25,y),4,fill=wall,outline=trim,width=2)
    elif layout in ('puzzle', 'course'):
        for y in (82,154,225):
            for x in (20,84,148,212):
                d.rounded_rectangle((x,y-33,x+39,y),5,outline=trim,width=3)
                d.line((x+9,y-11,x+28,y-11),fill=trim,width=2)
    else:
        for i in range(5):
            d.arc((22+i*13,68+i*11,248-i*13,251-i*11),195,345,fill=trim,width=4)
    d = ImageDraw.Draw(images['floor'])
    d.rectangle((0,286,269,479), fill=floor)
    d.rectangle((0,285,269,294), fill=trim)
    for x in range(-100, 421, 60):
        d.line((x,479,135+(x-135)*.42,295), fill=trim, width=1)
    d.polygon(((53,338),(214,338),(245,414),(22,414)), fill=wall, outline=trim, width=2)
    d = ImageDraw.Draw(images['foreground'])
    for x, sign in ((-12,1),(282,-1)):
        d.ellipse((x-32,433,x+32,473),fill=trim)
        d.line((x,450,x+sign*31,427),fill=trim,width=6)
        d.line((x,461,x+sign*36,450),fill=trim,width=5)
    dims = (round(size*9/16),size)
    return {name: im.resize(dims, Image.Resampling.LANCZOS) for name,im in images.items()}


def prop(asset, size):
    p = asset['params']
    shape, v = p['shape'], p['variant']
    im = Image.new('RGBA', (200,200))
    d = ImageDraw.Draw(im)
    c = (MINT,GOLD,BLUE,TAN)[v]
    def box(b, fill=c, r=5):
        d.rounded_rectangle(b,r,fill=fill,outline=INK,width=3)
    def poly(points, fill=c):
        d.polygon(points,fill=fill,outline=INK,width=3)
    if shape == 'peg rail' or shape == 'peg rack':
        box((28,60,172,113),TAN)
        for i in range(2+v+(shape=='peg rack')*2):
            x=48+25*i
            d.line((x,91,x,135-i%2*11),fill=INK,width=8)
            box((x-6,125-i%2*11,x+6,138-i%2*11))
    elif shape in ('stacked trays','nested bowls'):
        for i in range(3+v):
            y=151-24*i
            if shape == 'nested bowls':
                d.ellipse((31+i*8,y-29,169-i*8,y+2),fill=(TAN,BLUE,MINT,GOLD)[i],
                          outline=INK,width=3)
                d.arc((42+i*8,y-27,158-i*8,y-11),0,180,fill=CREAM,width=2)
            else:
                poly([(29+i*8,y-16),(171-i*8,y-16),(151-i*6,y),(49+i*6,y)],
                     (TAN,BLUE,MINT,GOLD)[i])
    elif shape in ('small pennant','bunting'):
        if shape == 'bunting':
            d.arc((22,29,177,94),0,180,fill=INK,width=4)
            for x,y in ((32,73),(67,87),(103,93),(139,82)):
                poly([(x,y),(x+30,y-4),(x+17,y+29+8*v)],GOLD if x%2==0 else BLUE)
        else:
            d.line((56,33,56,161),fill=INK,width=7)
            poly([(60,44),(163,61+18*v),(60,109)])
            box((34,158,82,170),TAN)
    elif shape == 'bolt tin':
        box((44,67,155,157))
        box((37,53,162,76),TAN)
        for x in (66,97,128):
            d.regular_polygon((x,112,8+2*v),6,fill=CREAM,outline=INK)
    elif shape == 'padded block':
        box((33,63,167,148),c,23+v*6)
        d.line((48,131,152,131),fill=CREAM,width=4)
        box((82,82,118,94),TAN)
    elif shape == 'paper rosette':
        for i in range(6+2*v):
            a=i*tau/(6+2*v)
            x,y=100+43*cos(a),98+43*sin(a)
            d.ellipse((x-24,y-24,x+24,y+24),fill=c,outline=INK,width=2)
        d.ellipse((78,76,122,120),fill=GOLD,outline=INK,width=3)
    elif shape == 'floor cones':
        for i in range(2+v):
            x=58+47*i
            poly([(x-19,149),(x,66+i*10),(x+19,149)],GOLD)
            box((x-25,145,x+25,157),c)
    elif shape == 'thread spool':
        box((56,55,145,145))
        for i in range(6+v):
            d.line((61,65+i*9,139,76+i*9),fill=CREAM,width=2)
        box((42,46,159,61),TAN)
        box((42,138,159,153-v*4),TAN)
    elif shape == 'reed jar':
        box((66,109,136,174),c,16)
        for i in range(3+v):
            d.line((92+i*7,114,57+i*24,42+(i%2)*21),fill=INK,width=4)
    elif shape == 'pull sled':
        poly([(39,97),(147,97),(166,137),(52,137)],TAN)
        d.line((48,149,164,149,175,139),fill=INK,width=8,joint='curve')
        d.line((147,102,180,70),fill=MINT,width=6)
    elif shape == 'fabric strip':
        poly([(22,84),(62,58),(105,91),(164,53),(176,101),
              (113,142),(64,111),(30,137)],BLUE)
        d.line((36,113,64,87,111,118,163,82),fill=CREAM,width=4)
    elif shape == 'folded paper':
        poly([(37,69),(124,43),(165,95),(139,153),(47,160)],CREAM)
        poly([(124,43),(104,91),(165,95)],TAN)
        d.line((104,91,47,160),fill=TAN,width=3)
    elif shape == 'missing-corner tile':
        poly([(42,41),(112,41),(112,81),(158,81),(158,158),(42,158)],MINT)
        d.line((55,55,98,55),fill=CREAM,width=3)
    else:
        raise ValueError(shape)
    return im.resize((size,size),Image.Resampling.LANCZOS)


def fx(asset, t, size):
    t=max(0,min(1,t))
    im=Image.new('RGBA',(200,200))
    d=ImageDraw.Draw(im)
    shape=asset['params']['effect']
    if shape == 'particle-burst':
        rng=Random(901)
        for index in range(17):
            angle=rng.uniform(-pi,0)
            speed=rng.uniform(26,82)
            x=100+speed*cos(angle)*t
            y=113+speed*sin(angle)*t+31*t*t
            r=1+3*(1-t)
            color=(239,163,67) if index%2 else (64,136,130)
            d.ellipse((x-r,y-r,x+r,y+r),fill=(*color,round(255*(1-.85*t))))
    elif shape == 'liquid-puddle':
        points=[]
        for i in range(65):
            angle=i*tau/64
            scale=1+.12*sin(4*angle-4*t)
            points.append((100+(37+47*t)*cos(angle)*scale,
                           111+(11+13*t)*sin(angle)*scale))
        d.polygon(points,fill=(90,159,186,155),outline=BLUE,width=2)
        d.arc((73-22*t,100-9*t,126+22*t,120+9*t),183,337,fill=CREAM,width=3)
    elif shape == 'rope-spline':
        points=[]
        for i in range(101):
            u=i/100
            points.append((21+158*u,82+(24+18*t)*sin(pi*u)+11*t*sin(tau*u)))
        d.line(points,fill=INK,width=9)
        d.line(points,fill=GOLD,width=5)
        for x,y in (points[0],points[-1]):
            d.ellipse((x-5,y-5,x+5,y+5),fill=TAN,outline=INK,width=2)
    else:
        raise ValueError(shape)
    return im.resize((size,size),Image.Resampling.LANCZOS)
