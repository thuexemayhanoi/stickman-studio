#!/usr/bin/env python3
"""Render one Flexville episode: script.json + TTS sentences -> 1080x1920 30fps MP4+SRT+JPG+JSON+QA."""
import sys, os, json, re, math, subprocess, hashlib, argparse, wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from draw import *
from cast import draw_cast, CAST
import audio as A

ROOT="/home/hatch/workspace/zippy-flexville"
POSE_KW=[("flex|pose|muscle|bicep","flex"),("wave|hello|bye","wave"),("point|look|see that|watch","point"),
 ("curl|lift|pick up|bench|press|raise","lift"),("squat|sit|chair|sofa","squat"),("run|race|chase|step|walk|hurry","run"),
 ("jump|leap|bounce|fly|float","jump"),("shrug|don't know|maybe","shrug"),("think|idea|wait|hmm","think"),
 ("sneeze|achoo","sneeze"),("push|pull|drag|open","push"),("dance|spin|party|celebrat","dance"),
 ("bow|thank|sorry","bow"),("fall|trip|slip|crash","fall"),("shout|hey|stop|wow","point")]
EXPR_KW=[("wow|enormous|giant|huge|impossible|magic","wow"),("laugh|funny|ha!|giggle","laugh"),
 ("strain|heavy|hard|push|grit","strain"),("proud|winner|best|champion","proud"),
 ("sad|sorry|lost|miss","sad"),("sleep|tired|yawn|rest","sleepy"),("sneak|secret|whisper","wink"),
 ("angry|quit|refused|stop","determined")]
def pick(kws,text,default):
    t=text.lower()
    for pat,val in kws:
        if re.search(pat,t): return val
    return default
def sentences(text):
    parts=re.split(r'(?<=[.!?])\s+',text.strip())
    return [p.strip() for p in parts if p.strip()]
def wav_dur(p):
    with wave.open(p) as w: return w.getnframes()/w.getframerate()
def tts_sentence(text,out):
    cli=os.path.join(ROOT,"work/tts/tts.py")
    if os.path.exists(cli):
        r=subprocess.run([sys.executable,cli,"--text",text,"--out",out],capture_output=True,text=True,timeout=300)
        if r.returncode==0 and os.path.exists(out) and os.path.getsize(out)>1000: return True
        print("TTS fail:",r.stderr[-500:],file=sys.stderr)
    return False

def plan(ep):
    shots=[]; 
    for sc in ep["scenes"]:
        sents=sentences(sc["voiceover"]); win=sc["end_s"]-sc["start_s"]
        # voice est 2.35 words/s; allocate proportional, keep action tail >=18%
        weights=[max(1.2,len(s.split())/2.35) for s in sents]
        tot=sum(weights); usable=win*0.84
        t=sc["start_s"]
        for i,(s,w) in enumerate(zip(sents,weights)):
            dur=max(1.6,usable*w/tot)
            shots.append(dict(beat=sc["beat"],start=t,end=t+dur,text=s,action=sc["action"],sfx=sc["sfx"] if i==0 else None))
            t+=dur
        shots.append(dict(beat=sc["beat"],start=t,end=sc["end_s"],text="",action=sc["action"],sfx=None,tail=True))
    return shots

