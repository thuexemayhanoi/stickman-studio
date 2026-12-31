"""Flexville 2D rig + sets. Zippy locked to references/02-mirror.png:
thin stick limbs, white round head, orange lightning headband+wristbands,
orange shorts, white sneakers orange sole. Mirror Zip: same face/outfit, massive black muscles."""
import math, hashlib
from PIL import Image, ImageDraw, ImageFont

W,H=1080,1920
ORANGE=(255,122,0); ORANGE_D=(230,95,0); BLACK=(25,25,30); WHITE=(255,255,255)
PINK=(255,105,180); TEAL=(38,160,175); SKY=(150,215,245)
FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(s,bold=True): return ImageFont.truetype(FONT_B if bold else FONT,s)
def lerp(a,b,t): return a+(b-a)*t
def ease(t): return t*t*(3-2*t)
def clamp(v,a=0,b=1): return max(a,min(b,v))

def grad(size,top,bottom):
    im=Image.new("RGB",size); d=ImageDraw.Draw(im)
    for y in range(size[1]):
        t=y/size[1]; d.line([(0,y),(size[0],y)],fill=tuple(int(lerp(top[i],bottom[i],t)) for i in range(3)))
    return im

def rr(d,box,r,**kw):
    r=max(0,min(int(r),int((box[2]-box[0])/2)-1,int((box[3]-box[1])/2)-1))
    d.rounded_rectangle(box,radius=r,**kw)
def limb(d,p1,p2,w,color=BLACK):
    d.line([p1,p2],fill=color,width=int(w)); d.ellipse([p1[0]-w/2,p1[1]-w/2,p1[0]+w/2,p1[1]+w/2],fill=color)
    d.ellipse([p2[0]-w/2,p2[1]-w/2,p2[0]+w/2,p2[1]+w/2],fill=color)
def shoe(d,x,y,s,flip=1):
    # white sneaker, orange sole
    rr(d,[x-62*s,y-34*s,x+70*s,y+2*s],16*s,fill=WHITE,outline=BLACK,width=max(2,int(4*s)))
    rr(d,[x-64*s,y-6*s,x+72*s,y+16*s],8*s,fill=ORANGE,outline=BLACK,width=max(2,int(3*s)))
    for i in range(3): d.line([(x-30*s+i*22*s,y-26*s),(x-18*s+i*22*s,y-12*s)],fill=(180,190,200),width=max(2,int(4*s)))
def lightning(d,cx,cy,s,color=WHITE):
    pts=[(cx+8*s,cy-22*s),(cx-14*s,cy+4*s),(cx-1*s,cy+4*s),(cx-8*s,cy+24*s),(cx+15*s,cy-5*s),(cx+2*s,cy-5*s)]
    d.polygon(pts,fill=color)

