"""Run the ten v1 check categories and v2 checks against local PNG/WAV previews."""
import argparse
from collections import Counter
import csv
import io
import json
import math
from pathlib import Path
import platform
import struct
import unicodedata
import wave
import zlib

from PIL import Image, ImageDraw, __version__ as pillow_version
from assets.odd_gym_250 import catalog as base_catalog
from assets.odd_gym_250.qa import dump, png, sha

from . import art, audio, catalog, layers, motion, pose, render, write_wav

ROOT = Path(__file__).resolve().parents[2]
COUNTS = {'character':20,'background':10,'prop':28,'motion':14,'vfx':3,'sfx':38}


def cycle_closes(asset):
    return pose(asset,0) == pose(asset,1) and render(asset,0).tobytes() == render(asset,1).tobytes()


def contact_locked(asset):
    last = None
    for frame in range(121):
        t = frame / 120
        channels = pose(asset,t)
        current = motion.foot_contact(asset,t)
        world = [channels[j]+motion.stride_distance(asset,t) for j in (7,9)]
        if last:
            previous, previous_world = last
            if any(abs(x-y) > 1e-8 for a,b,x,y in zip(previous,current,previous_world,world)
                   if a and b):
                return False
        last = current, world
    return True


def layer_check(asset, preview, parts):
    if tuple(parts) != art.LAYERS or set(asset['params']['layers']) != set(parts):
        return False
    for name, image in parts.items():
        alpha = image.getchannel('A')
        if image.size != preview.size or not alpha.getbbox() or (
                name != 'back' and alpha.getextrema()[0] != 0):
            return False
    return True


def save_preview(out, name, image, hashes):
    raw = png(image)
    (out/name).write_bytes(raw)
    hashes[name] = sha(raw)
    return raw


def check(asset,out,id_count,seen):
    name, kind, p = (asset[k] for k in ('id','kind','params'))
    files = {}
    image = render(asset)
    raw = save_preview(out,name+'.png',image,files)
    with Image.open(io.BytesIO(raw)) as decoded:
        decoded.load()
        decode = decoded.size == image.size and decoded.tobytes() == image.tobytes()
    box = image.getbbox()
    visible = len(image.getcolors(image.width*image.height))>2
    if image.mode == 'RGBA':
        alpha = image.getchannel('A')
        box = alpha.getbbox()
        visible = bool(box and alpha.getextrema()[1]>100 and sum(alpha.histogram()[1:])>50)
    safe = kind in ('background','sfx') or bool(box and min(
        box[0],box[1],image.width-box[2],image.height-box[3])>=1)
    checks = {'unique_id':id_count[name]==1,'metadata':bool(asset['name'] and asset['source']
              and asset['license']=='LicenseRef-StudioOriginal'),
              'schema':bool(isinstance(p,dict) and p),'decode':decode,
              'dimensions':min(image.size)>=144,'deterministic':png(render(asset))==raw,
              'visible':visible,'safe_bounds':safe}
    proof = sha(raw)
    extra, details = {}, {}
    if kind in ('motion','vfx'):
        frames = []
        for j,t in enumerate((.18,.53,.87)):
            frames.append(sha(save_preview(out,f'{name}-t{j}.png',render(asset,t),files)))
        checks['type_specific'] = len(set(frames))==3
        proof = sha(''.join(frames).encode())
        if kind == 'motion':
            samples = [pose(asset,i/30) for i in range(31)]
            checks['type_specific'] &= all(len(ch)==11 and all(map(math.isfinite,ch)) for ch in samples)
            extra.update(cycle_closure=cycle_closes(asset), planted_feet=contact_locked(asset))
    elif kind == 'sfx':
        path = out/(name+'.wav')
        write_wav(asset,path)
        proof = files[path.name] = sha(path.read_bytes())
        with wave.open(str(path),'rb') as wav:
            data = wav.readframes(wav.getnframes())
            pcm = struct.unpack(f'<{len(data)//2}h',data)
            peak = max(map(abs,pcm))/32768
            checks['type_specific'] = wav.getnchannels()==1 and wav.getsampwidth()==2 and (
                wav.getframerate()==audio.SAMPLE_RATE and len(p['layers'])>=2 and
                len(pcm)==round(p['duration']*audio.SAMPLE_RATE) and .005<peak<=audio.PEAK_LIMIT)
        details = {'peak_dbfs':round(20*math.log10(peak),2), 'duration_s':len(pcm)/audio.SAMPLE_RATE}
        if p['loop']:
            extra['loop_seam'] = audio.loop_seam(pcm)
        else:
            checks['type_specific'] &= pcm[0]==pcm[-1]==0
    elif kind == 'background':
        parts = layers(asset)
        checks['type_specific'] = image.width*16==image.height*9 and len(set(
            p[k] for k in ('wall','floor','trim')))==3
        extra['layer_completeness'] = layer_check(asset,image,parts)
        for layer, value in parts.items():
            save_preview(out,f'{name}-{layer}.png',value,files)
    elif kind == 'character':
        checks['type_specific'] = p['rig'] in ('A','B') and p['view'] in (
            'front','side','back') and p['expression'] in art.EXPRESSIONS
    else:
        checks['type_specific'] = bool(p['shape'] and isinstance(p['variant'],int))
    checks['distinct_output'] = proof not in seen
    seen.add(proof)
    return dict(id=name,kind=kind,name=asset['name'],checks=checks,additional_checks=extra,
                status='PASS' if all(checks.values()) and all(extra.values()) else 'FAIL',
                technical_score_10=sum(checks.values()),human_visual_score='UNSCORED',
                sha256=files,**details)


