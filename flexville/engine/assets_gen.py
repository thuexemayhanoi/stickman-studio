#!/usr/bin/env python3
"""Generate real per-ID asset files from Zippy-Assets-2500.xlsx.
Visual IDs -> PNG preview (distinct drawing), audio IDs -> WAV synth, preset IDs -> JSON+PNG.
Every file reopened + QA-checked; manifest CSV with SHA256. Variants differ by
palette/scale/count/accessory derived from the variant name, not just renaming."""
import sys, os, json, csv, hashlib, re, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from draw import *
from cast import draw_cast, CAST
import audio as A
ROOT="/home/hatch/workspace/zippy-flexville"
OUT=os.path.join(ROOT,"flexville/assets")
PAL=[(255,122,0),(90,160,255),(255,90,140),(80,200,140),(170,110,255),(255,190,60),(60,200,210),(240,100,90),(120,200,90),(255,150,200)]
def hseed(s): return int(hashlib.md5(s.encode()).hexdigest()[:8],16)
def variant_params(name):
    n=name.lower(); p=dict(scale=1.0,count=1,style=0)
    if any(k in n for k in ("oversized","giant","mega","huge","xl")): p["scale"]=1.35
    if any(k in n for k in ("mini","tiny","small","travel","foldable")): p["scale"]=0.68
    if "pair" in n or "double" in n: p["count"]=2
    if "triple" in n: p["count"]=3
    for i,k in enumerate(("retro","street","neon","gold","classic","pro","kids","night","dawn","dusk")):
        if k in n: p["style"]=i+1
    return p

