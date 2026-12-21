from __future__ import annotations
import argparse, concurrent.futures, hashlib, json, math, os, re, resource, shutil, struct, subprocess, tempfile, time, wave
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PILOTS={'MT01','KB01','MMA01'}
CUES={'tap':(155,74,.16,.24),'whoosh':(580,135,.22,.18),'bell':(880,760,.32,.16)}
W,H=1080,1920
FPS=30

def load():
    rows=json.loads((ROOT/'scripts/episodes.json').read_text())
    index={}
    for row in rows:
        code=row['id']
        if not re.fullmatch(r'[A-Z]{2,4}[0-9]{2}',code) or code in index:
            raise ValueError(f'Invalid or duplicate episode ID: {code}')
        cursor=0
        if not 35<=row['duration']<=55 or not row['shots'] or row['shots'][0]['action']=='idle':
            raise ValueError(f'{code}: invalid duration or idle opening')
        for shot in row['shots']:
            if shot['start']!=cursor or shot['end']<=cursor: raise ValueError(f'{code}: broken timeline')
            if shot['action'] not in {'idle','bounce','step','reach','kick','duck','hop','turn','guard','celebrate'}: raise ValueError(f'{code}: unknown action')
            cursor=shot['end']
        if cursor!=row['duration']: raise ValueError(f'{code}: incomplete timeline')
        index[code]=row
    return index

def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def fingerprint(row):
    h=hashlib.sha256(json.dumps([row,W,H,FPS],sort_keys=True).encode())
    for sub in ('engine','assets','animations','pipeline'):
        for p in sorted((ROOT/sub).rglob('*')):
            if p.is_file() and p.suffix in {'.py','.json'}:
                h.update(str(p.relative_to(ROOT)).encode()+bytes.fromhex(digest(p)))
    h.update(subprocess.check_output(['ffmpeg','-version']).splitlines()[0])
    return h.hexdigest()

def audio(path, row):
    from engine.rig import action_cue_time
    from engine.cinema import score_pattern
    from engine.scene import resolve
    from assets.library import synthesize
    sr=48000
    n=round(row['duration']*sr)
    effects=[]
    for index,shot in enumerate(row['shots']):
        cue=CUES.get(shot['sound'])
        if shot['sound']!='none':
            cue=cue or CUES['tap']
            crest=action_cue_time(shot)
            asset=resolve(row,index)['sound_id']
            pcm=synthesize(asset,sr) if asset else []
            center=len(pcm)/(2*sr) if pcm else cue[2]/2
            start=round((shot['start']+max(0,crest-center))*sr)
            effects.append((start,cue,pcm))
    samples=bytearray(n*2)
    bpm, theme, shift=score_pattern(row['id'])
    beat=60/bpm
    chordlen=beat*2
    bases=tuple(110*2**((x+shift)/12) for x in theme)
    melody=tuple(220*2**((x+shift)/12) for x in theme[::-1])
    for i in range(n):
        t=i/sr
        if t<.18: fade=t/.18
        else: fade=min(1,(n-i)/sr/.55)
        slot=int(t/chordlen); hold=t%chordlen
        phrase=t%(beat/2)
        bass=bases[slot%len(bases)]
        top=melody[int(t/(beat/2))%len(melody)]
        swell=min(1,hold/.085,(chordlen-hold)/.14)
        s=.039*swell*(math.sin(2*math.pi*bass*hold)+.31*math.sin(2*math.pi*bass*2*hold))
        s+=.050*math.sin(2*math.pi*top*phrase)*math.exp(-9*phrase)*min(1,phrase/.026)
        pulse=t%beat
        s+=.069*math.sin(2*math.pi*62*pulse)*math.exp(-26*pulse)
        for start,(f0,f1,d,g),pcm in effects:
            if pcm and start<=i<start+len(pcm):
                s=s*.72+pcm[i-start]*1.03
            elif not pcm and start<=i<start+round(d*sr):
                q=(i-start)/sr
                s=s*.72+g*math.sin(2*math.pi*(f0*q+(f1-f0)*q*q/(2*d)))*math.sin(math.pi*q/d)**1.4
        struct.pack_into('<h',samples,i*2,round(max(-.9,min(.9,s*fade))*32767))
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,sr,n,'NONE','not compressed'))
        f.writeframes(samples)