EXPR={
 "grin":dict(eye="dot",brow=0,mouth="grin"),"smirk":dict(eye="dot",brow=-1,mouth="smirk"),
 "wow":dict(eye="wide",brow=1,mouth="o"),"shock":dict(eye="wide",brow=1,mouth="o"),
 "determined":dict(eye="dot",brow=-1,mouth="flat"),"strain":dict(eye="squint",brow=-1,mouth="grit"),
 "laugh":dict(eye="happy",brow=1,mouth="laugh"),"sad":dict(eye="dot",brow=1,mouth="sad"),
 "wink":dict(eye="wink",brow=0,mouth="smirk"),"sleepy":dict(eye="squint",brow=0,mouth="flat"),
 "proud":dict(eye="dot",brow=-1,mouth="smirk"),"neutral":dict(eye="dot",brow=0,mouth="smile"),
}
def face(d,cx,cy,r,expr="grin",look=0,blink=0,mouth_open=0):
    e=EXPR.get(expr,EXPR["grin"]); er=r*0.11
    for side in (-1,1):
        ex=cx+side*r*0.36+look*r*0.08; ey=cy-r*0.05
        if blink>0.6 or e["eye"]=="happy":
            d.arc([ex-er*1.4,ey-er,ex+er*1.4,ey+er*1.6],200,340,fill=BLACK,width=max(3,int(r*0.06)))
        elif e["eye"]=="wink" and side>0:
            d.line([(ex-er*1.3,ey),(ex+er*1.3,ey)],fill=BLACK,width=max(3,int(r*0.07)))
        elif e["eye"]=="squint":
            d.line([(ex-er*1.3,ey-er*0.4),(ex+er*1.3,ey+er*0.3)],fill=BLACK,width=max(3,int(r*0.08)))
        elif e["eye"]=="wide":
            d.ellipse([ex-er*1.2,ey-er*1.7,ex+er*1.2,ey+er*1.7],fill=WHITE,outline=BLACK,width=max(2,int(r*0.04)))
            d.ellipse([ex-er*0.45,ey-er*0.45,ex+er*0.45,ey+er*0.45],fill=BLACK)
        else:
            d.ellipse([ex-er*0.75,ey-er*1.35,ex+er*0.75,ey+er*1.35],fill=BLACK)
            d.ellipse([ex-er*0.25,ey-er*0.9,ex+er*0.25,ey-er*0.4],fill=WHITE)
        by=ey-r*0.42; tilt=e["brow"]*side*r*0.10
        d.line([(ex-er*1.5,by+tilt),(ex+er*1.5,by-tilt)],fill=BLACK,width=max(3,int(r*0.075)))
    my=cy+r*0.42; mw=r*0.42
    if mouth_open>0.15:
        mh=r*(0.10+0.30*mouth_open)
        d.ellipse([cx-mw*0.55,my-mh/2,cx+mw*0.55,my+mh/2],fill=(120,40,40),outline=BLACK,width=max(2,int(r*0.04)))
        d.ellipse([cx-mw*0.35,my+mh*0.05,cx+mw*0.35,my+mh*0.45],fill=(240,120,130))
    elif e["mouth"] in ("grin","smile","laugh"):
        d.pieslice([cx-mw,my-r*0.34,cx+mw,my+r*0.34],15,165,fill=(120,40,40),outline=BLACK,width=max(2,int(r*0.04)))
        d.rectangle([cx-mw*0.92,my-r*0.02,cx+mw*0.92,my+r*0.13],fill=WHITE)
        d.line([(cx-mw*0.92,my+r*0.13),(cx+mw*0.92,my+r*0.13)],fill=BLACK,width=max(2,int(r*0.03)))
        # chipped front tooth
        d.polygon([(cx+r*0.02,my+r*0.13),(cx+r*0.14,my+r*0.13),(cx+r*0.08,my+r*0.04)],fill=(120,40,40))
    elif e["mouth"]=="smirk":
        d.arc([cx-mw*0.8,my-r*0.30,cx+mw,my+r*0.28],20,120,fill=BLACK,width=max(3,int(r*0.06)))
    elif e["mouth"]=="o":
        d.ellipse([cx-r*0.14,my-r*0.16,cx+r*0.14,my+r*0.18],fill=(120,40,40),outline=BLACK,width=max(2,int(r*0.04)))
    elif e["mouth"]=="grit":
        rr(d,[cx-mw*0.8,my-r*0.10,cx+mw*0.8,my+r*0.16],int(r*0.08),fill=WHITE,outline=BLACK,width=max(2,int(r*0.04)))
        for i in range(-2,3): d.line([(cx+i*mw*0.32,my-r*0.10),(cx+i*mw*0.32,my+r*0.16)],fill=BLACK,width=2)
    elif e["mouth"]=="sad":
        d.arc([cx-mw*0.7,my,cx+mw*0.7,my+r*0.5],200,340,fill=BLACK,width=max(3,int(r*0.06)))
    else:
        d.line([(cx-mw*0.6,my),(cx+mw*0.6,my)],fill=BLACK,width=max(3,int(r*0.06)))