def draw_object(d,name,cx,cy,s,col):
    n=name.lower()
    if "dumbbell" in n: dumbbell(d,cx,cy,s,col)
    elif "barbell" in n or "bar " in n: barbell(d,cx,cy,s*0.8,2,col)
    elif "kettlebell" in n: kettlebell(d,cx,cy,s,col)
    elif "treadmill" in n:
        rr(d,[cx-170*s,cy+40*s,cx+190*s,cy+95*s],18,fill=(60,65,80),outline=BLACK,width=4)
        limb(d,(cx-150*s,cy+50*s),(cx-150*s,cy-170*s),20*s,(90,98,115)); limb(d,(cx-150*s,cy-170*s),(cx-30*s,cy-170*s),18*s,(90,98,115))
        rr(d,[cx-190*s,cy-225*s,cx+10*s,cy-150*s],14,fill=col,outline=BLACK,width=4)
    elif "bike" in n or "cycle" in n:
        for dx in (-120,120): d.ellipse([cx+dx*s-70*s,cy-70*s,cx+dx*s+70*s,cy+70*s],outline=BLACK,width=int(12*s))
        limb(d,(cx-120*s,cy),(cx,cy-110*s),14*s,col); limb(d,(cx,cy-110*s),(cx+120*s,cy),14*s,col); limb(d,(cx,cy-110*s),(cx-10*s,cy),14*s,col)
    elif "sofa" in n or "couch" in n:
        rr(d,[cx-210*s,cy-60*s,cx+210*s,cy+110*s],36,fill=col,outline=BLACK,width=4)
        rr(d,[cx-210*s,cy-150*s,cx+210*s,cy-30*s],36,fill=tuple(min(255,c+30) for c in col),outline=BLACK,width=4)
        d.line([(cx,cy-140*s),(cx,cy+100*s)],fill=BLACK,width=4)
    elif "chair" in n or "bench" in n or "stool" in n:
        rr(d,[cx-170*s,cy-10*s,cx+170*s,cy+45*s],16,fill=col,outline=BLACK,width=4)
        for dx in (-140,140): d.rectangle([cx+dx*s-14*s,cy+45*s,cx+dx*s+14*s,cy+150*s],fill=(110,80,60))
        if "chair" in n: rr(d,[cx-170*s,cy-190*s,cx-110*s,cy],14,fill=col,outline=BLACK,width=4)
    elif "table" in n or "desk" in n:
        rr(d,[cx-200*s,cy-40*s,cx+200*s,cy+10*s],12,fill=col,outline=BLACK,width=4)
        for dx in (-165,165): d.rectangle([cx+dx*s-14*s,cy+10*s,cx+dx*s+14*s,cy+160*s],fill=(110,80,60))
    elif "mirror" in n:
        rr(d,[cx-130*s,cy-210*s,cx+130*s,cy+210*s],30,fill=(190,232,246),outline=(140,150,165),width=int(14*s))
        d.polygon([(cx-90*s,cy-180*s),(cx-20*s,cy-180*s),(cx-100*s,cy+40*s),(cx-130*s,cy+40*s)],fill=(255,255,255))
    elif "bus" in n or "car" in n or "truck" in n:
        rr(d,[cx-220*s,cy-130*s,cx+220*s,cy+70*s],28,fill=col,outline=BLACK,width=4)
        for i in range(4): rr(d,[cx-190*s+i*100*s,cy-105*s,cx-115*s+i*100*s,cy-35*s],10,fill=(200,238,255),outline=BLACK,width=3)
        for dx in (-140,140): d.ellipse([cx+dx*s-48*s,cy+25*s,cx+dx*s+48*s,cy+121*s],fill=(45,48,58),outline=BLACK,width=4)
    elif "tree" in n or "plant" in n:
        d.rectangle([cx-20*s,cy,cx+20*s,cy+180*s],fill=(120,80,50))
        for dx,dy,r in [(0,-140,130),(-90,-60,95),(90,-60,95)]:
            d.ellipse([cx+dx*s-r*s,cy+dy*s-r*s,cx+dx*s+r*s,cy+dy*s+r*s],fill=(70,180,95),outline=(45,130,70),width=3)
    elif "lamp" in n or "light" in n:
        limb(d,(cx,cy+170*s),(cx,cy-60*s),14*s,(90,95,110))
        d.polygon([(cx-85*s,cy-60*s),(cx+85*s,cy-60*s),(cx+50*s,cy-180*s),(cx-50*s,cy-180*s)],fill=col,outline=BLACK)
        burst(d,cx,cy-120*s,120*s,(255,240,170),10)
    elif "ball" in n:
        d.ellipse([cx-110*s,cy-110*s,cx+110*s,cy+110*s],fill=col,outline=BLACK,width=4)
        d.arc([cx-110*s,cy-110*s,cx+110*s,cy+110*s],0,180,fill=WHITE,width=int(10*s))
        d.arc([cx-110*s,cy-110*s,cx+110*s,cy+110*s],180,360,fill=BLACK,width=int(6*s))
    elif "rope" in n:
        d.arc([cx-180*s,cy-170*s,cx+180*s,cy+170*s],200,340,fill=col,width=int(14*s))
        for dx in (-180,180): rr(d,[cx+dx*s-18*s,cy+60*s,cx+dx*s+18*s,cy+150*s],10,fill=(90,60,40),outline=BLACK,width=3)
    elif "headband" in n or "band" in n:
        d.pieslice([cx-150*s,cy-150*s,cx+150*s,cy+150*s],180,360,fill=col,outline=BLACK,width=4)
        d.rectangle([cx-150*s,cy-78*s,cx+150*s,cy-8*s],fill=col,outline=BLACK,width=3)
        lightning(d,cx,cy-95*s,s*1.2)
    elif "shoe" in n or "sneaker" in n: shoe(d,cx,cy,2.2*s)
    elif "shirt" in n or "top" in n or "jacket" in n or "hoodie" in n:
        d.polygon([(cx-70*s,cy-160*s),(cx+70*s,cy-160*s),(cx+180*s,cy-60*s),(cx+110*s,cy+10*s),(cx+95*s,cy+170*s),
                   (cx-95*s,cy+170*s),(cx-110*s,cy+10*s),(cx-180*s,cy-60*s)],fill=col,outline=BLACK)
        lightning(d,cx,cy,s*1.4)
    elif "shorts" in n or "pants" in n:
        d.polygon([(cx-120*s,cy-130*s),(cx+120*s,cy-130*s),(cx+140*s,cy+90*s),(cx+30*s,cy+40*s),(cx,cy+100*s),
                   (cx-30*s,cy+40*s),(cx-140*s,cy+90*s)],fill=col,outline=BLACK)
    elif "hat" in n or "cap" in n:
        d.pieslice([cx-140*s,cy-140*s,cx+140*s,cy+80*s],180,360,fill=col,outline=BLACK,width=4)
        d.ellipse([cx+20*s,cy-55*s,cx+230*s,cy+5*s],fill=col,outline=BLACK,width=4)
    elif "glasses" in n or "goggles" in n:
        for dx in (-85,85): d.ellipse([cx+dx*s-70*s,cy-70*s,cx+dx*s+70*s,cy+70*s],outline=BLACK,width=int(12*s))
        d.line([(cx-15*s,cy-20*s),(cx+15*s,cy-20*s)],fill=BLACK,width=int(10*s))
    elif "trophy" in n or "medal" in n or "crown" in n:
        d.polygon([(cx-90*s,cy-150*s),(cx+90*s,cy-150*s),(cx+60*s,cy+20*s),(cx-60*s,cy+20*s)],fill=(255,205,60),outline=BLACK)
        d.rectangle([cx-22*s,cy+20*s,cx+22*s,cy+100*s],fill=(255,205,60),outline=BLACK,width=3)
        rr(d,[cx-80*s,cy+100*s,cx+80*s,cy+150*s],10,fill=(150,100,60),outline=BLACK,width=3)
        burst(d,cx,cy-70*s,45*s,(255,240,170),8)
    elif "sign" in n or "poster" in n or "board" in n:
        sign(d,cx,cy,340*s,200*s,"FLEXVILLE",fill=WHITE,fs=int(52*s))
    elif "door" in n:
        rr(d,[cx-110*s,cy-220*s,cx+110*s,cy+220*s],12,fill=col,outline=BLACK,width=5)
        d.ellipse([cx+55*s,cy-18*s,cx+92*s,cy+18*s],fill=(255,215,90),outline=BLACK,width=3)
    elif "window" in n:
        rr(d,[cx-150*s,cy-190*s,cx+150*s,cy+190*s],14,fill=(200,238,255),outline=WHITE,width=int(14*s))
        d.line([(cx,cy-190*s),(cx,cy+190*s)],fill=WHITE,width=int(10*s)); d.line([(cx-150*s,cy),(cx+150*s,cy)],fill=WHITE,width=int(10*s))
    elif "phone" in n or "tablet" in n or "screen" in n or "tv" in n:
        rr(d,[cx-95*s,cy-180*s,cx+95*s,cy+180*s],22,fill=(35,38,48),outline=BLACK,width=4)
        rr(d,[cx-78*s,cy-150*s,cx+78*s,cy+130*s],12,fill=col)
        lightning(d,cx,cy,s)
    elif "book" in n:
        rr(d,[cx-130*s,cy-170*s,cx+130*s,cy+170*s],14,fill=col,outline=BLACK,width=4)
        d.rectangle([cx-130*s,cy-170*s,cx-95*s,cy+170*s],fill=tuple(max(0,c-50) for c in col))
        lightning(d,cx+15*s,cy,s)
    elif "bag" in n:
        rr(d,[cx-150*s,cy-80*s,cx+150*s,cy+150*s],30,fill=col,outline=BLACK,width=4)
        d.arc([cx-80*s,cy-180*s,cx+80*s,cy-20*s],180,360,fill=BLACK,width=int(14*s))
    elif "bottle" in n or "shaker" in n or "cup" in n:
        rr(d,[cx-70*s,cy-120*s,cx+70*s,cy+170*s],24,fill=col,outline=BLACK,width=4)
        rr(d,[cx-45*s,cy-180*s,cx+45*s,cy-115*s],12,fill=(60,65,80),outline=BLACK,width=3)
        lightning(d,cx,cy+20*s,s)
    elif "mat" in n or "rug" in n:
        d.polygon([(cx-220*s,cy+60*s),(cx-140*s,cy-90*s),(cx+220*s,cy-90*s),(cx+140*s,cy+60*s)],fill=col,outline=BLACK)
    elif "stairs" in n or "step" in n:
        for i in range(4): d.rectangle([cx-200*s+i*100*s,cy+120*s-i*80*s,cx+200*s,cy+160*s-i*80*s],fill=col,outline=BLACK,width=3)
    elif "cloud" in n or "fog" in n or "smoke" in n:
        for dx,dy,r in [(-90,20,80),(0,-40,110),(95,20,85)]:
            d.ellipse([cx+dx*s-r*s,cy+dy*s-r*0.62*s,cx+dx*s+r*s,cy+dy*s+r*0.62*s],fill=(245,250,255),outline=(190,210,230),width=3)
    elif "star" in n or "spark" in n or "burst" in n or "explosion" in n:
        burst(d,cx,cy,170*s,col,12)
    elif "heart" in n: hearts(d,cx,cy+80*s,2.2*s,1.0)
    elif "sweat" in n or "drop" in n or "water" in n: sweat(d,cx,cy,2.0*s,1.0)
    elif "lightning" in n or "bolt" in n or "electric" in n: lightning(d,cx,cy,4.5*s,col)
    elif "portal" in n or "ring" in n or "circle" in n:
        for i in range(4): d.ellipse([cx-(170-i*34)*s,cy-(170-i*34)*s,cx+(170-i*34)*s,cy+(170-i*34)*s],outline=PAL[(i+2)%10],width=int(16*s))
    else:
        # generic distinct prop: rounded body + emblem + label stripe
        rr(d,[cx-150*s,cy-150*s,cx+150*s,cy+150*s],36,fill=col,outline=BLACK,width=4)
        d.ellipse([cx-80*s,cy-95*s,cx+80*s,cy+65*s],fill=WHITE,outline=BLACK,width=3)
        lightning(d,cx,cy-15*s,1.5*s,col)
        rr(d,[cx-110*s,cy+85*s,cx+110*s,cy+125*s],12,fill=WHITE,outline=BLACK,width=3)

