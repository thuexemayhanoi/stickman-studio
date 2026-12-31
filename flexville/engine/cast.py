"""Cast variants on the Zippy rig. 11 original + 6 new adult women + generic expansion."""
import math
from draw import *
# name: outfit, band, hair, skin, accessory, scale, dress
CAST={
 "Zippy":dict(outfit=ORANGE,band=ORANGE,hair=None,skin=WHITE,acc=None,s=1.0),
 "Mirror Zip":dict(mirror=True,s=1.0),
 "Mom":dict(outfit=(235,90,140),band=(235,90,140),hair=(90,55,35),skin=(255,226,200),acc="bun",s=0.96,dress=True),
 "Dad":dict(outfit=(60,110,200),band=(60,110,200),hair=(60,45,35),skin=(255,220,190),acc="cap",s=1.04),
 "Gran June":dict(outfit=(150,90,200),band=(200,200,210),hair=(225,225,230),skin=(255,228,205),acc="glasses",s=0.9,dress=True),
 "Pip":dict(outfit=(80,200,120),band=(80,200,120),hair=(70,45,30),skin=(255,226,200),acc=None,s=0.78),
 "Bean":dict(dog=True,s=0.62),
 "Mr. Pike":dict(outfit=(90,95,110),band=(60,65,80),hair=(50,50,55),skin=(255,222,195),acc="glasses",s=1.02),
 "Coach Dot":dict(outfit=(30,180,190),band=(30,180,190),hair=(40,35,35),skin=(235,190,160),acc="whistle",s=0.98,dress=False),
 "Boo":dict(outfit=(220,235,255),band=None,hair=None,skin=(240,248,255),acc="ghost",s=0.95),
 "Mayor Watt":dict(outfit=(45,60,130),band=(255,205,60),hair=(120,120,130),skin=(255,224,198),acc="tie",s=1.0),
 # 6 new adult women, distinct personalities/palettes
 "Luna":dict(outfit=(120,110,235),band=(255,220,90),hair=(45,40,80),skin=(255,230,210),acc="star",s=0.97,dress=True,role="calm yoga instructor, moon hairpin"),
 "Ruby":dict(outfit=(220,45,70),band=(220,45,70),hair=(150,35,45),skin=(245,205,175),acc="ponytail",s=0.99,dress=False,role="fiery boxing coach"),
 "Mia":dict(outfit=(255,170,40),band=(255,170,40),hair=(95,60,35),skin=(255,226,200),acc="cap",s=0.95,dress=False,role="cheerful sports reporter"),
 "Bella":dict(outfit=(245,120,180),band=(245,120,180),hair=(210,160,90),skin=(255,232,212),acc="bun",s=0.96,dress=True,role="elegant dance trainer"),
 "Nova":dict(outfit=(40,200,220),band=(40,200,220),hair=(30,160,190),skin=(240,210,185),acc="glasses",s=0.97,dress=False,role="inventor, gadget belt"),
 "Zara":dict(outfit=(60,190,110),band=(60,190,110),hair=(35,30,30),skin=(205,160,125),acc="ponytail",s=0.98,dress=False,role="trail runner, fearless"),
 "Cleaner":dict(outfit=(90,200,160),band=(90,200,160),hair=(70,55,40),skin=(255,224,198),acc="cap",s=0.97),
}
def draw_cast(d,name,x,ground,pose="stand",expr="grin",t=0,look=0,blink=0,mouth_open=0,scale=1.0):
    c=CAST.get(name)
    if c is None:  # generic expansion character: deterministic palette from name
        import hashlib; h=int(hashlib.md5(name.encode()).hexdigest()[:6],16)
        cols=[(255,122,0),(90,160,255),(255,90,140),(80,200,140),(170,110,255),(255,190,60),(60,200,210),(240,100,90)]
        c=dict(outfit=cols[h%8],band=cols[(h//8)%8],hair=[(60,45,35),(35,30,30),(150,100,60),(210,170,100),None][h%5],
               skin=[WHITE,(255,226,200),(240,205,175),(205,160,125)][h%4],acc=[None,"cap","glasses","bun"][h%4],s=0.92+(h%10)/60,dress=(h%3==0))
    s=scale*c.get("s",1.0)
    if c.get("mirror"): return draw_mirror_zip(d,x,ground,s,pose,expr,t,look,blink,mouth_open)
    if c.get("dog"): return draw_dog(d,x,ground,s,pose,expr,t)
    if c.get("acc")=="ghost":
        # translucent ghost body
        bob=math.sin(t*3)*14
        d.polygon([(x-105*s,ground-40+bob),(x-105*s,ground-430*s+bob),(x+105*s,ground-430*s+bob),(x+105*s,ground-40+bob),
                   (x+60*s,ground-95*s+bob),(x,ground-40+bob),(x-60*s,ground-95*s+bob)],fill=(225,242,255,215),outline=(150,190,225))
        head(d,x,ground-520*s+bob,105*s,expr,look,blink,mouth_open,None,None,(245,250,255))
        return {"hands":{},"head":(x,ground-520*s+bob),"hr":105*s}
    r=draw_zippy(d,x,ground,s,pose,expr,t,look,blink,mouth_open,outfit=c["outfit"],band=c["band"],hair=c["hair"],skin=c["skin"])
    hip=r["hip"]
    if c.get("dress"):
        d.polygon([(hip[0]-46*s,hip[1]-150*s),(hip[0]+46*s,hip[1]-150*s),(hip[0]+105*s,hip[1]+95*s),(hip[0]-105*s,hip[1]+95*s)],
                  fill=c["outfit"],outline=BLACK)
    acc=c.get("acc"); hc=r["head"]; hr=r["hr"]
    if acc=="bun": d.ellipse([hc[0]-34*s,hc[1]-hr-52*s,hc[0]+34*s,hc[1]-hr+16*s],fill=c["hair"] or (90,55,35),outline=BLACK,width=3)
    if acc=="ponytail":
        d.polygon([(hc[0]+hr*0.7,hc[1]-hr*0.7),(hc[0]+hr*1.5,hc[1]+hr*0.5),(hc[0]+hr*0.75,hc[1]+hr*0.9)],fill=c["hair"],outline=BLACK)
    if acc=="cap":
        d.pieslice([hc[0]-hr,hc[1]-hr,hc[0]+hr,hc[1]+hr*0.2],180,360,fill=c["outfit"],outline=BLACK,width=3)
        d.ellipse([hc[0]+hr*0.2,hc[1]-hr*0.52,hc[0]+hr*1.55,hc[1]-hr*0.18],fill=c["outfit"],outline=BLACK,width=3)
    if acc=="glasses":
        for side in (-1,1):
            ex=hc[0]+side*hr*0.36; ey=hc[1]+hr*0.05
            d.ellipse([ex-hr*0.30,ey-hr*0.30,ex+hr*0.30,ey+hr*0.30],outline=BLACK,width=max(3,int(5*s)))
        d.line([(hc[0]-hr*0.06,hc[1]+hr*0.05),(hc[0]+hr*0.06,hc[1]+hr*0.05)],fill=BLACK,width=4)
    if acc=="star": burst(d,hc[0]+hr*0.78,hc[1]-hr*0.72,30*s,(255,220,90),5)
    if acc=="tie":
        d.polygon([(hip[0]-16*s,hip[1]-300*s),(hip[0]+16*s,hip[1]-300*s),(hip[0]+10*s,hip[1]-150*s),(hip[0],hip[1]-110*s),(hip[0]-10*s,hip[1]-150*s)],fill=(220,50,60),outline=BLACK)
    if acc=="whistle":
        d.line([(hip[0]-40*s,hip[1]-330*s),(hip[0],hip[1]-190*s),(hip[0]+40*s,hip[1]-330*s)],fill=BLACK,width=4)
        d.ellipse([hip[0]-22*s,hip[1]-215*s,hip[0]+22*s,hip[1]-175*s],fill=(255,210,60),outline=BLACK,width=3)
    return r

def draw_dog(d,x,ground,s=0.62,pose="stand",expr="grin",t=0):
    bob=abs(math.sin(t*7))*10*s if pose in ("run","jump","dance") else 0
    y=ground-bob
    wag=math.sin(t*10)*26*s
    limb(d,(x-150*s,y-190*s),(x-235*s,y-300*s+wag),26*s,(190,130,80))
    d.ellipse([x-175*s,y-285*s,x+150*s,y-95*s],fill=(215,160,105),outline=BLACK,width=4)
    d.ellipse([x-60*s,y-250*s,x+70*s,y-130*s],fill=(245,225,200))
    for lx in (-120,-45,70,130):
        limb(d,(x+lx*s,y-130*s),(x+lx*s,y-8*s),30*s,(190,130,80))
        d.ellipse([x+lx*s-30*s,y-26*s,x+lx*s+38*s,y+2*s],fill=WHITE,outline=BLACK,width=3)
    hx,hy=x+185*s,y-300*s
    d.polygon([(hx-70*s,hy-60*s),(hx-130*s,hy+95*s),(hx-10*s,hy+40*s)],fill=(150,95,55),outline=BLACK)  # ear
    d.ellipse([hx-95*s,hy-95*s,hx+95*s,hy+95*s],fill=(225,175,120),outline=BLACK,width=4)
    d.ellipse([hx+20*s,hy-5*s,hx+125*s,hy+75*s],fill=(250,235,215),outline=BLACK,width=3)
    d.ellipse([hx+88*s,hy+8*s,hx+128*s,hy+44*s],fill=BLACK)
    d.ellipse([hx-38*s,hy-48*s,hx+2*s,hy-2*s],fill=BLACK); d.ellipse([hx-28*s,hy-42*s,hx-12*s,hy-26*s],fill=WHITE)
    d.arc([hx+30*s,hy+18*s,hx+105*s,hy+80*s],15,130,fill=BLACK,width=4)
    d.polygon([(hx+52*s,hy+62*s),(hx+88*s,hy+62*s),(hx+70*s,hy+112*s)],fill=(255,130,160),outline=BLACK)
    rr(d,[hx-92*s,hy+62*s,hx+30*s,hy+102*s],int(14*s),fill=(220,60,70),outline=BLACK,width=3)
    return {"hands":{},"head":(hx,hy),"hr":95*s}