def head(d,cx,cy,r,expr="grin",look=0,blink=0,mouth_open=0,band=ORANGE,hair=None,skin=WHITE):
    if hair:  # hair behind head: arc cap + sides
        d.pieslice([cx-r*1.05,cy-r*1.12,cx+r*1.05,cy+r*0.75],180,360,fill=hair)
        rr(d,[cx-r*1.08,cy-r*0.55,cx-r*0.72,cy+r*0.95],int(r*0.18),fill=hair)
        rr(d,[cx+r*0.72,cy-r*0.55,cx+r*1.08,cy+r*0.95],int(r*0.18),fill=hair)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=skin,outline=BLACK,width=max(3,int(r*0.055)))
    if band:
        d.pieslice([cx-r,cy-r,cx+r,cy+r],180,360,fill=band)
        d.rectangle([cx-r,cy-r*0.52,cx+r,cy-r*0.38],fill=band)
        d.arc([cx-r,cy-r,cx+r,cy+r],180,360,fill=BLACK,width=max(3,int(r*0.05)))
        d.line([(cx-r*0.98,cy-r*0.38),(cx+r*0.98,cy-r*0.38)],fill=BLACK,width=max(3,int(r*0.045)))
        lightning(d,cx,cy-r*0.68,r/95)
        # knot tails right
        d.polygon([(cx+r*0.92,cy-r*0.62),(cx+r*1.42,cy-r*0.88),(cx+r*1.38,cy-r*0.40),(cx+r*0.95,cy-r*0.38)],fill=band,outline=BLACK)
        d.polygon([(cx+r*0.92,cy-r*0.40),(cx+r*1.34,cy-r*0.28),(cx+r*1.22,cy+r*0.02),(cx+r*0.92,cy-r*0.18)],fill=band,outline=BLACK)
    face(d,cx,cy+r*0.10,r,expr,look,blink,mouth_open)

# pose: dict joint angles deg. 0=down, positive swings forward(right)
POSES={
 "stand":dict(la=-18,lf=-25,ra=18,rf=25,ll=-10,rl=10,lean=0,bob=0),
 "flex":dict(la=-98,lf=-82,ra=98,rf=82,ll=-14,rl=14,lean=0,bob=0),
 "flex1":dict(la=-98,lf=-82,ra=15,rf=20,ll=-14,rl=14,lean=4,bob=0),
 "wave":dict(la=-15,lf=-20,ra=155,rf=35,ll=-10,rl=10,lean=0,bob=0),
 "point":dict(la=-15,lf=-20,ra=88,rf=0,ll=-12,rl=12,lean=3,bob=0),
 "curl":dict(la=-28,lf=-118,ra=28,rf=118,ll=-12,rl=12,lean=0,bob=0),
 "lift":dict(la=-168,lf=-8,ra=168,rf=8,ll=-16,rl=16,lean=-3,bob=0),
 "squat":dict(la=-70,lf=-10,ra=70,rf=10,ll=-38,rl=38,lean=10,bob=46),
 "run":dict(la=-60,lf=-80,ra=60,rf=80,ll=-45,rl=35,lean=12,bob=0),
 "jump":dict(la=-150,lf=-30,ra=150,rf=30,ll=-30,rl=30,lean=0,bob=-70),
 "shrug":dict(la=-78,lf=-92,ra=78,rf=92,ll=-10,rl=10,lean=0,bob=0),
 "think":dict(la=-20,lf=-30,ra=35,rf=125,ll=-10,rl=10,lean=2,bob=0),
 "sneeze":dict(la=55,lf=-140,ra=-55,rf=140,ll=-14,rl=14,lean=16,bob=22),
 "push":dict(la=70,lf=15,ra=88,rf=-3,ll=-30,rl=22,lean=18,bob=10),
 "dance":dict(la=-140,lf=-40,ra=40,rf=90,ll=-22,rl=8,lean=-6,bob=-16),
 "bow":dict(la=-30,lf=-40,ra=30,rf=40,ll=-10,rl=10,lean=34,bob=30),
 "sit":dict(la=-35,lf=-45,ra=35,rf=45,ll=-80,rl=80,lean=2,bob=120),
 "fall":dict(la=-160,lf=-20,ra=160,rf=20,ll=-40,rl=15,lean=-24,bob=40),
}
def mix_pose(a,b,t):
    pa,pb=POSES[a],POSES[b]; return {k:lerp(pa[k],pb[k],ease(clamp(t))) for k in pa}
