"""V2 original art direction: consistent materials, layered sets, IK and cue synthesis."""
from math import sin,cos,pi,tau,sqrt,exp,hypot,atan2
import random
from PIL import Image,ImageDraw,ImageColor,ImageFilter,ImageChops
from . import _ScaledDraw, INK, CREAM, MINT, GOLD, RED, BLUE, TAN, DARK, PALETTE

def color(c,delta):
    rgb=ImageColor.getrgb(c)[:3] if isinstance(c,str) else c[:3]
    return tuple(max(0,min(255,round(v+delta))) for v in rgb)
def mix(a,b,f):
    a=ImageColor.getrgb(a)[:3] if isinstance(a,str) else a[:3];b=ImageColor.getrgb(b)[:3] if isinstance(b,str) else b[:3]
    return tuple(round(x*(1-f)+y*f) for x,y in zip(a,b))
def canvas(w,h,s=3):
    im=Image.new('RGBA',(w*s,h*s));return im,_ScaledDraw(im,s)
def shape(d,b,c,r=5,outline=INK,w=2):
    d.rounded_rectangle(b,radius=r,fill=c,outline=outline,width=w)
def disk(d,x,y,r,c,outline=None,w=2):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=outline,width=w)
def stroke(d,pts,c,w):
    d.line(pts,fill=c,width=w,joint='curve')
    for x,y in (pts[0],pts[-1]):disk(d,x,y,w/2,c)