def draw_shot(ep,shot,t_global,cast_names,guest):
    im=set_bg(ep["location"]); d=ImageDraw.Draw(im,"RGBA")
    dur=shot["end"]-shot["start"]; lt=(t_global-shot["start"])/max(dur,0.01)
    txt=(shot["text"]+" "+shot["action"]).lower()
    pose=pick(POSE_KW,txt,["stand","flex1","point","shrug","think","wave"][shot.get("cam",0)%6] if not shot.get("tail") else "dance")
    expr=pick(EXPR_KW,txt,"grin")
    # pose interpolation within shot: start stand -> pose -> hold with bounce
    p=mix_pose("stand",pose,min(1,lt*3)) if lt<0.4 else POSES[pose]
    if pose in ("run","dance","jump"): p=dict(p); p["bob"]+= -abs(math.sin(t_global*7))*26
    if pose=="curl" or "curl" in txt: p=mix_pose("stand","curl",0.5+0.5*math.sin(t_global*4))
    cam=shot.get("cam",0)
    scale=[0.95,1.12,0.85,1.22][cam%4]; ground=1500 if cam%2==0 else 1560
    zx=300+math.sin(shot["beat"]*1.7+cam)*60 + (lt-0.5)*70
    partner=ep.get("co_star","")
    reflection = partner=="Mirror Zip" or "reflection" in ep["title"].lower() or "mirror" in txt
    mirror_box=None
    if reflection:
        mirror_box=(500,260,1020,1440)
        rr(d,[mirror_box[0]-16,mirror_box[1]-16,mirror_box[2]+16,mirror_box[3]+16],42,fill=(190,198,208),outline=(110,118,130),width=6)
        d.rectangle(mirror_box,fill=(188,233,246))
        if ep["id"] in ("ZG48","ZG49","ZG50"):  # continuity crack
            pts=[(880,420),(830,560),(900,700),(845,860)]
            d.line(pts,fill=(255,255,255),width=5); d.line([(830,560),(760,620)],fill=(255,255,255),width=4)
    # guest/supporting background cameo (never replaces leads)
    if guest and shot["beat"] in (2,5) and cam%2==0:
        draw_cast(d,guest,140,1420,"wave" if lt<0.5 else "flex","laugh",t_global,scale=0.72)
    # partner
    pres=None
    if partner:
        px=760; ppose=pose if partner=="Mirror Zip" else pick(POSE_KW,txt,"stand")
        if partner=="Mirror Zip" and shot["beat"] in (4,5): ppose=pose
        pexpr="smirk" if partner=="Mirror Zip" else pick(EXPR_KW,txt,"grin")
        pres=draw_cast(d,partner,px,ground-40,ppose,pexpr,t_global,look=-1,scale=scale*0.98)
        if mirror_box: glass_shine(d,mirror_box)
    # Zippy lead
    blink=1 if (t_global*0.9)%3.7<0.12 else 0
    mouth=0.55+0.45*math.sin(t_global*16) if shot["text"] else 0
    zres=draw_cast(d,"Zippy",zx,ground,p,expr,t_global,look=1,blink=blink,mouth_open=max(0,mouth),scale=scale)
    # props by keyword
    if "pink" in txt or (ep["id"] in ("ZG01","ZG49","ZG50") and shot["beat"] in (1,4,6)):
        hx,hy=zres["hands"].get("r",(zx+150,900)); dumbbell(d,hx,hy,0.85*scale,PINK,math.sin(t_global*4)*18)
        if pres and "hands" in pres and pres["hands"]:
            hx,hy=pres["hands"].get("l",(620,800)); dumbbell(d,hx,hy,0.8*scale,PINK,-math.sin(t_global*4)*18)
    elif re.search(r"dumbbell|weight|lift|bench",txt):
        hx,hy=zres["hands"].get("r",(zx+150,900)); dumbbell(d,hx,hy,0.9*scale,(70,80,100))
    if "barbell" in txt or "bench" in txt: barbell(d,540,ground-330*scale,0.95*scale,3)
    if "kettlebell" in txt: kettlebell(d,880,ground-60,1.0)
    if "sign" in txt: sign(d,540,420,640,170,"WINNER BY\nREFLECTION" if ep["id"]=="ZG01" else "FLEXVILLE!",fs=54)
    if "squeegee" in txt or "clean" in txt:
        limb(d,(820,980),(560,680),14,(120,120,130)); rr(d,[480,640,640,684],10,fill=(80,200,230),outline=BLACK,width=4)
    # VFX
    if lt<0.25 and shot["beat"]==1: burst(d,540,760,150*(1-lt*2))
    if re.search(r"magic|sparkle|portal|glow|transform",txt): burst(d,540,700,110, (170,230,255),12,t_global*2)
    if re.search(r"sweat|hot|tired|strain",txt): sweat(d,zx,ground-760*scale,scale,t_global)
    if re.search(r"love|heart|crush|cute",txt): hearts(d,zx+180,ground-700*scale,scale,t_global)
    if pose=="run": motion_lines(d,zx,ground-420*scale,scale,1)
    if shot.get("tail") and shot["beat"]==6:
        sign(d,540,360,760,190,"SUBSCRIBE!\nNew What If every day",fill=(255,235,150),fs=56)
    caption(d,shot["text"] if shot["text"] else ("Subscribe for a new What If every day!" if shot["beat"]==6 and shot.get("tail") else ""))
    return im

