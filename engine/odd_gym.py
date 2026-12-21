"""Original wordless gym-comedy stage. Uses Studio IK without changing V2 renderer."""
from bisect import bisect_right
from functools import lru_cache
from math import sin,cos,pi,tau
from PIL import Image,ImageDraw
from .rig import solve,ease
W,H=540,960
FLOOR=716
INK='#302b38'
STAGE='#fcf5e5'
PALETTE=(('#a14645','#f7a07e','#f7d8a8'),('#315162','#80a4a6','#e9d292'))

def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def lerp(a,b,u):return a+(b-a)*u
def rgba(hex,a=255):
    h=hex.strip('#')
    return tuple(bytes.fromhex(h))+(round(a),)

def capsule(d,pts,c,w):
    w=max(1,round(w));d.line(pts,fill=c,width=w,joint='curve')
    r=w/2
    for x,y in (pts[0],pts[-1]):d.ellipse((x-r,y-r,x+r,y+r),fill=c)

def fill_ell(d,x,y,rx,ry,col,outline=None,width=2):
    d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=col,outline=outline,width=width)

@lru_cache(maxsize=12)
def room(mode):
    hue={'Phòng tập':('#f4e6cb','#d99b81','#c6b2a6'),'Đồ vật lạ':('#e6ebe4','#a6b5ae','#b2beb3'),'Hai nhân vật':('#e9e1ec','#bca9bd','#b7b5ca')}
    wall,rail,floor=hue.get(mode,hue['Phòng tập'])
    im=Image.new('RGB',(W,H),wall);d=ImageDraw.Draw(im)
    d.rectangle((0,52,W,592),fill=STAGE)
    d.polygon([(0,20),(319,20),(540,570),(160,570)],fill='#fff9ec')
    for x in (67,174,370,476):
        d.line((x,103,x,552),fill=wall,width=2)
        d.rounded_rectangle((x-47,140,x+47,383),radius=35,outline=wall,width=4)
    d.rectangle((0,556,W,563),fill=rail)
    d.rectangle((0,592,W,H),fill=floor)
    d.polygon([(110,606),(430,606),(495,820),(45,820)],fill=wall,outline=rail,width=3)
    d.line((48,786,492,786),fill=rail,width=3)
    for x in range(-135,680,180):d.line((x,960,270+(x-270)*.38,594),fill='#dbcdc0',width=2)
    d.line((0,716,W,716),fill='#a38e8b',width=2)
    return im

def actor_params(raw):
    return [float(raw[0]),int(raw[1]),raw[2],float(raw[3]) if len(raw)>3 else 0.]

def actor_at(a,b,t,delta,rank):
    x0,side0,act,lift0=actor_params(a);x1,side1,act1,lift1=actor_params(b)
    u=clamp(t/max(delta,.001))
    # Keep presentation poses visible; settle first, then move across the shot.
    q=ease((u-.18)/.69)
    x=lerp(x0,x1,q);lift=lerp(lift0,lift1,q)
    look=side0
    blend=ease((u-.72)/.28)
    return x,look,act,act1,blend,lift,t,x-x0,x1-x0,rank

def shape(act,t,rank):
    t=max(0,t)
    beat=sin(tau*t*(1.32 if rank==0 else 1.05))
    accent=max(0,sin(pi*clamp(t/.52)))
    poses={
      'rest':(0,0,-14,-19,25,13), 'point':(3,-5,63,-39,-25,17),
      'think':(-6,3,26,-59,-30,2), 'reach':(13,8,66,-12,-37,13),
      'up':(0,0,40,-77,-42,-75), 'wave':(4,0,43+12*beat,-72,-24,15),
      'sit':(-4,40,34,0,-31,3), 'hop':(0,-5,34,-30,-33,-28),
      'walk':(6,0,19+18*beat,5,-30-17*beat,2), 'duck':(13,32,33,-27,-32,-25),
      'clap':(1,0,25+8*beat,-22,27-7*beat,-20), 'freeze':(1,0,32,-22,-31,-2),
      'carry':(7,4,48,-24,46,-13), 'pull':(-8,5,59,-12,37,-8),
      'shrug':(0,2,50,-38,-51,-35),
    }
    a=poses.get(act,poses['rest'])
    if act=='reach':a=(a[0]+accent*6,a[1],a[2]+accent*9,*a[3:])
    return a