def background(asset,size=(270,480)):
    p=asset['params'];wall,trim,floor=p['wall'],p['trim'],p['floor'];layout=p['layout']
    im,d=canvas(270,480)
    for y in range(480):
        base=wall if y<300 else floor
        d.rectangle((0,y,270,y+1),fill=color(base,round(12-24*y/480)))
    # Layered architectural framing and dimensional floor.
    d.polygon([(0,0),(30,18),(30,286),(0,313)],fill=color(wall,-23))
    d.polygon([(270,0),(240,18),(240,286),(270,313)],fill=color(wall,-16))
    d.rectangle((30,17,240,30),fill=color(trim,-12));d.rectangle((30,31,240,35),fill=color(wall,17))
    d.rectangle((30,281,240,295),fill=color(trim,-14));d.rectangle((30,282,240,285),fill=color(trim,18))
    for x in range(-220,510,75):
        d.line((x,480,135+(x-135)*.12,297),fill=color(floor,-18),width=1)
    for y in (316,342,377,426,479):d.line((0,y,270,y),fill=color(floor,-17),width=1)
    # Different architecture at the edges; center stage deliberately quiet.
    def window(x,y,w,h,arch=False):
        shape(d,(x+3,y+4,x+w+3,y+h+4),color(wall,-23),8,None)
        shape(d,(x,y,x+w,y+h),mix(wall,'#e1efed',.66),12 if arch else 3,trim,3)
        d.line((x+w/2,y+4,x+w/2,y+h-4),fill=trim,width=2)
        d.line((x+3,y+h*.48,x+w-3,y+h*.48),fill=trim,width=2)
        d.polygon([(x+5,y+6),(x+15,y+6),(x+w-5,y+h*.65),(x+w-5,y+h*.8)],fill='#f6f4e6')
    def shelf(x,y,w):
        d.rectangle((x,y+7,x+w,y+11),fill=color(wall,-25))
        shape(d,(x,y,x+w,y+7),trim,2,color(trim,-18),1)
    def cabinet(x,y,w,h):
        shape(d,(x+4,y+4,x+w+4,y+h+4),color(wall,-24),4,None)
        shape(d,(x,y,x+w,y+h),color(trim,7),4,color(trim,-22))
        d.line((x+w/2,y+4,x+w/2,y+h-4),fill=color(trim,-23),width=2)
        for xx in (x+w/2-5,x+w/2+5):disk(d,xx,y+h*.5,2,CREAM)
    if layout=='gym':
        window(44,52,75,125,True);window(151,52,75,125,True)
        for x in (39,231):shape(d,(x-6,207,x+6,268),trim,3,None)
        d.arc((12,306,258,446),180,360,fill=color(floor,32),width=3)
    elif layout=='lab':
        window(83,56,104,85)
        for x in (38,190):
            cabinet(x,215,42,60);shelf(x,192,42)
            for j in range(3):shape(d,(x+j*13+3,174-j*3,x+j*13+12,190),mix(trim,BLUE,j/3),3,trim,1)
    elif layout=='shelf':
        for y in (76,137,198):
            for x in (37,190):
                shelf(x,y,42)
                for j in range(3):shape(d,(x+2+j*13,y-19-(j%2)*6,x+12+j*13,y),mix(trim,wall,j/3),2,None)
        cabinet(38,226,44,54);cabinet(188,226,44,54)
    elif layout=='hall':
        for x in (38,174):window(x,56,58,156,True)
        shape(d,(109,48,161,96),wall,8,trim);disk(d,135,72,16,CREAM,trim)
        d.line((135,72,135,60,143,72),fill=trim,width=2)
    elif layout=='course':
        for x in (36,199):
            for j in range(3):shape(d,(x,78+j*54,x+34,111+j*54),mix(trim,wall,.5),7,trim)
        d.line((54,297,20,463),fill=color(floor,38),width=3);d.line((216,297,250,463),fill=color(floor,38),width=3)
        for y in (332,390,454):d.line((75,y,195,y),fill=color(floor,30),width=2)
    elif layout=='workshop':
        for x in (35,180):
            shape(d,(x,55,x+55,180),color(wall,-5),5,trim)
            for yy in range(65,175,13):
                for xx in range(x+8,x+52,13):disk(d,xx,yy,1.2,trim)
            shelf(x,209,55);cabinet(x,222,55,56)
        d.arc((105,58,165,118),180,360,fill=trim,width=4)
    elif layout=='puzzle':
        for x in (40,185):
            for j in range(3):
                shape(d,(x,70+j*54,x+45,112+j*54),mix(wall,trim,.28),3,trim)
                disk(d,x+22,91+j*54,7+2*j,mix(trim,GOLD,j/4))
        d.rectangle((92,51,178,66),fill=trim)
    elif layout=='rhythm':
        for x in (43,187):
            shape(d,(x,70,x+40,161),color(trim,-20),7,trim)
            for yy,rr in ((94,11),(137,14)):disk(d,x+20,yy,rr,color(trim,25),INK)
        for j in range(5):d.arc((88-j*5,50-j*2,182+j*5,135+j*5),200,340,fill=color(trim,10),width=2)
    elif layout=='craft':
        window(99,48,72,103)
        for x in (36,188):
            shelf(x,160,46);cabinet(x,220,46,58)
            for j in range(4):shape(d,(x+2+j*11,134+j%2*7,x+10+j*11,160),PALETTE[j],2,None)
        d.polygon([(20,30),(57,30),(45,46),(33,46)],fill=GOLD)
    else:
        window(90,47,90,132,True)
        for x in (38,204):
            shape(d,(x,239,x+26,277),TAN,5,trim)
            for j in range(3):
                d.ellipse((x-10+j*12,207-j%2*13,x+10+j*12,244),fill=mix(MINT,trim,j/4),outline=trim,width=1)
    # Soft lit central stage. All decor is bounded to the wall or outer edges.
    light,_=canvas(270,480);ld=_ScaledDraw(light,3)
    ld.ellipse((52,298,218,445),fill=(255,249,222,80))
    light=light.filter(ImageFilter.GaussianBlur(42))
    im=Image.alpha_composite(im,light)
    return im.convert('RGB').resize(size,Image.Resampling.LANCZOS)

def pose(asset,t):
    """Monotone cubic tracks, continuous velocity through internal keys."""
    keys=asset['params']['tracks'];t=max(0,min(1,t))
    if t<=0:return list(keys[0][1])
    if t>=1:return list(keys[-1][1])
    for i,((a,u),(b,v)) in enumerate(zip(keys,keys[1:])):
        if t>b:continue
        dt=b-a;q=(t-a)/dt
        def tangent(i,j):
            if i==0 or i==len(keys)-1:return 0
            x,y=keys[i-1];z,w=keys[i];k,l=keys[i+1]
            m=(w[j]-y[j])/(z-x);n=(l[j]-w[j])/(k-z)
            return 2*m*n/(m+n) if m*n>0 else 0
        return [(2*q**3-3*q*q+1)*x+(q**3-2*q*q+q)*dt*tangent(i,j)+(-2*q**3+3*q*q)*y+(q**3-q*q)*dt*tangent(i+1,j) for j,(x,y) in enumerate(zip(u,v))]
    return list(keys[-1][1])

