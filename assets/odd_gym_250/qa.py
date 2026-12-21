"""CPU-only asset proof export; never renders or publishes an episode."""
from collections import Counter
from pathlib import Path
import argparse, csv, hashlib, io, json, math, struct, wave
from statistics import mean
from PIL import ImageStat, ImageOps, ImageDraw
from PIL import Image, ImageChops
from . import catalog, render, write_wav, pose, ROOT

def sha(data): return hashlib.sha256(data).hexdigest()
def png(im):
    f=io.BytesIO(); im.save(f,format='PNG'); return f.getvalue()
def dump(p,data): p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def bindings(rows):
    aliases={a.casefold():r['id'] for r in rows for a in r['aliases']}
    names={r['name']:r['id'] for r in rows}
    fx_alias={'bụi':'dust','bóng người':'shadow','bóng tay':'shadow','bóng đổ':'shadow','ánh sáng':'glow','đốm':'glow','chấm sáng':'glow','vùng sáng':'glow','vòng sóng':'wave','sóng':'wave','vùng câm':'freeze','vùng không khí':'air-flow','vũng nước':'splash','vệt sạch':'wipe','xoáy':'swirl','cảnh trượt':'trail','viền':'focus'}
    result=[]
    for line in (ROOT/'film_requirements.tsv').read_text(encoding='utf8').splitlines():
        id,props,fx,sounds=line.split('|')
        ids=set(['OG-CHAR-001','OG-CHAR-002'])
        review=[]; exact=0; total=0
        for raw in props.split(','):
            label=raw.strip().casefold();total+=1
            if label in aliases: ids.add(aliases[label]);exact+=1
            elif label in fx_alias: ids.add(names[fx_alias[label]]);review.append(raw.strip()+' (VFX approximation)')
            else:review.append(raw.strip())
        # FX and audio intent are kept verbatim; no fabricated exact production binding.
        result.append(dict(episode=id,suggested_assets=sorted(ids),prop_mentions=total,exact_aliases=exact,needs_review=review,vfx_intent=fx,sfx_intent=sounds))
    return result