def joint(origin,length,ang_deg):
    a=math.radians(ang_deg); return (origin[0]+length*math.sin(a),origin[1]+length*math.cos(a))

def draw_zippy(d,x,ground,s=1.0,pose="stand",expr="grin",t=0,look=0,blink=0,mouth_open=0,
               outfit=ORANGE,band=ORANGE,hair=None,skin=WHITE,flip=1,hold=None):
    """Thin stick character, feet at ground. Returns hand positions dict."""
    p=POSES[pose] if isinstance(pose,str) else pose
    bob=p["bob"]*s+math.sin(t*6)*3*s
    hip=(x,ground-330*s+bob); shoulder=(x+p["lean"]*s*flip,ground-560*s+bob)
    hr=118*s; hc=(shoulder[0],shoulder[1]-hr-6*s)
    # legs
    hands={}
    for side,ang in ((-1,p["ll"]), (1,p["rl"])):
        knee=joint(hip,175*s,ang*flip); foot=joint(knee,175*s,(ang*0.35)*flip)
        limb(d,hip,knee,17*s); limb(d,knee,foot,15*s); shoe(d,foot[0],foot[1]+6*s,s,flip)
    limb(d,hip,shoulder,18*s)  # torso stick
    # shorts
    d.polygon([(hip[0]-72*s,hip[1]-40*s),(hip[0]+72*s,hip[1]-40*s),(hip[0]+80*s,hip[1]+58*s),
               (hip[0]+12*s,hip[1]+30*s),(hip[0],hip[1]+56*s),(hip[0]-12*s,hip[1]+30*s),(hip[0]-80*s,hip[1]+58*s)],
              fill=outfit,outline=BLACK)
    d.line([(hip[0]-58*s,hip[1]-34*s),(hip[0]+58*s,hip[1]-34*s)],fill=BLACK,width=max(2,int(4*s)))
    for side,ua,fa in ((-1,p["la"],p["lf"]),(1,p["ra"],p["rf"])):
        sh=(shoulder[0]+side*10*s,shoulder[1]+8*s)
        el=joint(sh,150*s,ua*flip); ha=joint(el,140*s,(ua+fa)*flip)
        limb(d,sh,el,16*s); limb(d,el,ha,15*s)
        # wristband
        wb=joint(el,112*s,(ua+fa)*flip); limb(d,wb,ha,24*s,band if band else outfit)
        d.ellipse([ha[0]-24*s,ha[1]-24*s,ha[0]+24*s,ha[1]+24*s],fill=BLACK)
        hands['l' if side<0 else 'r']=ha
    head(d,hc[0],hc[1],hr,expr,look*flip,blink,mouth_open,band,hair,skin)
    return {"hands":hands,"head":hc,"hr":hr,"hip":hip,"shoulder":shoulder}

