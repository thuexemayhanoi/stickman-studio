"""Procedural CPU vector renderer with shot-local camera and an anchored 2D rig."""
from bisect import bisect_right
from functools import lru_cache
from math import sin,cos,tau,hypot
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from .rig import ease,pose,action_tempo
from assets.library import load_catalog
from .scene import resolve,track,overlap
from .cinema import prop_position,camera_fade,light_positions
from assets import presentation as art
import json,re
W,H=1080,1920
FLOOR=1310
THEMES={
 'MT':('#150d21','#452344','#ffb550','#8ffce5'),
 'KB':('#0c1527','#204371','#ff809a','#79deff'),
 'MMA':('#111928','#284b44','#b7ef77','#fdb9fb'),
 'BX':('#210e24','#542f57','#ffd35c','#a6b7ff'),
 'KT':('#171b32','#44365e','#ffa96d','#7df5ff'),
}
def rgb(h): return tuple(bytes.fromhex(h.lstrip('#')))
def mix(a,b,k): return tuple(round(i+(j-i)*k) for i,j in zip(a,b))
@lru_cache(maxsize=32)
def font(size):
    try:return ImageFont.truetype('DejaVuSans-Bold.ttf',size)
    except OSError:return ImageFont.load_default(size=size)
@lru_cache(maxsize=1)
def catalog():
    p=Path(__file__).resolve().parents[1]/'assets/catalog.json'
    return json.loads(p.read_text())['assets'] if p.exists() else []
@lru_cache(maxsize=8)
def plate(w,h,pal):
    base,stage,left,right=map(rgb,pal)
    im=Image.new('RGB',(w,h));d=ImageDraw.Draw(im)
    sx,sy=w/W,h/H
    def pts(p):return [(round(x*sx),round(y*sy)) for x,y in p]
    for y in range(h):
        d.line((0,y,w,y),fill=mix(base,stage,max(0,.74-abs(.56-y/h)*1.4)))
    for x,c in ((235,left),(845,right)):
        d.polygon(pts([(x-58,420),(x+58,420),(x+180,1112),(x-180,1112)]),fill=mix(stage,c,.09))
        d.rounded_rectangle((int((x-56)*sx),int(409*sy),int((x+56)*sx),int(426*sy)),radius=5,fill=mix(stage,c,.68))
    for x in range(45,1080,110):
        d.line(pts([(x,880),(540+(x-540)*.83,1190)]),width=max(1,round(2*sx)),fill=mix(stage,right,.18))
    for y in (1012,1084,1145):
        d.line(pts([(0,y),(1080,y)]),width=max(1,round(6*sx)),fill=mix(stage,left,.24))
    d.polygon(pts([(85,1170),(995,1170),(1120,1492),(-40,1492)]),fill=mix(base,stage,.82))
    for x in range(-130,1210,155):
        d.line(pts([(x,1492),(540+(x-540)*.59,1170)]),width=max(1,round(2*sx)),fill=mix(stage,right,.21))
    for y in (1200,1231,1269,1310,1363,1425,1491):
        d.line(pts([(0,y),(1080,y)]),width=max(1,round(2*sx)),fill=mix(stage,left,.24))
    d.line(pts([(0,1492),(1080,1492)]),width=max(1,round(7*sx)),fill=mix(stage,left,.45))
    return im

@lru_cache(maxsize=10)
def stage_plate(w,h,pal,bg_id):
    canvas=plate(w,h,pal).copy()
    bg=load_catalog().get(bg_id,{}).get('params',{})
    if bg: art.decorate_stage(canvas,bg,round(1310*h/H))
    return canvas