def limb(start,target,l1,l2,bend):
    """Two-bone IK, fixed segment lengths and bounded reach."""
    dx,dy=target[0]-start[0],target[1]-start[1];length=hypot(dx,dy)
    ux,uy=(dx/length,dy/length) if length else (0,1)
    dist=max(abs(l1-l2)+.2,min(l1+l2-.2,length))
    along=(l1*l1-l2*l2+dist*dist)/(2*dist);height=sqrt(max(0,l1*l1-along*along))
    middle=(start[0]+ux*along-uy*height*bend,start[1]+uy*along+ux*height*bend)
    end=(start[0]+ux*dist,start[1]+uy*dist)
    return middle,end
def character(asset,channels=None,size=256):
    p=asset['params'];ch=channels or [0,0,0,-30,5,30,5,-22,0,22,0]
    dx,dy,lean,lx,ly,rx,ry,flx,fly,frx,fry=ch
    im,d=canvas(256,256);body=p['body'];accent=p['accent'];skin=p['skin']
    hip=(128+dx,146+dy);chest=(hip[0]+lean,hip[1]-54*p['height'])
    face=(chest[0]+lean*.12,chest[1]-29)
    def bone(points,fill,w):
        stroke(d,points,INK,w+4);stroke(d,points,fill,w)
        # upper material highlight, kept within outline
        mid=points[1];stroke(d,[points[0],mid],mix(fill,accent,.48),max(2,w*.31))
    for side,fx,fy in ((-1,flx,fly),(1,frx,fry)):
        start=(hip[0]+side*4,hip[1])
        knee,foot=limb(start,(128+fx,205+fy),34,35,-side)
        bone([start,knee,foot],body,8)
        shape(d,(foot[0]-10,foot[1]-4,foot[0]+10,foot[1]+7),accent,4,INK,2)
        d.line((foot[0]-7,foot[1]+4,foot[0]+7,foot[1]+4),fill=INK,width=1)
    for side,xx,yy in ((-1,lx,ly),(1,rx,ry)):
        start=(chest[0]+side*6,chest[1]+4)
        elbow,hand=limb(start,(chest[0]+xx,chest[1]+yy+12),29,34,side)
        bone([start,elbow,hand],body,7)
        disk(d,hand[0],hand[1],6,skin,INK,2)
        d.arc((hand[0]-4,hand[1]-4,hand[0]+4,hand[1]+4),195,295,fill=CREAM,width=1)
    bone([hip,((hip[0]+chest[0])/2,(hip[1]+chest[1])/2),chest],body,15)
    stroke(d,[(hip[0]-8,hip[1]-5),(hip[0]+8,hip[1]-5)],accent,4)
    x,y=face;bb=(x-20,y-21,x+20,y+21)
    if p['head']=='round':d.ellipse(bb,fill=body,outline=INK,width=3)
    else:shape(d,bb,body,10,INK,3)
    d.arc((x-15,y-17,x+15,y+15),190,285,fill=accent,width=3)
    # Readable face at phone size; reaction follows raised hands/body compression.
    shape(d,(x-13,y-9,x+16,y+12),skin,8,INK,1)
    excited=ly<-30 or ry<-30;compressed=dy>18
    for ex in (x-5,x+8):
        d.ellipse((ex-2,y-3,ex+2,y+2+(2 if excited else 0)),fill=INK)
        d.line((ex-3,y-7-(2 if excited else 0),ex+3,y-7),fill=INK,width=1)
    if excited:disk(d,x+2,y+7,3,INK)
    elif compressed:d.line((x-3,y+8,x+7,y+8),fill=INK,width=2)
    else:d.arc((x-4,y+1,x+8,y+10),15,160,fill=INK,width=2)
    return im.resize((size,size),Image.Resampling.LANCZOS)