def draw_mirror_zip(d,x,ground,s=1.0,pose="flex",expr="smirk",t=0,look=0,blink=0,mouth_open=0):
    """Massive black-muscle reflection, same head/outfit."""
    p=POSES[pose] if isinstance(pose,str) else pose
    bob=p["bob"]*s*0.5
    hip=(x,ground-360*s+bob); chest=(x+p["lean"]*s,ground-640*s+bob)
    hr=128*s; hc=(chest[0],chest[1]-hr-52*s)
    for side,ang in ((-1,p["ll"]),(1,p["rl"])):
        knee=joint((hip[0]+side*78*s,hip[1]),185*s,ang); foot=joint(knee,185*s,ang*0.3)
        limb(d,(hip[0]+side*78*s,hip[1]),knee,86*s); limb(d,knee,foot,64*s)
        d.ellipse([knee[0]-52*s,knee[1]-58*s,knee[0]+52*s,knee[1]+58*s],fill=BLACK)
        shoe(d,foot[0],foot[1]+8*s,1.25*s)
    # torso: pecs + abs
    d.polygon([(chest[0]-190*s,chest[1]-40*s),(chest[0]+190*s,chest[1]-40*s),(hip[0]+105*s,hip[1]+10*s),(hip[0]-105*s,hip[1]+10*s)],fill=BLACK)
    for side in (-1,1):
        d.ellipse([chest[0]+side*95*s-105*s,chest[1]-58*s,chest[0]+side*95*s+105*s,chest[1]+78*s],fill=BLACK)
        d.arc([chest[0]+side*95*s-88*s,chest[1]-40*s,chest[0]+side*95*s+88*s,chest[1]+62*s],20,160,fill=(70,70,80),width=max(2,int(5*s)))
    for i in range(3):
        for side in (-1,1):
            ax=chest[0]+side*48*s; ay=chest[1]+105*s+i*62*s
            rr(d,[ax-46*s,ay-28*s,ax+46*s,ay+28*s],int(20*s),fill=(38,38,46))
    # shorts
    d.polygon([(hip[0]-128*s,hip[1]-26*s),(hip[0]+128*s,hip[1]-26*s),(hip[0]+142*s,hip[1]+86*s),
               (hip[0]+24*s,hip[1]+52*s),(hip[0],hip[1]+88*s),(hip[0]-24*s,hip[1]+52*s),(hip[0]-142*s,hip[1]+86*s)],
              fill=ORANGE,outline=BLACK)
    d.line([(hip[0]-14*s,hip[1]-20*s),(hip[0]-8*s,hip[1]+26*s)],fill=WHITE,width=max(2,int(5*s)))
    d.line([(hip[0]+14*s,hip[1]-20*s),(hip[0]+8*s,hip[1]+26*s)],fill=WHITE,width=max(2,int(5*s)))
    hands={}
    for side,ua,fa in ((-1,p["la"],p["lf"]),(1,p["ra"],p["rf"])):
        sh=(chest[0]+side*185*s,chest[1]+6*s)
        el=joint(sh,175*s,ua); ha=joint(el,160*s,ua+fa)
        limb(d,sh,el,104*s); limb(d,el,ha,78*s)
        d.ellipse([sh[0]-78*s,sh[1]-78*s,sh[0]+78*s,sh[1]+78*s],fill=BLACK)
        mid=((sh[0]+el[0])/2,(sh[1]+el[1])/2); d.ellipse([mid[0]-66*s,mid[1]-66*s,mid[0]+66*s,mid[1]+66*s],fill=BLACK)
        wb=joint(el,132*s,ua+fa); limb(d,wb,ha,84*s,ORANGE)
        d.ellipse([ha[0]-40*s,ha[1]-40*s,ha[0]+40*s,ha[1]+40*s],fill=BLACK)
        hands['l' if side<0 else 'r']=ha
    head(d,hc[0],hc[1],hr,expr,look,blink,mouth_open,ORANGE)
    return {"hands":hands,"head":hc,"hr":hr,"hip":hip,"shoulder":chest}

# ---- props ----
def dumbbell(d,x,y,s=1,color=PINK,angle=0):
    a=math.radians(angle); dx,dy=math.cos(a),math.sin(a)
    p1=(x-dx*70*s,y-dy*70*s); p2=(x+dx*70*s,y+dy*70*s)
    limb(d,p1,p2,20*s,(90,90,100))
    for px,py in (p1,p2):
        rr(d,[px-30*s,py-52*s,px+30*s,py+52*s],int(16*s),fill=color,outline=BLACK,width=max(2,int(4*s)))
        d.ellipse([px-12*s,py-12*s,px+12*s,py+12*s],fill=WHITE,outline=BLACK,width=2)
def barbell(d,x,y,s=1,plates=2,color=(60,60,70)):
    limb(d,(x-260*s,y),(x+260*s,y),16*s,(120,125,135))
    for side in (-1,1):
        for i in range(plates):
            px=x+side*(190+i*42)*s
            rr(d,[px-20*s,y-(95-i*14)*s,px+20*s,y+(95-i*14)*s],int(14*s),fill=color if i%2==0 else ORANGE,outline=BLACK,width=3)
def kettlebell(d,x,y,s=1,color=ORANGE):
    d.arc([x-44*s,y-96*s,x+44*s,y-6*s],180,360,fill=(90,90,100),width=int(16*s))
    d.ellipse([x-58*s,y-62*s,x+58*s,y+54*s],fill=color,outline=BLACK,width=4)
