"""Shared Pillow drawing primitives for production and asset proofs."""
from __future__ import annotations

from math import cos, pi, sin, tau
from PIL import ImageDraw


def rgb(value):
    return tuple(bytes.fromhex(value.lstrip("#"))) if isinstance(value,str) else tuple(value[:3])


def blend(a,b,u):
    a,b=rgb(a),rgb(b)
    u=max(0.,min(1.,u))
    return tuple(round(x+(y-x)*u) for x,y in zip(a,b))


def decorate_stage(im,bg_params,floor_y):
    """Add background-specific set dressing; all arguments use image pixels."""
    p=bg_params
    if not p or "accent" not in p:
        return im
    w,h=im.size
    accent=rgb(p["accent"])
    back=rgb(p.get("bottom",p.get("top","#17223B")))
    glow=p.get("glow_mix",.2)
    n=p.get("ornament_count",6)
    d=ImageDraw.Draw(im)
    horizon=min(floor_y,w*.15+h*p.get("horizon",.55))
    mode=p.get("pattern","lines")
    for i in range(n):
        x=(i+1)*w/(n+1)
        y=h*.3+(i%2)*h*.034
        tone=blend(back,accent,glow*(.72+.13*(i%3)))
        thick=max(1,round(w*.003))
        if mode=="arches":
            rw=w/max(9,n*1.4)
            d.rounded_rectangle((x-rw*.47,y,x+rw*.47,horizon),radius=max(2,round(rw*.43)),outline=tone,width=thick)
            d.line((x,y+rw*.3,x,horizon-rw*.1),fill=blend(tone,back,.5),width=thick)
        elif mode=="grid":
            d.line((x,y,x,horizon),fill=tone,width=thick)
            d.rounded_rectangle((x-w*.018,y,x+w*.018,y+h*.004),radius=thick,fill=blend(tone,accent,.21))
        elif mode=="ring":
            d.line((x,y+h*.16,x,horizon),fill=tone,width=thick)
            for j in (0,1,2):
                cy=horizon-h*.028*(j+1)
                d.line((0,cy,w,cy),fill=blend(back,tone,.52+j*.11),width=thick)
        elif mode=="lamps":
            d.line((x,y-h*.04,x,y),fill=tone,width=thick)
            for j in (2,1,0):
                r=(j+1)*w*.015
                d.ellipse((x-r,y-r,x+r,y+r),fill=blend(back,accent,.12+.07*(2-j)))
        else:
            skew=(i-(n-1)/2)*w*p.get("parallax",.16)/n
            d.line((x-skew,y,x+skew,horizon),fill=tone,width=thick)
    if mode=="grid":
        for j in range(4):
            y=horizon-j*h*.042
            d.line((0,y,w,y),fill=blend(back,accent,glow*.55),width=max(1,round(w*.002)))
    return im


def draw_head(d,center,radius,color,base,accent,side,params):
    """Read rect/oval/square head and authored identity marker in pixel space."""
    x,y=center
    r=max(3,float(radius))
    p=params
    tone=rgb(color)
    shade=rgb(base)
    rim=blend(tone,accent,p.get("rim_strength",.3))
    shape=p.get("head","round")
    marker=p.get("badge",p.get("marker","dot"))
    ratio=p.get("head_ratio",.83 if shape=="oval" else 1.)
    rx=r*ratio
    box=(x-rx,y-r,x+rx,y+r)
    edge=max(1,round(r*.11))
    ink=blend(shade,tone,.13)
    if shape=="rounded_square":
        d.rounded_rectangle(box,radius=max(2,round(r*.55)),fill=tone,outline=ink,width=edge)
    else:
        d.ellipse(box,fill=tone,outline=ink,width=edge)
    d.arc((x-rx*.79,y-r*.79,x+rx*.79,y+r*.79),200,294,fill=blend(rim,(255,255,255),.26),width=max(1,round(r*.08)))
    if marker=="stripe":
        d.line((x-rx*.68,y+r*.20,x+rx*.66,y-r*.22),fill=ink,width=max(2,round(r*.17)))
        d.line((x-rx*.53,y+r*.25,x+rx*.59,y-r*.10),fill=rim,width=max(1,round(r*.065)))
    elif marker=="band":
        d.rounded_rectangle((x-rx*.78,y-r*.28,x+rx*.76,y+r*.07),radius=edge,fill=ink)
        d.line((x+side*rx*.16,y-r*.115,x+side*rx*.58,y-r*.115),fill=blend(rim,(255,255,255),.45),width=max(1,round(r*.10)))
    else:
        d.line((x-rx*.62,y-r*.16,x+rx*.63,y-r*.16),fill=ink,width=max(1,round(r*.095)))
        ex=x+side*rx*.37
        er=r*.12
        d.ellipse((ex-er,y-r*.17-er,ex+er,y-r*.17+er),fill=blend(rim,(255,255,255),.55))