def actor(d,dyn):
    x,look,a,b,p,lift,t,travel,total,rank=dyn
    if not 15<x<W-15:return (x,0,0)
    body,accent,skin=PALETTE[rank]
    if look not in (-1,1):look=1
    params=[lerp(v,w,p) for v,w in zip(shape(a,t,rank),shape(b,t,rank))]
    lean,lower,f1,y1,f2,y2=params
    leg=40 if rank==0 else 44
    torso=55 if rank==0 else 65
    if a=='hop':lift+=max(0,sin(tau*t*.8))**2*26*(1-p)
    base=FLOOR-lift
    hip=(x,base-65+lower)
    chest=(x+look*lean,hip[1]-torso)
    # Travel drives feet on fixed world-grid paths. A transferring foot lifts.
    feet=[]
    if abs(total)>12 and .01<abs(travel)<abs(total)-.1:
        for shift in (0.,.5):
            path=x/44+shift
            cell=int(path//1); k=path-cell
            f=(cell-shift)*44+22
            y=base
            if k>.63:
                r=ease((k-.63)/.37);f+=44*r;y-=13*sin(pi*r)
            feet.append((f,y))
    else:feet=[(x+look*22,base),(x-look*21,base)]
    roots=(hip,chest)
    if lift<60:fill_ell(d,x,FLOOR+5,max(8,33-lift*.35),5,'#9b8c8b')
    for i,foot in enumerate(feet):
        knee,end=solve(hip,foot,leg,leg,look)
        col=body if i==0 else INK
        capsule(d,(hip,knee,end),col,9 if rank==0 else 10)
        capsule(d,(end,(end[0]+look*13,end[1]-1)),skin,8)
    shoulder=((chest[0],chest[1]+10),(chest[0]-look*4,chest[1]+13))
    arms=[]
    for i,(tx,ty) in enumerate(((f1,y1),(f2,y2))):
        arm=31 if rank==0 else 35
        hand=(chest[0]+look*tx,chest[1]+ty)
        joint,end=solve(shoulder[i],hand,arm,arm,-look if i else look)
        arms.append((shoulder[i],joint,end))
    capsule(d,arms[1],INK,8)
    capsule(d,(hip,chest),body,18 if rank==0 else 16)
    capsule(d,((hip[0]-9,hip[1]-3),(hip[0]+9,hip[1]-3)),accent,5)
    capsule(d,arms[0],body,10 if rank==0 else 9)
    fill_ell(d,*arms[0][-1],6,6,skin,INK,1)
    hx,hy=chest[0]+look*(3 if rank==0 else 6),chest[1]-28
    if rank==0:
        fill_ell(d,hx,hy,24,25,body,INK,3)
        fill_ell(d,hx-8,hy-18,7,4,accent)
    else:
        d.rounded_rectangle((hx-22,hy-26,hx+22,hy+25),radius=13,fill=body,outline=INK,width=3)
        capsule(d,((hx-16,hy-17),(hx+13,hy-17)),accent,4)
    fill_ell(d,hx+look*13,hy-3,10,10,skin,INK,1)
    fill_ell(d,hx+look*17,hy-2,3,4,INK)
    return arms[0][-1]

def prop_values(a,b,u):
    kind,x,y,s,rot,opacity=a
    if b and b[0]!=kind: b=None
    if b is None:b=a
    e=ease((u-.12)/.78)
    return kind,lerp(x,b[1],e),lerp(y,b[2],e),max(.07,lerp(s,b[3],e)),lerp(rot,b[4],e),clamp(lerp(opacity,b[5],e))

@lru_cache(maxsize=100)
def sprite(kind):
    im=Image.new('RGBA',(168,168),(0,0,0,0));d=ImageDraw.Draw(im);I=INK
    tan='#c98760';dark='#604357';lilac='#a99aa8';honey='#e5a246';mint='#77a8a2';sky='#719bb0'
    def box(b,r,c,outline=I,width=3):d.rounded_rectangle(b,radius=r,fill=c,outline=outline,width=width)
    def ln(points,c,w):capsule(d,points,c,w)
    if kind=='bell':
        d.polygon([(51,101),(59,65),(71,51),(97,51),(111,65),(120,101)],fill=honey,outline=I,width=3)
        box((46,100,124,111),5,'#fac874')
        fill_ell(d,85,50,9,8,dark,I,1);fill_ell(d,85,113,12,11,tan,I,2)
        ln([(70,65),(64,91)],'#fff1b0',5)
    elif kind=='clock':
        fill_ell(d,84,81,54,54,STAGE,I,5);fill_ell(d,84,81,48,48,'#e9cbaa')
        for i in range(12):
            a=i*tau/12;ln([(84+cos(a)*39,81+sin(a)*39),(84+cos(a)*45,81+sin(a)*45)],I,2)
        fill_ell(d,84,81,4,4,I)
    elif kind in ('chair','shelf','table'):
        if kind=='chair':
            box((47,36,67,103),6,lilac);box((48,92,119,105),5,tan)
            ln([(58,104),(52,141)],I,7);ln([(107,104),(114,141)],I,7)
        else:
            box((28,58,138,72),6,tan);ln([(42,73),(40,139)],I,7);ln([(125,73),(129,139)],I,7)
            if kind=='shelf':box((39,109,130,119),5,tan)
    elif kind=='bag':
        ln([(83,29),(84,44)],I,6);box((57,41,111,132),14,'#a44956')
        ln([(68,58),(68,110)],'#db867f',4)
        fill_ell(d,90,69,4,4,STAGE);fill_ell(d,103,69,3,4,STAGE)
    elif kind in ('mat','rag','towel','fold'):
        if kind=='fold':
            d.polygon([(31,124),(83,82),(136,124),(84,144)],fill=mint,outline=I,width=3)
        else:
            d.polygon([(48,90),(137,90),(118,129),(27,129)],fill=mint if kind=='mat' else '#e9a6a0',outline=I,width=3)
            ln([(43,120),(116,120)],STAGE,3)
    elif kind=='shadow':
        fill_ell(d,85,43,13,13,'#534858')
        ln([(83,56),(75,92),(48,135)],'#534858',11)
        ln([(75,92),(104,133)],'#534858',10)
        ln([(81,61),(115,66),(126,44)],'#534858',9)
        ln([(81,60),(54,50),(42,29)],'#534858',8)
    elif kind in ('switch','button'):
        box((50,57,116,128),10,lilac);fill_ell(d,83,90,21,19,'#c96161',I,3)
        ln([(77,84),(86,84)],'#ffccc1',4)
    elif kind=='box':
        box((37,75,130,132),8,tan);box((31,61,135,81),6,'#f4bb80')
        fill_ell(d,85,89,5,5,I)
    elif kind=='hand':
        box((66,67,103,119),12,mint)
        for x,h in ((69,42),(81,34),(94,38),(105,51)):ln([(x,74),(x,h)],mint,10)
        ln([(69,92),(50,75)],mint,13)
    elif kind=='tape':
        fill_ell(d,76,104,29,29,honey,I,3);fill_ell(d,76,104,13,13,STAGE,I,2)
        ln([(92,114),(135,126)],honey,10)
    elif kind=='umbrella':
        d.pieslice((20,42,150,149),180,360,fill=sky,outline=I,width=3)
        ln([(84,94),(84,138),(98,139)],I,6)
        ln([(40,87),(126,87)],'#a6c4c7',3)
    elif kind=='plant':
        d.polygon([(56,109),(110,109),(101,141),(64,141)],fill=tan,outline=I,width=3)
        ln([(83,111),(83,64)],'#607b64',5)
        fill_ell(d,67,74,18,10,mint,I,1);fill_ell(d,100,63,16,10,mint,I,1)
    elif kind in ('drop','ball'):
        if kind=='drop':
            d.polygon([(78,57),(59,102),(61,113),(80,125),(102,114),(102,101)],fill='#79b5d4',outline=I,width=2)
            ln([(70,106),(73,111)],'#e5f7ff',4)
        else:fill_ell(d,84,102,26,26,honey,I,4)
    elif kind=='cone':
        d.polygon([(84,45),(112,130),(55,130)],fill=honey,outline=I,width=3)
        ln([(66,112),(104,112)],STAGE,7)
    else:
        box((49,72,117,134),8,mint);ln([(57,83),(108,83)],STAGE,3)
    return im

@lru_cache(maxsize=1024)
def prop_texture(kind,sz,ang,opacity):
    im=sprite(kind).resize((sz,sz),Image.Resampling.BICUBIC)
    if ang and kind!='clock':im=im.rotate(-ang,resample=Image.Resampling.BICUBIC,expand=True)
    if opacity<100:im.putalpha(im.getchannel('A').point(lambda p:p*opacity//100))
    return im

def draw_prop(im,p,t,ring=False):
    kind,x,y,scale,rot,opacity=p
    if opacity<.01 or not (-180<x<720):return
    j=sin(tau*t*8)*4 if ring and kind=='bell' else 0
    sz=max(12,round(168*scale))
    spr=prop_texture(kind,sz,round((rot+j)/3)*3,round(opacity*100))
    xx=round(x-spr.width/2)
    yy=round(y-sz*.82-(spr.height-sz)*.5)
    im.paste(spr,(xx,yy),spr)
    if kind=='clock':
        d=ImageDraw.Draw(im);cy=yy+sz*81/168
        capsule(d,[(x,cy),(x+cos(rot*pi/180)*34*scale,cy+sin(rot*pi/180)*34*scale)],INK,max(2,4*scale))

def pulse_fx(d,fx,u,t):
    if not fx:return
    k,x,y=fx[:3]
    if k=='ring':
        for p in (0,.48):
            q=(t*1.65+p)%1; r=18+48*q
            d.arc((x-r,y-r,x+r,y+r),-145,-20,fill='#9c4547',width=4)
            d.arc((x-r,y-r,x+r,y+r),28,154,fill='#9c4547',width=4)
    elif k=='question':
        # Non-textual orbit dots, not a punctuation glyph.
        for i in range(3):
            q=sin(t*4+i*1.7);fill_ell(d,x+i*8-8,y+q*5,2.5,2.5,'#7d6a77')
    else:
        q=(t*2)%1
        col='#80aebf' if k=='water' else '#bd735f'
        for i in range(5):
            a=(i+.5)*tau/5
            r=12+q*27;dr=8*(1-q)+3
            capsule(d,[(x+cos(a)*r,y+sin(a)*r),(x+cos(a)*(r+dr),y+sin(a)*(r+dr))],col,3)

def expanded(ep):
    prev={}
    out=[]
    for beat in ep['beats']:
        prev={**prev,**beat}
        # FX and sound are one-beat instructions, never inherited.
        out.append({**prev,'fx':beat.get('fx'),'sfx':beat.get('sfx')})
    return out

def frame(ep,t,states=None):
    states=states or expanded(ep)
    k=max(0,bisect_right([x['t'] for x in states],t)-1)
    a=states[k];b=states[min(k+1,len(states)-1)]
    local=t-a['t'];delta=b['t']-a['t'];u=clamp(local/max(delta,.001))
    im=room(ep['group']).copy();d=ImageDraw.Draw(im)
    aprops=a.get('props',{});bprops=b.get('props',{})
    props=[]
    for key in dict.fromkeys([*aprops,*bprops]):
        v=aprops.get(key)
        future=bprops.get(key)
        if v is None:v=[*future[:5],0]
        if future is None:future=[*v[:5],0]
        props.append(prop_values(v,future,u))
    visible_ring=bool(a.get('fx') and a['fx'][0]=='ring')
    if ep['id']=='01-bell':visible_ring=visible_ring and a['actors'][0][1]==-1 and a['actors'][1][1]==1
    # Depth is semantic: lights and shadows behind performers, near props over floor but not faces.
    for prop in props:draw_prop(im,prop,t,visible_ring)
    for i,(x,y) in enumerate(zip(a['actors'],b['actors'])):
        actor(d,actor_at(x,y,local,delta,i))
    if not (ep['id']=='01-bell' and a.get('fx') and a['fx'][0]=='ring' and not visible_ring):
        pulse_fx(d,a.get('fx'),u,local)
    if ep['id']=='01-bell':
        im=im.crop((54,139,486,907)).resize((W,H),Image.Resampling.BICUBIC)
    return im

def frames(ep,fps=30):
    states=expanded(ep)
    for n in range(round(ep['duration']*fps)):
        yield frame(ep,n/fps,states).tobytes()
