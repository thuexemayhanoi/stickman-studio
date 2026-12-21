"""Render per-ID V2 proof cards and 25-asset contact sheets using the CPU."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from math import sin, tau
from pathlib import Path
from struct import pack
import wave

from PIL import Image, ImageDraw, ImageFont, ImageOps
from assets.library import MOTION, load_catalog, sample_motion, synthesize
from assets.presentation import blend, decorate_stage, draw_head, draw_prop, draw_vfx
from engine.rig import pose

ROOT=Path(__file__).resolve().parents[1]
CW,CH=300,214
BATCH_SIZE=25
WELL=(21,29,53)
PAPER=(228,235,255)
KIND_ORDER=("character","basic_motion","sport_motion","combo","background","camera","vfx","sfx","prop")
FIELD_USAGE={
    "character":"accented silhouette, head shape and identity mark",
    "basic_motion":"extra anticipation and recovery in executable track",
    "sport_motion":"staged anticipation and recovery in executable track",
    "combo":"recompiled upgraded source poses and clip weights",
    "background":"art-directed architectural accents and depth details",
    "camera":"framing/zoom, follow and settle curve",
    "vfx":"graded core, tapered silhouette and rim silhouette",
    "sfx":"attack and decay, body and transient overtone",
    "prop":"shape-specific contour, staged material and trim",
}
DEFAULT_OUT=ROOT/"out/asset-review"
DEFAULT_CSV=ROOT/"qa/ASSET_UPGRADES.csv"
DEFAULT_MANIFEST=ROOT/"qa/asset_proofs.json"


def short_digest(data):
    return hashlib.sha256(data).hexdigest()


def font(size):
    try:
        return ImageFont.truetype("DejaVuSans.ttf",size)
    except OSError:
        return ImageFont.load_default(size=size)


def rgba_plate(w,h,top,bottom):
    im=Image.new("RGB",(w,h))
    d=ImageDraw.Draw(im)
    for y in range(h):
        d.line((0,y,w,y),fill=blend(top,bottom,y/max(1,h-1)))
    return im


def background_preview(p,w,h):
    im=rgba_plate(w,h,p["top"],p["bottom"])
    floor=round(.77*h)
    d=ImageDraw.Draw(im)
    d.polygon([(0,floor-11),(w,floor-11),(w,h),(0,h)],fill=p["ground"])
    decorate_stage(im,p,floor)
    for i in range(-3,8):
        x=i*w*.19
        d.line((x,h,w*.5+(x-w*.5)*.75,floor),fill=blend(p["ground"],p["accent"],.21))
    d.line((0,floor,w,floor),fill=blend(p["ground"],p["accent"],.45),width=2)
    return im


def figure(d,b,c,back,a,params,side):
    h,n,head=b["hip"],b["neck"],b["head"]
    dark=blend(back,c,.68)
    for o,pair in ((n,b["arms"][1]),(h,b["knees"][1])):
        d.line((o,*pair),fill=dark,width=5,joint="curve")
    d.line((h,n),fill=c,width=8)
    for o,pair in ((n,b["arms"][0]),(h,b["knees"][0])):
        d.line((o,*pair),fill=c,width=5,joint="curve")
        j=pair[0]
        d.ellipse((j[0]-2,j[1]-2,j[0]+2,j[1]+2),fill=a)
    draw_head(d,head,12,c,back,a,side,params)


def motion_body(d, x, y, asset, phase, scale=.25, char=None, facing=1):
    p=asset["params"] if asset else {}
    action=p.get("action","idle")
    k=sample_motion(asset,phase) if asset else {}
    # Production articulated rig, sampled as storyboard poses rather than final lengths.
    b=pose(0,0,facing,action,phase,amount=.88 if asset else .50,keyframe=k)
    def t(q):
        return (x+scale*q[0],y+scale*q[1])
    b={a:t(b[a]) if a in ("hip","neck","head") else
       [(t(j),t(e)) for j,e in b[a]] for a in ("hip","neck","head","arms","knees")}
    ch=char or dict(color="#FFBD70",accent="#FFF5C9",head="round",marker="band")
    figure(d,b,ch["color"],WELL,ch["accent"],ch,facing)
    return b


def asset_art(asset, lib):
    k,p=asset["kind"],asset["params"]
    im=Image.new("RGB",(CW,CH-41),WELL)
    d=ImageDraw.Draw(im)
    floor=143
    d.line((22,floor,CW-22,floor),fill=(62,75,107),width=1)
    metrics={}
    audio=None
    if k=="character":
        pose_def=lib["BASIC-07"]
        motion_body(d,111,floor,pose_def,.24,scale=.30*p["scale"],char=p)
        draw_head(d,(217,67),31,p["color"],WELL,p["accent"],-1,p)
        d.rounded_rectangle((189,112,245,125),radius=3,fill=p["color"])
        d.rounded_rectangle((189,132,245,140),radius=3,fill=p["accent"])
    elif k in MOTION:
        for phase,x in zip((.16,.43,.71),(58,150,242)):
            motion_body(d,x,floor,asset,phase)
            d.text((x,155),f"{phase:.0%}",font=font(10),fill=PAPER,anchor="mm")
        sampled=[sample_motion(asset,t/32) for t in range(33)]
        metrics.update(keyframes=len(p["tracks"]), samples=len(sampled), finite=all(abs(v)<1000 for row in sampled for v in row.values()))
    elif k=="background":
        im=background_preview(p,*im.size)
    elif k=="camera":
        plate=background_preview(lib["BG-02"]["params"],340,220)
        dp=ImageDraw.Draw(plate)
        motion_body(dp,126,165,lib["BASIC-11"],.43,scale=.275)
        motion_body(dp,231,165,lib["BASIC-24"],.6,scale=.275,
                    char=lib["CHAR-02"]["params"],facing=-1)
        for j,t in enumerate((.18,.57,.89)):
            a=sin(t*3.14159)**2
            z=1+(p["zoom"]-1)*a+p.get("drift",0)*t
            dx=p["pan_x"]*180*a
            dy=p["pan_y"]*150*a
            rotated=plate.rotate(p.get("angle_deg",0)*a,resample=Image.Resampling.BICUBIC)
            crop=(round(170-145/z+dx),round(110-91/z+dy),round(170+145/z+dx),round(110+91/z+dy))
            view=ImageOps.contain(rotated.crop(crop),(92,127))
            im.paste(view,(6+98*j,69-view.height//2))
            d.rounded_rectangle((7+98*j,127,93+98*j,136),radius=3,outline=(81,102,143))
            d.line((7+98*j,131,7+98*j+round(86*t),131),fill="#A2C9FF",width=2)
        metrics.update(zoom=p["zoom"],mode=p["mode"],pan=[p["pan_x"],p["pan_y"]])
    elif k=="prop":
        aspect=min(2.4,p["width"]/p["height"])
        width=min(182,max(23,108*aspect))
        height=min(105,width*p["height"]/p["width"])
        draw_prop(d,(150-width/2,floor-height,150+width/2,floor),WELL,p)
    elif k=="vfx":
        for phase,cx in zip((.24,.48,.74),(62,150,238)):
            draw_vfx(d,(cx,85),phase,p["color"],1,p,.62)
            d.text((cx,144),f"{phase:.0%}",font=font(10),fill=PAPER,anchor="mm")
        metrics.update(layers=3)
    elif k=="sfx":
        audio=synthesize(asset,16000)
        peak=max(map(abs,audio))
        mids=range(19,CW-19)
        for x in mids:
            lo=(x-19)*len(audio)//len(mids)
            hi=max(lo+1,(x-18)*len(audio)//len(mids))
            rows=audio[lo:hi]
            a,b=max(rows)/peak,min(rows)/peak
            amp=54
            frac=x/CW
            d.line((x,87-round(a*amp),x,87-round(b*amp)),fill=blend("#FFB352","#6AE4FF",frac))
        d.text((25,144),f"{p['wave']}  •  {p['duration']*1000:.0f} ms  •  16 kHz WAV",font=font(12),fill=PAPER)
        metrics.update(samples=len(audio),sample_rate=16000,peak=round(peak,6))
    return im,audio,metrics


def card(row, lib):
    im=Image.new("RGB",(CW,CH),(14,21,40))
    art,audio,metrics=asset_art(row,lib)
    im.paste(art,(0,0))
    d=ImageDraw.Draw(im)
    d.text((10,CH-34),f"{row['id']}  ·  {row['kind'].replace('_',' ').upper()}",font=font(11),fill="#9CB0D7")
    name=row["name"]
    current=font(16 if len(name)<31 else 12)
    d.text((10,CH-17),name,font=current,fill=PAPER,anchor="lm")
    return im,audio,metrics


def write_wav(path, samples):
    raw=b"".join(pack("<h",max(-32768,min(32767,round(v*32767)))) for v in samples)
    with wave.open(str(path),"wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(16000)
        f.writeframes(raw)


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,default=DEFAULT_OUT)
    ap.add_argument("--batch",type=int,help="1-based group index; omit to render all and write the ledgers")
    ap.add_argument("--manifest",type=Path,default=DEFAULT_MANIFEST)
    ap.add_argument("--csv",type=Path,default=DEFAULT_CSV)
    args=ap.parse_args(argv)
    lib=load_catalog()
    assets=sorted(lib.values(),key=lambda a:(KIND_ORDER.index(a["kind"]),a["id"]))
    groups=[assets[i:i+BATCH_SIZE] for i in range(0,len(assets),BATCH_SIZE)]
    if args.batch is not None and not 1<=args.batch<=len(groups):
        ap.error(f"--batch must be 1..{len(groups)}")
    output=args.output.resolve()
    output.mkdir(parents=True,exist_ok=True)
    manifest=[]
    rows=[]
    for group_no,group in enumerate(groups,1):
        if args.batch is not None and group_no!=args.batch:
            continue
        dest=output/f"batch-{group_no:02}"
        dest.mkdir(parents=True,exist_ok=True)
        nrows=(len(group)+4)//5
        sheet=Image.new("RGB",(5*(CW+6)+6,52+nrows*(CH+7)+7),(12,20,37))
        sd=ImageDraw.Draw(sheet)
        sd.text((14,16),f"STICKMAN STUDIO • ASSET REVIEW {group_no:02}/{len(groups):02} • {len(group)} DEFINITIONS",
                font=font(17),fill=PAPER)
        for i,row in enumerate(group):
            im,audio,metrics=card(row,lib)
            image=dest/f"{row['id']}.png"
            im.save(image)
            with Image.open(image) as check:
                check.verify()
            if im.getextrema()==((0,0),(0,0),(0,0)):
                raise ValueError(f"blank sample: {row['id']}")
            if audio is not None:
                wav=image.with_suffix(".wav")
                if not 0<max(map(abs,audio))<.25:
                    raise ValueError(f"invalid SFX peak: {row['id']}")
                write_wav(wav,audio)
                with wave.open(str(wav),"rb") as f:
                    if f.getnframes()!=len(audio) or f.getframerate()!=16000:
                        raise ValueError(f"invalid WAV sample count: {row['id']}")
                metrics.update(wav=str(wav.relative_to(output)),wavsha=short_digest(wav.read_bytes()))
            sheet.paste(im,(6+(i%5)*(CW+6),52+(i//5)*(CH+7)))
            preview=str(image.relative_to(output))
            change=FIELD_USAGE[row["kind"]]
            manifest.append(dict(id=row["id"],revision=row["revision"],png=preview,
                                 pngsha=short_digest(image.read_bytes()),metrics=metrics))
            rows.append(dict(asset_id=row["id"],kind=row["kind"],name=row["name"],version=2,batch=group_no,
                             upgrade=change,preview=preview,technical_status="VERIFIED_ASSET_PROOF",
                             visual_score="",human_review="UNSCORED",commercial_release="NOT_REVIEWED"))
        sheet.save(dest/"contact-sheet.png")
        print(f"batch {group_no:02}: {len(group)} previews → {dest/'contact-sheet.png'}",flush=True)
    if args.batch is None:
        args.manifest.parent.mkdir(parents=True,exist_ok=True)
        evidence={"schema":1,"purpose":"individual asset proof, not episode QA or human review",
                  "verified":len(manifest),"results":manifest}
        args.manifest.write_text(json.dumps(evidence,separators=(",",":"),ensure_ascii=False)+"\n")
        args.csv.parent.mkdir(parents=True,exist_ok=True)
        with args.csv.open("w",encoding="utf-8",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return 0


if __name__=="__main__":
    raise SystemExit(main())