def vfx(asset,t,size=256):
    p=asset['params'];kind=p['effect'];c=p['color'];n=p['count'];t=max(0,min(1,t))
    im,d=canvas(200,200)
    # Soft onset & taper, nonzero at preview poses; shadow persists naturally.
    fade=min(1,t/.12,(1-t)/.19)
    rgb=ImageColor.getrgb(c); radius=18+47*(1-(1-t)**2)
    bright=mix(c,'#fff8dd',.58)
    def rgba(col,a=1):return (*ImageColor.getrgb(col)[:3],round(255*max(0,min(1,a)))) if isinstance(col,str) else (*col[:3],round(255*max(0,min(1,a))))
    def ring(x,y,rr,col,w=3,start=0,end=360):
        if rr>0:d.arc((x-rr,y-rr,x+rr,y+rr),start,end,fill=col,width=w)
    if kind in ('ring','ripple','pulse','glow','focus'):
        if kind=='glow':
            for i in range(5,0,-1):
                disk(d,100,100,radius*i/5,rgba(c,.07+.065*(5-i)))
            disk(d,100,100,radius*.22,rgba(bright,.9))
        elif kind=='focus':
            for j in range(4):
                a=j*90+t*20;ring(100,100,radius,rgba(c),4,a-22,a+22)
            ring(100,100,radius-9,rgba(bright),1)
        elif kind=='pulse':
            rr=22+36*sin(pi*t);ring(100,100,rr,rgba(c,.85),6);ring(100,100,rr+8,rgba(bright,.6),2)
        else:
            for j in range(3 if kind=='ripple' else 2):
                rr=radius-j*12
                ring(100,100,rr,rgba(c,1-j*.22),4-j)
                ring(100,100,rr-2,rgba(bright,.9),1)
    elif kind in ('spark','dust','splash','pop','confetti','drip'):
        for i in range(n+2):
            q=i*tau/(n+2)+(t*.18 if kind=='confetti' else 0)
            rad=radius*(.6+.4*(i%3)/2)
            x=100+rad*cos(q);y=100+rad*sin(q)
            if kind in ('splash','drip'):y+=22*t*t
            if kind=='spark':
                rr=5+4*sin(pi*t);pts=[(x+cos(j*pi/4)*(rr if j%2==0 else rr*.25),y+sin(j*pi/4)*(rr if j%2==0 else rr*.25)) for j in range(8)]
                d.polygon(pts,fill=rgba(bright),outline=rgba(GOLD),width=1)
            elif kind=='dust':
                disk(d,x,y,5+6*t,rgba(mix(c,CREAM,.5),.7));disk(d,x-2,y-2,3,rgba(CREAM,.6))
            elif kind=='confetti':
                rr=7;angle=q+t*4
                pts=[(x+cos(angle+j*pi/2)*rr,y+sin(angle+j*pi/2)*rr*.6) for j in range(4)]
                d.polygon(pts,fill=rgba(PALETTE[i%8]),outline=rgba(INK,.65),width=1)
            elif kind in ('splash','drip'):
                d.polygon([(x,y-8),(x-5,y+3),(x,y+7),(x+5,y+3)],fill=rgba(BLUE),outline=rgba(c),width=1)
                disk(d,x-1,y+1,1.5,rgba(bright))
            else:
                disk(d,x,y,4+2*(1-t),rgba(c));disk(d,x-1,y-1,2,rgba(bright))
        if kind=='pop':ring(100,100,14+radius*.4,rgba(bright,.85),3)
    elif kind in ('speed-lines','trail','air-flow','stretch','wipe'):
        for i in range(n+1):
            y=35+i*126/n;x=20+20*t+i%3*8
            length=65+25*t+(i%3)*7
            if kind=='air-flow':
                pts=[(x+j*length/20,y+6*sin(j/20*tau+t*tau)) for j in range(21)]
                stroke(d,pts,rgba(c,.78),2)
            elif kind=='wipe':
                shape(d,(x,y,x+length,y+6),rgba(c,.75),2,None)
                stroke(d,[(x+3,y+1),(x+length-3,y+1)],rgba(bright,.8),1)
            elif kind=='stretch':
                d.arc((x,y-9,x+length,y+9),5,175,fill=rgba(c),width=3)
            else:
                # Tapered comet tails, duration-specific lengths.
                w=3+i%3;ll=length*(.62 if kind=='trail' else 1)
                d.polygon([(x,y),(x+ll,y-w),(x+ll+5,y),(x+ll,y+w)],fill=rgba(c,.75))
                d.line((x+ll*.5,y,x+ll,y),fill=rgba(bright,.75),width=1)
    elif kind in ('swirl','wave'):
        if kind=='swirl':
            pts=[(100+(8+j/80*radius)*cos(j/80*tau*1.5+t*tau),100+(8+j/80*radius)*sin(j/80*tau*1.5+t*tau)) for j in range(81)]
            stroke(d,pts,rgba(c),4);disk(d,*pts[-1],5,rgba(bright))
        else:
            for j in range(2):
                pts=[(24+i*152/60,100+j*12+sin(i/60*tau*2-t*tau)*(12+8*t)) for i in range(61)]
                stroke(d,pts,rgba(c,1-j*.5),4-j)
    elif kind=='freeze':
        for i in range(6):
            q=i*tau/6;u=(100+radius*cos(q),100+radius*sin(q))
            stroke(d,[(100,100),u],rgba(BLUE),3)
            for z in (-1,1):
                xx,yy=100+radius*.65*cos(q),100+radius*.65*sin(q)
                stroke(d,[(xx,yy),(xx+13*cos(q+z*.8),yy+13*sin(q+z*.8))],rgba(bright),2)
        disk(d,100,100,5,rgba(bright))
    elif kind=='shadow':
        dx=round(-12+24*t);d.ellipse((50+dx,151,150+dx,174),fill=rgba(DARK,.28))
        disk(d,100+dx,55,18,rgba(DARK,.75))
        stroke(d,[(100+dx,73),(100+dx,125),(70+dx,158)],rgba(DARK,.75),12)
        stroke(d,[(100+dx,125),(130+dx,158)],rgba(DARK,.75),12)
        stroke(d,[(70+dx,94),(100+dx,85),(133+dx,94)],rgba(DARK,.75),9)
        fade=max(.5,fade)
    else:raise ValueError(kind)
    alpha=im.getchannel('A').point(lambda v:round(v*fade))
    im.putalpha(alpha)
    return im.resize((size,size),Image.Resampling.LANCZOS)