def quality_proxy(a,im,out,technical,changed):
    """Ten explicit criteria. Static image, animation and sound checks differ by kind."""
    k=a['kind'];p=a['params'];id=a['id']
    q={'v2_output_changed':changed,'decode_and_determinism':technical['decode'] and technical['deterministic'],
       'unique_and_valid':technical['distinct_output'] and technical['type_specific']}
    m={}
    if k=='sfx':
        with wave.open(str(out/(id+'.wav')),'rb') as w:
            b=w.readframes(w.getnframes());samples=struct.unpack(f'<{len(b)//2}h',b)
        n=len(samples);peak=max(map(abs,samples));rms=math.sqrt(mean(x*x for x in samples));dc=abs(mean(samples))
        tail=max(map(abs,samples[-max(2,n//30):]));onset=max(map(abs,samples[:max(2,n//100)]))
        dif=max(abs(y-x) for x,y in zip(samples,samples[1:]))
        m={'peak_dbfs':round(20*math.log10(peak/32768),2),'rms_dbfs':round(20*math.log10(rms/32768),2),'dc_ratio':round(dc/peak,5),'tail_ratio':round(tail/peak,5),'max_adjacent_jump_ratio':round(dif/32768,5),'onset_ratio':round(onset/peak,5)}
        q.update({'phone_safe_peak':.16<=peak/32768<=.32,'audible_rms':.006<=rms/32768<=.22,'low_dc':dc/peak<.04,'controlled_ending':tail/peak<.10,'soft_onset':onset/peak<.98,'no_sample_discontinuity':dif/32768<.45,'audio_format':technical['type_specific']})
    else:
        # Measure readable silhouettes at 128px on the pack's neutral scene palette.
        small=im.resize((round(128*im.width/im.height),128),Image.Resampling.LANCZOS)
        lum=small.convert('L')
        if im.mode=='RGBA':
            alpha=small.getchannel('A');mask=alpha.point(lambda x:255 if x>60 else 0)
            stat=ImageStat.Stat(lum,mask)
            covered=mask.histogram()[255]/(small.width*small.height)
            hist=small.getchannel('A').histogram()
            m['soft_edge_pixels']=sum(hist[3:250]);m['thumbnail_coverage']=round(covered,4);m['luma_std']=round(stat.stddev[0],2)
            q.update({'clean_alpha_bounds':technical['safe_bounds'],'small_screen_silhouette':.006<=covered<=.65,'antialiased_edges':m['soft_edge_pixels']>=20,'tonal_detail':stat.stddev[0]>=8})
        else:
            stat=ImageStat.Stat(lum)
            zones=[ImageStat.Stat(lum.crop((0,y,lum.width,y+32))).mean[0] for y in (0,32,64,96)]
            m={'luma_std':round(stat.stddev[0],2),'zone_luma_range':round(max(zones)-min(zones),2),'colors_128':len(small.getcolors(small.width*small.height))}
            q.update({'vertical_frame':im.width*16==im.height*9,'tonal_detail':stat.stddev[0]>=5,'depth_zones':max(zones)-min(zones)>=5,'color_variation':m['colors_128']>=48})
        q['high_resolution']=im.height>=512
        if k in ('motion','vfx'):
            frames=[render(a,t=i/10,size=144) for i in range(1,10)]
            distinct=len({sha(png(f)) for f in frames})
            bounds=[f.getchannel('A').getbbox() for f in frames]
            m['distinct_temporal_samples']=distinct;m['safe_sample_bounds']=sum(bool(b and b[0]>=1 and b[1]>=1 and b[2]<144 and b[3]<144) for b in bounds)
            q['motion_variety']=distinct>=8
            q['temporal_safe_bounds']=m['safe_sample_bounds']==9
        elif k=='character':
            from .polish import character
            a0=character(a,[0,0,0,-30,5,30,5,-22,0,22,0],128)
            a1=character(a,[0,-5,0,-40,-38,40,-38,-22,0,22,0],128)
            q['reaction_pose']=sha(png(a0))!=sha(png(a1))
            q['rig_metadata']=p['head'] in ('round','rounded-square') and bool(p['accent'] and p['skin'])
        elif k=='background':
            q['scene_palette']=len({p['wall'],p['trim'],p['floor']})==3
            q['mobile_preview']=small.height==128 and small.width==72
        else:
            q['transparent_hole_or_margin']=bool(im.getchannel('A').histogram()[0])
            q['semantic_recipe']=bool(p['shape'] and a['aliases'])
    assert len(q)==10,(k,q)
    return {key:bool(value) for key,value in q.items()},m

def run(out, reports):
    out.mkdir(parents=True,exist_ok=True);reports.mkdir(parents=True,exist_ok=True)
    rows=catalog();counts=Counter(r['kind'] for r in rows);idcount=Counter(r['id'] for r in rows)
    expected={'prop':150,'character':2,'background':10,'motion':25,'vfx':20,'sfx':43}
    assert counts==expected
    data=[]; seen=set()
    baseline=json.loads((reports/'v1_hashes.json').read_text()) if (reports/'v1_hashes.json').exists() else json.loads((ROOT.parent.parent/'qa/odd-gym-250/v1_hashes.json').read_text())
    for a in rows:
        k=a['kind'];id=a['id'];p=a['params'];im=render(a,size=512);b=png(im);(out/(id+'.png')).write_bytes(b)
        decoded=Image.open(io.BytesIO(b));decoded.load()
        checks={'unique_id':idcount[id]==1,'metadata':bool(a['name'] and a['source'] and a['license']=='LicenseRef-StudioOriginal'),
                'schema':isinstance(p,dict) and bool(p),'decode':decoded.size==im.size,
                'dimensions':min(im.size)>=144,'deterministic':png(render(a,size=512))==b}
        if im.mode=='RGBA':
            alpha=im.getchannel('A');box=alpha.getbbox()
            checks['visible']=bool(box and alpha.getextrema()[1]>70 and sum(alpha.histogram()[1:])>50)
            checks['safe_bounds']=bool(box and min(box[0],box[1],im.width-box[2],im.height-box[3])>=1)
        else:
            checks['visible']=len(im.getcolors(im.width*im.height))>2
            checks['safe_bounds']=k in ('background','sfx')
        proof_hash=sha(b); details={}; media={id+'.png':proof_hash}
        if k in ('motion','vfx'):
            frames=[]
            for j,t in enumerate((.18,.53,.87)):
                bb=png(render(a,t,size=512));fn=f'{id}-t{j}.png';(out/fn).write_bytes(bb);media[fn]=sha(bb);frames.append(sha(bb))
            checks['type_specific']=len(set(frames))==3 and (k!='motion' or (len(p['tracks'])==5 and p['tracks'][0][1]==p['tracks'][-1][1] and all(len(v)==11 and all(math.isfinite(x) for x in v) for _,v in p['tracks'])))
            proof_hash=sha(''.join(frames).encode())
        elif k=='sfx':
            file=out/(id+'.wav');write_wav(a,file);raw=file.read_bytes();media[file.name]=sha(raw);proof_hash=sha(raw)
            with wave.open(str(file),'rb') as w:
                pcm=w.readframes(w.getnframes());samples=struct.unpack(f'<{len(pcm)//2}h',pcm)
                peak=max(abs(s) for s in samples)/32768
                checks['type_specific']=w.getnchannels()==1 and w.getsampwidth()==2 and w.getframerate()==48000 and abs(len(samples)/48000-p['duration'])<.0001 and .005<peak<.5 and samples[0]==samples[-1]==0
                details={'peak_dbfs':round(20*math.log10(peak),2),'duration_s':len(samples)/48000}
        elif k=='prop':checks['type_specific']=bool(p['shape'] and p['slug'] and a['aliases'] and isinstance(p['variant'],int))
        elif k=='background':checks['type_specific']=im.width*16==im.height*9 and len({p['wall'],p['trim'],p['floor']})==3
        else:checks['type_specific']=p['height']>0 and p['head'] in ('round','rounded-square')
        checks['distinct_output']=proof_hash not in seen;seen.add(proof_hash)
        score=sum(bool(v) for v in checks.values())
        # A separate measurable usability proxy; NOT a human/aesthetic rating.
        v1_changed=sha(png(render(a,size=256)))!=baseline[id]
        quality, metrics=quality_proxy(a,im,out,checks,v1_changed)
        qscore=sum(quality.values())
        data.append({'id':id,'kind':k,'name':a['name'],'technical_score_10':score,'status':'PASS' if score==10 and qscore>=7 else 'FAIL','quality_proxy_score_10':qscore,'quality_checks':quality,'quality_metrics':metrics,'human_visual_score':'UNSCORED','checks':checks,'sha256':media,**details})
    with (reports/'ASSET_QA.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['Asset ID','Kind','Name','Technical score /10','Quality proxy /10','Status','Human visual score','Failed checks','Quality proxy gaps','Proof SHA256'])
        for r in data:w.writerow([r['id'],r['kind'],r['name'],r['technical_score_10'],r['quality_proxy_score_10'],r['status'],r['human_visual_score'],','.join(k for k,v in r['checks'].items() if not v),','.join(k for k,v in r['quality_checks'].items() if not v),next(iter(r['sha256'].values()))])
    dump(reports/'proofs.json',data)
    bs=bindings(rows)
    dump(reports/'episode_bindings.json',bs)
    summary={'total':len(rows),'counts':dict(counts),'pass':sum(r['status']=='PASS' for r in data),'fail':sum(r['status']=='FAIL' for r in data),'minimum_technical_score':min(r['technical_score_10'] for r in data),'minimum_quality_proxy_score':min(r['quality_proxy_score_10'] for r in data),'quality_proxy_at_least_7':sum(r['quality_proxy_score_10']>=7 for r in data),'quality_proxy_histogram':dict(Counter(r['quality_proxy_score_10'] for r in data)),'human_visual_score':'UNSCORED','episode_rows':len(bs),'exact_prop_alias_mentions':sum(b['exact_aliases'] for b in bs),'total_prop_mentions':sum(b['prop_mentions'] for b in bs),'episodes_with_prop_review':sum(bool(b['needs_review']) for b in bs),'note':'V2 measurable quality proxy is not human aesthetic QA; no episode integration, semantic listening or final video rendering.'}
    dump(reports/'summary.json',summary);dump(ROOT/'catalog.json',rows)
    print(json.dumps(summary,ensure_ascii=False))
    for r in data:
        if r['status']=='FAIL':print(r['id'],[k for k,v in r['checks'].items() if not v],[k for k,v in r['quality_checks'].items() if not v])
    return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path('out/odd-gym-assets-250'));p.add_argument('--reports',type=Path,default=Path('qa/odd-gym-250'));a=p.parse_args()
    raise SystemExit(1 if run(a.out,a.reports)['fail'] else 0)