def render(ep_id,guest=None,preview_only=False):
    src=os.path.join(ROOT,"pack/Flexville",ep_id,"script.json")
    ep=json.load(open(src)); target=ep["target_seconds"]
    outdir=os.path.join(ROOT,"output",ep_id); os.makedirs(outdir,exist_ok=True)
    work=os.path.join(ROOT,"work",ep_id); os.makedirs(work,exist_ok=True)
    shots=plan(ep)
    for i,s in enumerate(shots): s["cam"]=i
    # TTS per sentence
    voice=[]; tts_ok=0
    for i,s in enumerate(shots):
        if not s["text"]: continue
        wav=os.path.join(work,f"s{i:02d}.wav")
        if not (os.path.exists(wav) and os.path.getsize(wav)>1000):
            if tts_sentence(s["text"],wav): tts_ok+=1
        else: tts_ok+=1
        if os.path.exists(wav):
            d=wav_dur(wav); voice.append((s,wav,d))
    print(ep_id,"shots",len(shots),"tts",tts_ok,"/",sum(1 for s in shots if s['text']))
    if preview_only:
        # contact sheet 12 frames
        frames=[]
        for k in range(12):
            tg=target*(k+0.5)/12; shot=[s for s in shots if s["start"]<=tg<s["end"]][0]
            im=draw_shot(ep,shot,tg,None,guest); im.thumbnail((270,480)); frames.append(im)
        sheet=Image.new("RGB",(270*4,480*3),(255,255,255))
        for i,f in enumerate(frames): sheet.paste(f,((i%4)*270,(i//4)*480))
        p=os.path.join(ROOT,"qa",f"{ep_id}-contact.png"); sheet.save(p); print(p); return p
    # audio mix
    buf=np.zeros(int(A.SR*target))
    A.place(buf,A.music_bed(target,seed=int(ep_id[2:]),energy=0.8),0)
    # read wavs via wave module (mono/stereo 16-bit assumed; convert with ffmpeg if needed)
    for s,wav,d in voice:
        tmp=os.path.join(work,"_v.wav")
        subprocess.run(["ffmpeg","-v","error","-y","-i",wav,"-ar","48000","-ac","1",tmp],check=True)
        with wave.open(tmp) as w:
            x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
        # fit into shot window: if longer, start earlier within beat; never speed up >1.0
        start=max(0.0,min(s["start"],s["end"]-min(d,s["end"]-s["start"])))
        A.place(buf,x*0.95,start); s["voice_start"]=start; s["voice_dur"]=d
    for s in shots:
        if s.get("sfx"): A.place(buf,A.sfx(s["sfx"]),s["start"]+0.05,0.8)
    A.place(buf,A.sting(),target-4.2,0.7)
    mix=os.path.join(work,"mix.wav"); A.save_wav(mix,buf)
    # loudnorm two-pass
    r=subprocess.run(["ffmpeg","-i",mix,"-af","loudnorm=I=-14:TP=-1:LRA=11:print_format=json","-f","null","-"],
                     capture_output=True,text=True)
    m=re.search(r'\{[^{}]*"input_i"[^{}]*\}',r.stderr,re.S); meas=json.loads(m.group(0)) if m else None
    norm=os.path.join(work,"norm.wav")
    if meas:
        af=(f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
            f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:linear=true")
    else: af="loudnorm=I=-14:TP=-1:LRA=11"
    subprocess.run(["ffmpeg","-v","error","-y","-i",mix,"-af",af,"-ar","48000",norm],check=True)
    # video pipe
    silent=os.path.join(work,"video.mp4")
    proc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30",
        "-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-r","30",silent],
        stdin=subprocess.PIPE)
    nframes=int(target*30); si=0
    for f in range(nframes):
        tg=f/30
        while si<len(shots)-1 and tg>=shots[si]["end"]: si+=1
        im=draw_shot(ep,shots[si],tg,None,guest)
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
    final=os.path.join(outdir,f"{ep_id}.mp4")
    subprocess.run(["ffmpeg","-v","error","-y","-i",silent,"-i",norm,"-map","0:v","-map","1:a","-c:v","copy",
        "-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-t",str(target),"-movflags","+faststart",final],check=True)
    # SRT from voice timings (fallback shot window)
    def ts(x): 
        h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".",",")
    srt=[]; idx=1
    for s in shots:
        if not s["text"]: continue
        a=s.get("voice_start",s["start"]); b=min(target,a+s.get("voice_dur",s["end"]-s["start"]))
        srt.append(f"{idx}\n{ts(a)} --> {ts(b)}\n{s['text']}\n"); idx+=1
    open(os.path.join(outdir,f"{ep_id}.srt"),"w").write("\n".join(srt))
    # thumbnail: hook frame + big text
    shot=shots[1] if len(shots)>1 else shots[0]
    im=draw_shot(ep,shot,shot["start"]+0.6,None,guest); d=ImageDraw.Draw(im,"RGBA")
    words=ep["title"].replace("What If ","").rstrip("?").split()
    lines=["WHAT IF..."," ".join(words[:4]).upper()," ".join(words[4:8]).upper()]
    y=120
    for ln in lines:
        if not ln.strip(): continue
        f=font(92); tw=d.textlength(ln,font=f)
        while tw>980 and f.size>40: f=font(f.size-8); tw=d.textlength(ln,font=f)
        d.text(((1080-tw)/2+5,y+5),ln,font=f,fill=(0,0,0)); d.text(((1080-tw)/2,y),ln,font=f,fill=(255,235,120)); y+=112
    im.save(os.path.join(outdir,f"{ep_id}.jpg"),quality=90)
    # SEO JSON
    seo={"episode":ep_id,"title":ep["title"],"description":
      f"{ep['title']} Zippy and {ep.get('co_star','friends')} turn Flexville upside down in this cartoon comedy!\n\n"
      "Subscribe to Oddstick Gym for a new What If cartoon every day at 8 PM New York time. "
      "Like, comment your guess for the ending, and share with a gym buddy!\n\n#Shorts #Cartoon #GymComedy #WhatIf #Stickman",
      "tags":["what if","stickman cartoon","gym comedy","funny cartoon","zippy","flexville","oddstick gym","cartoon shorts","gym humor","animation"],
      "hashtags":["#Shorts","#Cartoon","#GymComedy","#WhatIf","#Stickman"],
      "pinned_comment":"What would YOU do if this happened at your gym? Comment below and subscribe for a new What If every day! 💪",
      "cta":"Subscribe to Oddstick Gym — new What If every day at 8 PM New York time!",
      "language":"en-US","target_seconds":target,"guest":guest}
    json.dump(seo,open(os.path.join(outdir,f"{ep_id}.json"),"w"),indent=2,ensure_ascii=False)
    print("DONE",final,os.path.getsize(final))
    return final

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--guest"); ap.add_argument("--preview",action="store_true")
    a=ap.parse_args(); render(a.ep,a.guest,a.preview)