def probe(path,duration):
    x=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))
    video=next(s for s in x['streams'] if s['codec_type']=='video')
    a=[s for s in x['streams'] if s['codec_type']=='audio']
    obs=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-vn','-af','volumedetect,ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True).stderr
    peaks=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',obs)
    db=float(peaks[-1]) if peaks else None
    lufs=re.findall(r'I:\s+(-?[\d.]+) LUFS',obs)
    checks=dict(size_9x16=(video['width'],video['height'])==(W,H), fps=video['avg_frame_rate']==f'{FPS}/1',
        duration=abs(float(video['duration'])-duration)<=.08, audio=len(a)==1 and a[0]['codec_name']=='aac',
        true_peak=db is not None and db<=-1 and db>-30,
        loudness=bool(lufs) and -16.3<=float(lufs[-1])<=-13.7, decoded=True)
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-f','null','-'],check=True)
    return dict(status='TECHNICAL_PASS' if all(checks.values()) else 'TECHNICAL_FAIL',
        visual_review='PENDING', bytes=path.stat().st_size, checks=checks, width=video['width'],height=video['height'],
        fps=video['avg_frame_rate'], duration=float(video['duration']), peak_db=db,
        integrated_lufs=float(lufs[-1]) if lufs else None, sha256=digest(path))

def encode(row,dest,audiofile,width=W,height=H,fps=FPS,scale=False,seconds=None):
    from engine.render import frames
    import itertools
    vf=['-vf',f'scale={W}:{H}:flags=lanczos'] if scale else []
    command=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
       '-s',f'{width}x{height}','-r',str(fps),'-i','pipe:0','-i',str(audiofile),
       *vf,'-c:v','libx264','-preset','veryfast','-threads','2','-crf','19','-pix_fmt','yuv420p',
       '-af','loudnorm=I=-15:TP=-2:LRA=7','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart','-shortest',str(dest)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as p:
        try:
            for f in itertools.islice(frames(row,width,height,fps),round((seconds or row['duration'])*fps)):
                p.stdin.write(f)
        except BaseException:
            p.kill()
            raise
        finally: p.stdin.close()
        if p.wait(): raise RuntimeError(f'FFmpeg exited {p.returncode}')

def render(code,out):
    row=load()[code]
    out.mkdir(parents=True,exist_ok=True)
    target=out/f'{code}.mp4'
    receipt=out/f'{code}.qa.json'
    key=fingerprint(row)
    if target.is_file() and receipt.is_file():
        try:
            old=json.loads(receipt.read_text())
            if old['fingerprint']==key and old['sha256']==digest(target) and old['status']=='TECHNICAL_PASS':
                print(f'{code} verified checkpoint, skipped',flush=True)
                return
        except (ValueError,KeyError): pass
    t=time.monotonic()
    with tempfile.TemporaryDirectory(prefix=f'.{code}-',dir=out) as temp:
        temp=Path(temp)
        audio(temp/'mix.wav',row)
        encode(row,temp/'cut.mp4',temp/'mix.wav')
        report=probe(temp/'cut.mp4',row['duration'])
        from engine.scene import resolve
        refs=[{field:definition['id'] for field,definition in resolve(row,i).items() if definition} for i in range(len(row['shots']))]
        report.update(asset_refs=refs,id=code,fingerprint=key,wall_seconds=round(time.monotonic()-t,2))
        (temp/'qa.json').write_text(json.dumps(report,indent=2)+'\n')
        if report['status']!='TECHNICAL_PASS':
            shutil.copy2(temp/'qa.json',out/f'{code}.failed.json')
            raise RuntimeError(f'{code} failed technical QA')
        os.replace(temp/'cut.mp4',target)
        os.replace(temp/'qa.json',receipt)
    print(code,report,flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['render','batch','qa','bench','validate'])
    p.add_argument('ids',nargs='*')
    p.add_argument('--out',type=Path,default=ROOT/'out')
    p.add_argument('--jobs',type=int,choices=(1,2),default=1)
    a=p.parse_args()
    index=load()
    if a.command=='validate':
        print(f'{len(index)} validated timelines')
        return
    codes=a.ids or sorted(PILOTS)
    if len(codes)!=len(set(codes)) or not set(codes)<=set(index): p.error('Unknown or repeated IDs')
    if a.command in {'render','batch','bench'} and not set(codes)<=PILOTS:
        p.error('Production hold: only three pilots may be rendered before owner approval')
    if a.command=='qa':
        for code in codes: print(json.dumps(probe(a.out/f'{code}.mp4',index[code]['duration']),indent=2))
    elif a.command=='bench':
        code=codes[0]; row=index[code]
        with tempfile.TemporaryDirectory() as d:
            d=Path(d); audio(d/'mix.wav',row)
            for w,h,f,sc in ((540,960,30,True),(1080,1920,30,False),(1080,1920,60,False)):
                t=time.monotonic()
                encode(row,d/'bench.mp4',d/'mix.wav',w,h,f,sc,3)
                print(json.dumps(dict(source=f'{w}x{h}',fps=f,wall_seconds=round(time.monotonic()-t,3),
                   output_bytes=(d/'bench.mp4').stat().st_size, max_rss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)),flush=True)
    else:
        if a.command=='render' and len(codes)!=1: p.error('render expects one ID')
        with concurrent.futures.ProcessPoolExecutor(max_workers=a.jobs) as ex:
            list(ex.map(render,codes,[a.out]*len(codes)))

if __name__=='__main__': main()