def contact_sheet(rows,out):
    columns=8
    width,height=174,160
    im=Image.new('RGB',(columns*width,((len(rows)+columns-1)//columns)*height),'#efe8dc')
    d=ImageDraw.Draw(im)
    for nr,row in enumerate(rows):
        x,y=(nr%columns)*width,(nr//columns)*height
        name=row['id']
        d.rounded_rectangle((x+4,y+4,x+width-5,y+height-4),8,fill='#fff9ef')
        with Image.open(out/(name+'.png')) as preview:
            patch=preview.convert('RGBA')
        patch.thumbnail((width-18,111),Image.Resampling.LANCZOS)
        dest=(x+(width-patch.width)//2,y+8)
        im.paste(patch,dest,patch)
        d.text((x+11,y+121),name,fill='#302b38')
        label = unicodedata.normalize('NFKD',row['name'].replace('đ','d').replace('Đ','D'))
        label = label.encode('ascii','ignore').decode()
        d.text((x+11,y+136),label[:28],fill='#574d4f')
    im.save(out/'contact-sheet.png')


def run(out,reports):
    out.mkdir(parents=True,exist_ok=True)
    reports.mkdir(parents=True,exist_ok=True)
    rows = catalog()
    counts = Counter(a['kind'] for a in rows)
    if counts != COUNTS:
        raise ValueError(f'Unexpected asset totals: {counts}')
    id_count = Counter(a['id'] for a in [*base_catalog(),*rows])
    seen = set()
    records = [check(a,out,id_count,seen) for a in rows]
    contact_sheet(records,out)
    dump(reports/'proofs.json',records)
    with (reports/'ASSET_QA.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['Asset ID','Kind','Name','Technical score /10','Status','Human visual score',
                         'Failed checks','Preview SHA256'])
        for r in records:
            failed = [k for k,v in {**r['checks'],**r['additional_checks']}.items() if not v]
            writer.writerow([r[k] for k in ('id','kind','name','technical_score_10','status',
                             'human_visual_score')]+[','.join(failed),r['sha256'][r['id']+'.png']])
    fail = sum(r['status']=='FAIL' for r in records)
    result = dict(total=len(rows),counts=dict(counts),**{'pass':len(rows)-fail,'fail':fail},
                  minimum_technical_score=min(r['technical_score_10'] for r in records),
                  human_visual_score='UNSCORED', extra_checks=dict(Counter(
                      key for r in records for key in r['additional_checks'])),
                  runtime=dict(python=platform.python_version(),pillow=pillow_version,
                               zlib=zlib.ZLIB_RUNTIME_VERSION,zlib_build=zlib.ZLIB_VERSION),
                  note='Compare preview SHA-256 only in the same runtime.')
    dump(reports/'summary.json',result)
    print(json.dumps(result,ensure_ascii=False))
    for r in records:
        if r['status']=='FAIL':
            print(r['id'],[k for k,v in {**r['checks'],**r['additional_checks']}.items() if not v])
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT/'out/odd-gym-assets-v2')
    parser.add_argument('--reports', type=Path, default=ROOT/'qa/odd-gym-v2')
    parser.add_argument('--write-catalog',action='store_true')
    args=parser.parse_args()
    result=run(args.out,args.reports)
    if args.write_catalog and not result['fail']:
        dump(Path(__file__).with_name('catalog.json'),catalog())
    raise SystemExit(bool(result['fail']))