def mirror_frame(d,box,crack=False,fog=0):
    x0,y0,x1,y1=box
    rr(d,[x0-16,y0-16,x1+16,y1+16],42,fill=(190,198,208),outline=(110,118,130),width=6)
    # glass tint
    ov=Image.new("RGBA",(int(x1-x0),int(y1-y0)),(170,225,240,70))
    return ov
def glass_shine(d,box):
    x0,y0,x1,y1=box
    d.polygon([(x0+60,y0+10),(x0+170,y0+10),(x0+40,y0+330),(x0-40,y0+330)],fill=(255,255,255,90))
    d.polygon([(x1-40,y1-300),(x1+10,y1-300),(x1-150,y1-10),(x1-200,y1-10)],fill=(255,255,255,70))
def sign(d,x,y,w,h,text,fill=WHITE,fg=BLACK,fs=44):
    rr(d,[x-w/2,y-h/2,x+w/2,y+h/2],18,fill=fill,outline=BLACK,width=5)
    f=font(fs); lines=text.split("\n")
    for i,ln in enumerate(lines):
        tw=d.textlength(ln,font=f); d.text((x-tw/2,y-h/2+14+i*(fs+8)),ln,font=f,fill=fg)
def speech(d,x,y,text,fs=46):
    f=font(fs); tw=d.textlength(text,font=f); w=tw+56; h=fs+44
    rr(d,[x-w/2,y-h/2,x+w/2,y+h/2],30,fill=WHITE,outline=BLACK,width=5)
    d.polygon([(x-18,y+h/2-4),(x+26,y+h/2-4),(x-6,y+h/2+44)],fill=WHITE,outline=BLACK)
    d.text((x-tw/2,y-fs/2-4),text,font=f,fill=BLACK)
def burst(d,x,y,r,color=(255,210,40),n=12,rot=0):
    pts=[]
    for i in range(n*2):
        a=rot+i*math.pi/n; rad=r if i%2==0 else r*0.55
        pts.append((x+rad*math.cos(a),y+rad*math.sin(a)))
    d.polygon(pts,fill=color,outline=BLACK)
def hearts(d,x,y,s,t):
    for i in range(3):
        hx=x+math.sin(t*2+i*2.1)*40*s; hy=y-((t*60+i*70)%210)*s
        r=16*s; d.ellipse([hx-r,hy-r,hx,hy],fill=(255,90,140)); d.ellipse([hx,hy-r,hx+r,hy],fill=(255,90,140))
        d.polygon([(hx-r,hy-2),(hx+r,hy-2),(hx,hy+r*1.3)],fill=(255,90,140))
def sweat(d,x,y,s,t):
    for i in range(5):
        a=i*1.26+t*3; hx=x+math.cos(a)*90*s; hy=y+math.sin(a)*40*s-abs(math.sin(t*5+i))*30*s
        d.polygon([(hx,hy-20*s),(hx-11*s,hy+8*s),(hx+11*s,hy+8*s)],fill=(90,190,255),outline=(40,120,200))
def motion_lines(d,x,y,s,flip=1):
    for i in range(4):
        yy=y-60*s+i*40*s; d.line([(x-flip*150*s,yy),(x-flip*40*s,yy)],fill=(255,255,255),width=int(9*s))