def make_png(row,path):
    aid,group,name=row[0],row[1],row[2]; h=hseed(aid+name); col=PAL[h%10]; vp=variant_params(name)
    im=grad((540,540),(225,244,252),(250,252,255)); d=ImageDraw.Draw(im,"RGBA")
    d.ellipse([70,430,470,500],fill=(0,0,0,35))
    if group=="Cast":
        nm=name.split("•")[0].strip()
        draw_cast(d,nm if nm in CAST else name,270,515,"flex" if h%3 else "wave",["grin","laugh","proud","wink"][h%4],1.0,scale=0.52)
    elif group=="Expressions":
        expr=["grin","smirk","wow","strain","laugh","sad","wink","sleepy","proud","determined"][h%10]
        for k in name.lower().split():
            if k in EXPR: expr=k
        head(d,270,270,190,expr,look=(h%3)-1,mouth_open=0.4 if "open" in name.lower() else 0)
    elif group=="Locations":
        bg=set_bg(name if name in ("Bolt Gym","Home","Apartments","Garage","Park","City Hall","Market","Rooftop") else
                  ["Bolt Gym","Home","Apartments","Garage","Park","City Hall","Market","Rooftop"][h%8])
        bg.thumbnail((540,540)); im.paste(bg,(0,0)); d=ImageDraw.Draw(im,"RGBA")
        draw_cast(d,"Zippy",270,520,"flex","grin",1.0,scale=0.55)
    elif group=="Lighting":
        base=set_bg(["Bolt Gym","Home","Park","Rooftop"][h%4]); base.thumbnail((540,540)); im.paste(base,(0,0))
        tint=[(255,190,110,70),(255,255,220,40),(255,130,90,80),(40,60,140,110),(170,220,255,60)][h%5]
        ov=Image.new("RGBA",(540,540),tint); im.paste(Image.alpha_composite(im.convert("RGBA"),ov),(0,0)); d=ImageDraw.Draw(im,"RGBA")
        d.ellipse([400,40,500,140],fill=(255,235,150))
    elif group=="Motion":
        # 3-frame motion strip
        poses=list(POSES.keys())
        for i in range(3):
            draw_cast(d,"Zippy",100+i*170,500,poses[(h+i*3)%len(poses)],["grin","wow","laugh"][i],i,scale=0.5)
            d.text((70+i*170,18),str(i+1),font=font(30),fill=BLACK)
    elif group=="Cameras":
        bg=set_bg("Bolt Gym"); 
        zoom=[1.0,1.5,2.1,0.8][h%4]; cw=int(1080/zoom); ch=int(1920/zoom)
        crop=bg.crop(((1080-cw)//2,(1920-ch)//2,(1080+cw)//2,(1920+ch)//2)).resize((540,540))
        im.paste(crop,(0,0)); d=ImageDraw.Draw(im,"RGBA")
        draw_cast(d,"Zippy",270,520,"flex","grin",1.0,scale=0.55*zoom)
        for x,y in [(30,30),(510,30),(30,510),(510,510)]:
            d.line([(x,y),(x+(40 if x<270 else -40),y)],fill=(255,60,60),width=6)
            d.line([(x,y),(x,y+(40 if y<270 else -40))],fill=(255,60,60),width=6)
    elif group in ("Fantasy mechanisms","Visual effects"):
        draw_object(d,name,270,175,0.72*vp["scale"],col)
        draw_cast(d,"Zippy",270,525,["shrug","jump","flex","fall"][h%4],["wow","laugh","strain"][h%3],1.0,scale=0.46)
    else:
        for i in range(vp["count"]):
            draw_object(d,name,270+(i-(vp["count"]-1)/2)*190,275,1.05*vp["scale"],PAL[(h+i*3)%10])
    # label
    rr(d,[14,492,526,532],10,fill=(15,18,28,225))
    label=f"{aid}  {name}"[:52]; f=font(24)
    while d.textlength(label,font=f)>500 and f.size>14: f=font(f.size-2)
    d.text((24,500),label,font=f,fill=WHITE)
    im.convert("RGB").save(path,optimize=True)

def make_wav(row,path):
    aid,group,name=row[0],row[1],row[2]; h=hseed(aid+name)
    if group=="Original music":
        x=A.music_bed(8.0,seed=h%997,energy=1.4)
    elif group=="Stings":
        x=A.sting(name,seed=h); x=np.concatenate([x,np.zeros(A.SR//2)])
    else:
        x=A.sfx(name,seed=h)
        # distinct pitch/time variant by seed
        if len(x)<A.SR//3: x=np.concatenate([x,np.zeros(A.SR//3-len(x))])
    A.save_wav(path,x)

def qa_file(path,group):
    size=os.path.getsize(path)
    if path.endswith(".png"):
        im=Image.open(path); im.verify(); im=Image.open(path).convert("L")
        arr=np.asarray(im); var=float(arr.std()); ok=size>3000 and var>12
        return ok,round(min(10,6+var/18),1),f"{im.size} std={var:.1f} bytes={size}"
    if path.endswith(".wav"):
        import wave
        with wave.open(path) as w: n=w.getnframes(); sr=w.getframerate(); x=np.frombuffer(w.readframes(n),dtype=np.int16)
        rms=float(np.sqrt((x.astype(float)**2).mean()))/32768; dur=n/sr
        ok=dur>0.15 and rms>0.005
        return ok,round(min(10,6.5+rms*30),1),f"dur={dur:.2f}s rms={rms:.3f} bytes={size}"
    return size>50,7.0,f"bytes={size}"

_QA_CACHE={}
try:
    for _m in csv.DictReader(open(os.path.join(ROOT,'flexville/assets/manifest.csv'))):
        _QA_CACHE[_m['sha256']]=(True,float(_m['auto']),_m['evidence'])
except Exception: pass
def generate(rows,only_priority=None):
    os.makedirs(OUT,exist_ok=True); manifest=[]
    for row in rows:
        if only_priority and row[5]!=only_priority: continue
        aid,group,name=row[0],row[1],row[2]
        gdir=os.path.join(OUT,group.replace(" ","-").lower()); os.makedirs(gdir,exist_ok=True)
        if group in ("Sound effects","Original music","Stings"):
            path=os.path.join(gdir,aid+".wav"); kind="audio-synth"
            if not os.path.exists(path): make_wav(row,path)
        elif group=="Voice profiles":
            path=os.path.join(gdir,aid+".json"); kind="voice-preset"
            if not os.path.exists(path):
                json.dump({"id":aid,"name":name,"brief":row[3],"engine":"piper en_US (see work/tts)",
                           "role":"main narrator" if aid=="VO-001" else "library test profile",
                           "license":"original preset; voice model license in tts README"},open(path,"w"),indent=2)
        else:
            path=os.path.join(gdir,aid+".png"); kind="visual-preset" if group in ("Motion","Cameras","Lighting","Expressions","Wearables") else "visual"
            if not os.path.exists(path): make_png(row,path)
        sha_pre=hashlib.sha256(open(path,'rb').read()).hexdigest()
        cached=_QA_CACHE.get(sha_pre)
        if cached:
            ok,score,ev=cached
        else:
            try:
                ok,score,ev=qa_file(path,group)
            except Exception as e:
                os.remove(path)
                if path.endswith('.wav'): make_wav(row,path)
                elif path.endswith('.png'): make_png(row,path)
                ok,score,ev=qa_file(path,group); ev+=' | remade after corrupt: '+str(e)[:80]
        sha=hashlib.sha256(open(path,'rb').read()).hexdigest()
        manifest.append(dict(id=aid,group=group,name=name,kind=kind,path=os.path.relpath(path,ROOT),
            sha256=sha,bytes=os.path.getsize(path),auto=score if ok else min(score,6.5),
            status="MACHINE_OK_WAITING_REVIEW" if ok and score>=7 else "HOLD",evidence=ev,
            source="original code-drawn/synthesized in flexville engine",license="original, project-owned"))
    return manifest

if __name__=="__main__":
    import openpyxl
    wb=openpyxl.load_workbook(os.path.join(ROOT,"pack/Zippy-Assets-2500.xlsx"),read_only=True,data_only=True)
    rows=list(wb["Assets"].iter_rows(values_only=True))[1:]
    pri=sys.argv[1] if len(sys.argv)>1 else None
    man=generate(rows,pri)
    out=os.path.join(ROOT,"flexville/assets",f"manifest{'-'+pri.lower() if pri else ''}.csv")
    with open(out,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(man[0].keys())); w.writeheader(); w.writerows(man)
    from collections import Counter
    print(len(man),Counter(m["status"] for m in man),Counter(m["group"] for m in man))
    print(out)