def frame_image(ep,w,h,t,layout=None):
    shots=ep['shots']
    i=max(0,bisect_right([s['start'] for s in shots],t)-1)
    s=shots[i]; local=t-s['start']; dur=s['end']-s['start']; p=local/dur
    slots=resolve(ep,i)
    first=ep['id']; prefix=re.match(r'[A-Z]+',first).group()
    pal=THEMES.get(prefix,('#111429','#3d3b65','#ffcb71','#a5ddff'))
    base,stage,left,right=map(rgb,pal)
    lib=load_catalog()
    bg_id=s.get('background_id',ep.get('background_id'))
    bg=lib.get(bg_id,{}).get('params',{})
    chars=[lib.get(key,{}).get('params',{}) for key in ep.get('character_ids',[])]
    if len(chars)==2:
        pal=(bg.get('top',pal[0]),bg.get('ground',pal[1]),chars[0].get('color',pal[2]),chars[1].get('color',pal[3]))
    base,stage,left,right=map(rgb,pal)
    im=stage_plate(w,h,pal,bg_id).copy(); d=ImageDraw.Draw(im)
    sx,sy=w/W,h/H
    featured=s.get('featured','left' if i%2==0 else 'right')
    direction=1 if featured=='left' or (featured=='duo' and i%2==0) else -1
    z=1.03+{'close':.22,'track':.10,'wide':.025}.get(s['camera'],.02)*sin(p*tau/2)**2
    cam=slots['camera_id']['params'] if slots['camera_id'] else {}
    z+=min(.14,max(0,cam.get('zoom',1)-1))*sin(tau*p/2)**2
    pan=(direction*38+cam.get('pan_x',0)*160)*sin(tau*p/2)**2
    tilt=cam.get('pan_y',0)*120*sin(tau*p/2)**2
    def f(pt):return (round(pt[0]*sx),round(pt[1]*sy))
    def v(pt):return f((540+(pt[0]-540)*z+pan,(FLOOR-7)+(pt[1]-(FLOOR-7))*z+tilt))
    def line(pts,c,size=5):d.line([v(q) for q in pts],fill=c,width=max(1,round(size*sx*z)),joint='curve')
    def disk(q,r,c,outline=None,width=1):
        x,y=v(q);rx=r*sx*z;ry=r*sy*z
        d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=c,outline=outline,width=max(1,round(width*sx*z)))
    def bar(q,c):d.rectangle(f(q[:2])+f(q[2:]),fill=c)
    def label(q,txt,size,c,anchor='lt'):d.text(f(q),txt,font=font(max(9,round(size*sx))),fill=c,anchor=anchor)

    # Restrained evolving light and perspective planes; keep floor contact readable.
    for j,(x,color) in enumerate(zip(light_positions(t,i),(left,right))):
        density=.10+.06*sin(t*.85+j*1.8)**2
        poly=[v((x-5,548)),v((x+11,548)),v((x+158,1178)),v((x-154,1178))]
        d.polygon(poly,outline=mix(stage,color,density+.10),width=max(1,round(2*sx)))
    prop=slots['prop_id']['params'] if slots['prop_id'] else None
    mode=s.get('prop_motion','still')
    if prop:
        rx=max(10,prop['width']*70);ry=max(14,prop['height']*76)
        x,y=prop_position(mode,local,p,540,1185,direction)
        box=v((x-rx,y-2*ry))+v((x+rx,y))
        art.draw_prop(d,box,base,prop)
    # Animated episode-specific motif; readability does not depend on color alone.
    if first=='MT01':
        x=540+58*sin(tau*t*.64); y=1270-126*abs(sin(tau*t*.64))
        disk((x,y),20,left,base,4);disk((x,y-22),7,left)
    elif first=='KB01':
        n=max(1,len(shots)-i);disk((540,692),103,None,mix(stage,right,.53),6)
        d.text(v((540,692)),str(n) if n!=4 else '·',font=font(max(9,round(77*sx*z))),fill=right,anchor='mm')
    elif first=='MMA01':
        for j,c in enumerate((left,right)):
            x=540+(-1 if j else 1)*173*cos(tau*(i+p)/max(1,len(shots)))
            y=740+21*sin(tau*p+j)
            points=[v((x+71*cos(k*tau/(3+j)+p),y+52*sin(k*tau/(3+j)+p))) for k in range(3+j)]
            d.polygon(points,outline=mix(stage,c,.71),width=max(1,round(5*sx)))

    amp=ease((local+(.17 if i==0 else 0))/.3)*ease((dur-local)/.36)
    action=s['action']; poses=[]
    for cx,side,c in ((300,1,left),(780,-1,right)):
        leader=direction==side or featured=='duo'
        companion={'MT':'step','KB':'turn','MMA':'duck','BX':'guard','KT':'idle','VS':'bounce'}.get(prefix,'guard')
        act=action if leader else companion
        speed=action_tempo(s)
        motion=track(slots['motion_id'],max(0,local)*speed) if leader else None
        args=(cx,FLOOR-7,side,act,local+(.09 if leader else .3),amp*(1 if leader else .44),speed)
        b=pose(*args,keyframe=motion,style=ep['style'],variant=i,
               stride=24 if leader and action=='step' else 0,
               profile=chars[0 if side==1 else 1] if len(chars)==2 else None)
        poses.append((b,c,side,leader))
    if overlap(poses[0][0],poses[1][0]):
        # Preserve planted coordinates: reduce gesture amplitude, not actor location.
        poses=[]
        for cx,side,c in ((300,1,left),(780,-1,right)):
            poses.append((pose(cx,FLOOR-7,side,'idle',local,0),c,side,side==direction))
        if overlap(poses[0][0],poses[1][0]):raise ValueError('stage cannot fit these colliders')
    # Render distant limbs first to keep silhouettes legible.
    for b,c,side,leader in sorted(poses,key=lambda p:p[-1]):
        hip,neck,head=b['hip'],b['neck'],b['head']
        darker=mix(stage,c,.60)
        char=chars[0 if side==1 else 1] if len(chars)==2 else {}
        pale=rgb(char['accent']) if char.get('accent') else mix(c,(255,255,255),.47)
        center=hip[0]
        u,vv=v((center-95,FLOOR-4)),v((center+95,FLOOR+22))
        d.ellipse(u+vv,fill=mix(base,stage,.44))
        line((hip,(center-70,FLOOR+52)),mix(stage,base,.34),20)
        for a0 in (b['arms'][0][1],b['knees'][0][1]):
            if leader and s['effect']=='trail' and amp>.40:
                x,y=a0
                for tail in (15,27,41):
                    disk((x-side*tail,y+tail*.33),max(2,10-tail*.13),mix(stage,c,.22))
        for origin,pair in ((hip,b['knees'][1]),(b['shoulders'][1],b['arms'][1])):
            line((origin,*pair),darker,24);disk(pair[1],13,darker)
        line((hip,neck),c,36);disk(hip,19,c)
        for origin,pair in ((hip,b['knees'][0]),(b['shoulders'][0],b['arms'][0])):
            line((origin,*pair),c,26);disk(pair[0],10,pale);disk(pair[1],14,c)
        for _,foot in b['knees']:
            line([foot,(foot[0]+side*25,foot[1])],c,14)
        hr=46*float(char.get('scale',1))
        art.draw_head(d,v(head),hr*sx*z,c,base,pale,side,char)
        q=(local*action_tempo(s))%1
        if leader and amp>.15 and .12<q<.60 and slots['effect_id']:
            anchor=b['knees'][0][1] if action=='kick' else b['arms'][0][1]
            art.draw_vfx(d,v(anchor),(q-.12)/.48,c,side,slots['effect_id']['params'],sx*z)
    c=left if direction==1 else right
    label((73,145),'STICKMAN STUDIO',33,mix(c,(255,255,255),.44))
    label((1000,147),first,28,(228,233,244),'rt')
    bar((74,222,1004,228),mix(stage,right,.37))
    if t>0:bar((74,222,74+930*t/ep['duration'],228),c)
    title=ep['title']; words=title.split()
    if len(title)>28 and len(words)>1:
        k=min(range(1,len(words)),key=lambda k:abs(len(' '.join(words[:k]))-len(' '.join(words[k:]))))
        title=' '.join(words[:k])+'\n'+' '.join(words[k:])
    for j,row in enumerate(title.splitlines()):label((74,287+j*65),row,54,(246,244,252))
    label((74,1583),ep['style'].upper(),30,(228,233,244))
    label((998,1583),f'{i+1:02d}/{len(shots):02d}',29,c,'rt')
    return im

def frames(episode_dict,width,height,fps):
    if width<16 or height<16 or fps<=0:raise ValueError('invalid video settings')
    for n in range(round(episode_dict['duration']*fps)):
        yield frame_image(episode_dict,width,height,n/fps).tobytes()