def draw_prop(d,bounds,base,params):
    """Draw safely ordered bounds in pixel space; supports all catalog shapes."""
    x0,y0,x1,y1=bounds
    x0,x1=sorted((x0,x1))
    y0,y1=sorted((y0,y1))
    cx,cy=(x0+x1)/2,(y0+y1)/2
    w,h=x1-x0,y1-y0
    if min(w,h)<1:
        return
    p=params
    shape=p.get("shape","rect")
    light=rgb(p.get("color","#B7E7FF"))
    mat=p.get("material","matte")
    mix={"matte":.45,"foam":.52,"lacquer":.59,"fabric":.48,"softlight":.68}.get(mat,.51)
    tone=blend(base,light,mix)
    hi=blend(tone,light,p.get("trim",.35))
    edge=blend(base,light,.29)
    sw=max(1,round(min(w,h)*p.get("contour",.12)))
    box=(x0,y0,x1,y1)
    r=max(1,round(min(w,h)*.18))
    if shape in {"circle","oval"}:
        d.ellipse(box,fill=tone,outline=edge,width=sw)
        d.arc((x0+w*.12,y0+h*.13,x1-w*.12,y1-h*.12),190,304,fill=hi,width=max(1,sw//2))
    elif shape=="ring":
        d.ellipse(box,outline=tone,width=max(sw,2))
        d.arc(box,190,320,fill=hi,width=max(1,sw//2))
    elif shape=="arch":
        inset=w*.16
        d.arc((x0,y0,x1,y0+h*.68),180,360,fill=hi,width=sw)
        d.line((x0,y0+h*.34,x0,y1),fill=tone,width=sw)
        d.line((x1,y0+h*.34,x1,y1),fill=tone,width=sw)
        d.line((x0-inset,y1,x0+inset,y1),fill=edge,width=sw)
        d.line((x1-inset,y1,x1+inset,y1),fill=edge,width=sw)
    elif shape in {"cone","triangle"}:
        d.polygon([(x0,y1),(cx,y0),(x1,y1)],fill=tone)
        d.line((x0+.2*w,y0+.69*h,x1-.2*w,y0+.69*h),fill=hi,width=max(1,sw//2))
        d.line((x0,y1,x1,y1),fill=edge,width=sw)
    elif shape=="flag":
        d.line((x0+w*.13,y0,x0+w*.13,y1),fill=hi,width=sw)
        d.polygon([(x0+w*.13,y0),(x1,y0+h*.14),(x0+w*.13,y0+h*.41)],fill=tone)
    elif shape=="line":
        d.arc((x0,y0-h*.05,x1,y1+h*.05),190,354,fill=hi,width=sw)
    else:
        d.rounded_rectangle(box,radius=r,fill=tone,outline=edge,width=sw)
        d.line((x0+w*.17,y0+h*.34,x1-w*.17,y0+h*.34),fill=hi,width=max(1,sw//2))


def draw_vfx(d,anchor,progress,color,facing,params,scale):
    """Draw deterministic stage-effect layers at an existing event anchor."""
    x,y=anchor
    q=max(0.,min(1.,progress))
    p=params
    sw=max(1,round(max(.2,scale)*5*p.get("line_weight",1.)))
    radius=max(5.,(42.+170*p.get("size",.21))*scale)
    squash=p.get("squash",.8)
    mode=p.get("mode","ring")
    alpha=p.get("core_alpha",.8)*(1-q)**p.get("taper",1.)
    alpha=min(1.,max(.1,alpha))
    tone=blend((32,38,63),color,alpha)
    inner=blend(tone,color,.62)
    u=radius*(.27+.73*q)
    if mode=="ring":
        box=(x-u,y-u*squash,x+u,y+u*squash)
        d.ellipse(box,outline=tone,width=sw)
        d.arc(box,-110,57,fill=inner,width=max(1,sw//2))
    elif mode=="trail":
        for k in range(3):
            dt=(k-1)*radius*.12
            p0=(x-facing*u,y+dt+u*.31)
            p1=(x-facing*u*.55,y+dt+u*.21)
            p2=(x+facing*u*.13,y+dt-u*.05)
            d.line((p0,p1,p2),fill=inner if k==1 else tone,width=max(1,sw-(k!=1)),joint="curve")
    elif mode=="flash":
        u*=1.18
        r=.35*u
        d.polygon([(x-u,y),(x-r,y-r),(x,y-u),(x+r,y-r),(x+u,y),(x+r,y+r),(x,y+u),(x-r,y+r)],fill=tone)
        d.ellipse((x-r*.52,y-r*.52,x+r*.52,y+r*.52),fill=inner)
    else:
        n=min(24,max(3,p.get("particles",6)))
        for i in range(n):
            a=i*tau/n+q*.12
            k=u*(.59+.41*(i%3)/2)
            xx,yy=cos(a),sin(a)
            j=(x+xx*k,y+yy*k*squash)
            if mode=="dust":
                r=max(1,sw*.7*(1-q))
                d.ellipse((j[0]-r,j[1]-r,j[0]+r,j[1]+r),fill=tone)
            else:
                d.line(((x+xx*k*.47,y+yy*k*.47*squash),j),fill=tone if i%3 else inner,width=sw)