def synth(asset,sr=48000):
    """Material-specific resonators, band-shaped noise and short Foley envelopes."""
    p=asset['params'];name=asset['name'];n=round(p['duration']*sr);rng=random.Random(p['seed'])
    # relative partials and decay rates; separate material envelopes instead of a common chirp.
    if name in ('tap-metal','tap-glass','chime','bell','ping','ding','plink'):
        partials=((1,1,4),(2.01,.36,8),(2.74,.21,11),(4.12,.13,16));noise=.05;attack=.003
    elif name in ('tap-wood','tap-plastic','clack','click','tick','snap','clap','footstep'):
        partials=((1,.85,9),(1.57,.36,20),(3.1,.12,35));noise=.43;attack=.0015
    elif name in ('thud-soft','thud-heavy','drum-low','drum-high','bump'):
        partials=((1,1,5),(1.48,.29,12),(2.15,.13,20));noise=.23;attack=.003
    elif name in ('water-drop','water-splash','bubble'):
        partials=((1,.84,4),(1.97,.25,8),(3.03,.1,13));noise=.50 if name=='water-splash' else .11;attack=.004
    elif name in ('whoosh','swipe','paper-rustle','fabric-rustle','slide','gear','zip','unzip','air'):
        partials=((1,.12,4),(2.31,.07,8));noise=1;attack=.015
    elif name in ('roll','motor','creak','squeak'):
        partials=((1,.66,3),(2,.32,5),(3.11,.14,9));noise=.27;attack=.009
    else:
        partials=((1,1,3),(2,.25,6),(3.02,.1,12));noise=.12;attack=.005
    f0,f1=p['frequency'],p['end_frequency'];duration=p['duration'];phase=0;lo=0;slow=0;out=[]
    for i in range(n):
        t=i/sr;u=i/max(1,n-1)
        # Gradually settling frequency; elastic cues get a small damped wobble.
        frequency=f1+(f0-f1)*(1-u)**1.4
        if name in ('boing','spring','rubber','pop','reveal','water-drop'):
            frequency*=1+.12*sin(t*tau*11)*exp(-4*u)
        phase+=tau*frequency/sr
        raw=rng.uniform(-1,1)
        lo+=min(.8,max(.015,(frequency*2.2)/sr))*(raw-lo)
        slow+=.018*(lo-slow);band=(lo-slow)*2.7
        tone=sum(weight*sin(phase*ratio)*exp(-decay*u) for ratio,weight,decay in partials)
        if name in ('gear','roll','motor','zip','unzip','paper-rustle','fabric-rustle'):
            mod=.55+.45*sin(t*tau*(18 if name in ('zip','unzip') else 11))**2
        else:mod=1
        noiseenv=exp(-2.5*u) if noise>.65 else exp(-12*u)
        env=min(1,t/attack)*min(1,(duration-t)/.018)**2
        if noise>.65:env*=sin(pi*u)**.7
        val=(tone+noise*band*noiseenv)*env*mod
        out.append(val)
    peak=max(map(abs,out)) or 1
    target=.26 if name in ('thud-heavy','drum-low','clap','bump') else .21
    pcm=[round(max(-.48,min(.48,x*target/peak))*32767) for x in out]
    pcm[0]=pcm[-1]=0
    return pcm