# ---- sets (8 locations), cached backgrounds ----
_cache={}
def set_bg(name):
    if name in _cache: return _cache[name].copy()
    palettes={
     "Bolt Gym":((120,205,235),(210,245,250),(90,170,215)),
     "Home":((255,214,170),(255,240,220),(215,160,110)),
     "Apartments":((190,200,235),(235,238,250),(150,155,190)),
     "Garage":((175,180,190),(225,228,235),(120,125,140)),
     "Park":((140,220,250),(225,250,235),(95,195,110)),
     "City Hall":((200,215,240),(245,248,252),(170,180,200)),
     "Market":((255,205,150),(255,240,215),(220,150,95)),
     "Rooftop":((110,180,240),(215,240,255),(130,140,165)),
    }
    top,mid,floor=palettes.get(name,palettes["Bolt Gym"])
    im=grad((W,H),top,mid); d=ImageDraw.Draw(im,"RGBA")
    # wall panels / windows
    if name in ("Bolt Gym","City Hall","Apartments"):
        for i in range(3):
            x=60+i*340; rr(d,[x,120,x+290,760],24,fill=(205,240,255),outline=(255,255,255),width=10)
            d.line([(x+145,120),(x+145,760)],fill=(255,255,255),width=8)
            d.line([(x,440),(x+290,440)],fill=(255,255,255),width=8)
            d.ellipse([x+40,180,x+150,250],fill=(255,255,255,200)); d.ellipse([x+110,160,x+240,240],fill=(255,255,255,180))
    if name=="Park" or name=="Rooftop":
        d.ellipse([800,110,960,270],fill=(255,225,90)); 
        for cx,cy in [(180,220),(520,150),(760,330)]:
            d.ellipse([cx-110,cy-45,cx+110,cy+45],fill=(255,255,255,220)); d.ellipse([cx-60,cy-75,cx+80,cy+35],fill=(255,255,255,220))
    if name=="Park":
        for x in (90,930):
            d.rectangle([x-22,760,x+22,1330],fill=(120,80,50))
            for dx,dy,r in [(0,-160,170),(-110,-60,130),(110,-60,130),(0,-40,150)]:
                d.ellipse([x+dx-r,760+dy-r,x+dx+r,760+dy+r],fill=(70,180,95))
    if name=="Home":
        rr(d,[90,180,470,560],20,fill=(255,250,240),outline=(180,130,90),width=10)
        d.polygon([(120,520),(280,300),(440,520)],fill=(255,170,90)); d.ellipse([330,240,410,320],fill=(255,210,80))
        rr(d,[640,200,980,620],24,fill=(190,230,250),outline=(255,255,255),width=10)
        d.polygon([(640,200),(760,200),(700,620),(640,620)],fill=(255,140,140)); d.polygon([(980,200),(860,200),(920,620),(980,620)],fill=(255,140,140))
    if name=="Garage":
        for i in range(6): d.line([(80,180+i*150),(1000,180+i*150)],fill=(150,155,168),width=10)
        rr(d,[720,240,980,560],16,fill=(240,245,250),outline=(140,148,160),width=8)
        for i in range(4): d.line([(760+i*55,240),(760+i*55,560)],fill=(180,188,200),width=6)
    if name=="Market":
        for i,col in enumerate([(255,110,110),(255,180,70),(90,200,160),(120,160,255)]):
            x=i*270; d.polygon([(x,300),(x+270,300),(x+235,430),(x+35,430)],fill=col)
            for j in range(4): d.polygon([(x+35+j*50,430),(x+85+j*50,430),(x+60+j*50,485)],fill=col)
    if name=="Rooftop":
        for x,hgt in [(30,520),(210,700),(420,460),(640,760),(850,560)]:
            d.rectangle([x,1330-hgt,x+170,1330],fill=(105,130,170))
            for wy in range(1330-hgt+50,1280,90):
                for wx in range(x+25,x+150,55): d.rectangle([wx,wy,wx+32,wy+44],fill=(255,235,160))
    if name=="City Hall":
        for x in (90,360,630,900):
            d.rectangle([x,300,x+80,1330],fill=(238,242,248),outline=(180,190,205),width=4)
            d.rectangle([x-16,260,x+96,310],fill=(220,228,240))
        d.polygon([(40,270),(540,110),(1040,270)],fill=(200,212,232),outline=(160,175,200))
    if name=="Apartments":
        for x in (70,760):
            rr(d,[x,820,x+250,1330],14,fill=(170,120,85),outline=(120,80,55),width=6)
            d.ellipse([x+205,1080,x+235,1110],fill=(255,215,90))
    # floor
    d.rectangle([0,1330,W,H],fill=floor)
    d.line([(0,1330),(W,1330)],fill=(255,255,255),width=6)
    for i in range(7): d.line([(i*180-200,H),(i*180+300,1330)],fill=(255,255,255,70),width=8)
    for i in range(4): d.line([(0,1450+i*130),(W,1450+i*130)],fill=(0,0,0,28),width=6)
    # set dressing bottom sides
    if name=="Bolt Gym":
        for sx in (70,880):
            rr(d,[sx,1080,sx+150,1330],14,fill=(70,80,95))
            for r in range(3):
                for c in range(2): d.ellipse([sx+18+c*66,1100+r*74,sx+74+c*66,1156+r*74],fill=(45,48,58),outline=(120,128,140),width=3)
        kettlebell(d,180,1400,0.9,ORANGE); kettlebell(d,920,1400,0.9,(60,170,220))
    if name=="Home":
        rr(d,[40,1120,430,1360],36,fill=(255,140,80),outline=BLACK,width=4)
        rr(d,[40,1040,430,1180],36,fill=(255,160,100),outline=BLACK,width=4)
        rr(d,[700,1080,1020,1360],20,fill=(120,90,70))
        for i,col in enumerate([(255,90,90),(90,180,255),(255,210,80)]): d.rectangle([730+i*90,1130,800+i*90,1310],fill=col)
    if name=="Park":
        rr(d,[60,1180,420,1260],16,fill=(160,105,65)); rr(d,[660,1180,1020,1260],16,fill=(160,105,65))
        for x in (90,360,690,960): d.rectangle([x,1260,x+26,1380],fill=(110,70,45))
        for i in range(26):
            import random; rnd=random.Random(i*7+3); fx=rnd.randint(20,1060); fy=rnd.randint(1420,1860)
            d.ellipse([fx-9,fy-9,fx+9,fy+9],fill=[(255,120,170),(255,220,80),(255,255,255)][i%3])
    if name in ("Market",):
        for sx in (40,760):
            rr(d,[sx,1100,sx+290,1360],16,fill=(170,115,70),outline=BLACK,width=4)
            for i in range(8):
                cx=sx+45+(i%4)*68; cy=1135+(i//4)*70
                d.ellipse([cx-28,cy-28,cx+28,cy+28],fill=[(255,90,80),(255,180,60),(120,220,110),(255,130,200)][i%4],outline=BLACK,width=3)
    if name=="Garage":
        for sx in (60,850):
            for i in range(3): d.ellipse([sx,1120+i*8,sx+170,1290+i*8],outline=(50,52,60),width=26)
        rr(d,[760,900,1010,1120],14,fill=(215,70,60),outline=BLACK,width=4)
        for i in range(3): d.line([(780,960+i*55),(990,960+i*55)],fill=(150,40,35),width=8)
    _cache[name]=im; return im.copy()

def caption(d,text,y=1660,fs=52):
    if not text: return
    f=font(fs); words=text.split(); lines=[]; cur=""
    for w_ in words:
        if d.textlength(cur+" "+w_,font=f)>920 and cur: lines.append(cur); cur=w_
        else: cur=(cur+" "+w_).strip()
    if cur: lines.append(cur)
    lines=lines[-3:]; h=len(lines)*(fs+12)+36
    rr(d,[46,y-h//2,1034,y+h//2],28,fill=(15,18,28,215))
    for i,ln in enumerate(lines):
        tw=d.textlength(ln,font=f)
        d.text(((W-tw)/2,y-h//2+18+i*(fs+12)),ln,font=f,fill=WHITE)
def title_card(d,text,sub=""):
    ov=Image.new("RGBA",(W,H),(10,20,40,120)); 
    f=font(76); words=text.split(); lines=[]; cur=""
    for w_ in words:
        if d.textlength(cur+" "+w_,font=f)>900 and cur: lines.append(cur); cur=w_
        else: cur=(cur+" "+w_).strip()
    if cur: lines.append(cur)
    y=560
    for ln in lines:
        tw=d.textlength(ln,font=f)
        d.text(((W-tw)/2+4,y+4),ln,font=f,fill=(0,0,0)); d.text(((W-tw)/2,y),ln,font=f,fill=WHITE); y+=96
    if sub:
        f2=font(46); tw=d.textlength(sub,font=f2); d.text(((W-tw)/2,y+16),sub,font=f2,fill=(255,220,120))
    return ov
