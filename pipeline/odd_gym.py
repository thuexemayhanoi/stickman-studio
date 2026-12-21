"""12-slot CPU-only original comedy slate. No existing sports pipeline changes."""
import argparse,csv, hashlib,json,math,os,re,struct,subprocess,tempfile,wave
from pathlib import Path
from engine.odd_gym import frame,frames,expanded
ROOT=Path(__file__).resolve().parents[1]
STORIES=ROOT/'scripts/odd_gym'; PILOT='01-bell'
IDS={'01-bell','02-sandbag','03-mat','04-shadow','05-gravity','06-rewind','07-echo','08-tape','09-umbrella','10-chair','11-wave','12-pause'}
POSES={'rest','point','think','reach','up','wave','sit','hop','walk','duck','clap','freeze','carry','pull','shrug'}
SR=48000
CUES={'ring':(765,635,.38,.28),'tap':(260,140,.10,.19),'thud':(106,50,.16,.27),'whoosh':(580,110,.24,.16),'clack':(380,155,.09,.26),'boing':(295,96,.29,.21),'silence':None}

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def load(code):
    if code not in IDS:raise ValueError(f'Not an authorized gym trial: {code}')
    ep=json.loads((STORIES/f'{code}.json').read_text())
    if ep['id']!=code:raise ValueError(f'Wrong identity for {code}')
    if not 15<=ep['duration']<=35 or not 0<ep['cover_at']<ep['duration']:raise ValueError('Bad duration or cover')
    beats=expanded(ep)
    if beats[0]['t']!=0 or len(beats)<5 or not any(0<q['t']<=2 for q in beats) or beats[-1]['t']>ep['duration']:raise ValueError('Bad hook, beat count or boundary')
    if any(a['t']>=b['t'] for a,b in zip(beats,beats[1:])):raise ValueError('Non-increasing timeline')
    for b in beats:
        if len(b['actors'])!=2 or any(len(a)!=4 or a[1] not in {-1,1} or a[2] not in POSES for a in b['actors']):raise ValueError(f'Invalid actor at {b["t"]}')
        for v in b.get('props',{}).values():
            if len(v)!=6 or not all(math.isfinite(p) for p in v[1:]) or not 0<=v[5]<=1:raise ValueError(f'Invalid prop at {b["t"]}')
        if b.get('sfx') and b['sfx'] not in CUES:raise ValueError(f'Bad sound at {b["t"]}')
        if code==PILOT and b.get('fx') and b['fx'][0]=='ring' and [a[1] for a in b['actors']]!=[-1,1]:
            raise ValueError('Bell rule cannot ring when a performer faces it')
    return ep

def fingerprint(ep):
    h=hashlib.sha256(json.dumps(ep,sort_keys=True).encode())
    for p in ('engine/odd_gym.py','engine/rig.py','pipeline/odd_gym.py'):
        h.update((ROOT/p).read_bytes())
    return h.hexdigest()

def sound(ep,dest):
    n=round(ep['duration']*SR); pcm=[0]*n
    for b in ep['beats']:
        cue=CUES.get(b.get('sfx'))
        if not cue:continue
        begin=round(b['t']*SR)
        a,z,length,gain=cue
        for j in range(min(n-begin,round(length*SR))):
            t=j/SR;q=t/length
            phase=math.tau*(a*t+(z-a)*t*t/(2*length))
            env=min(1,t/.009)*(1-q)**1.55
            s=env*gain*(math.sin(phase)+.27*math.sin(phase*1.73))/1.27
            pcm[begin+j]+=round(s*32767)
    with wave.open(str(dest),'wb') as w:
        w.setparams((1,2,SR,n,'NONE','not compressed'))
        w.writeframes(struct.pack(f'<{n}h',*(max(-30000,min(30000,x)) for x in pcm)))

def encode(ep,mp4,pcm):
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','pipe:0','-i',str(pcm),
         '-vf','scale=1080:1920:flags=bicubic','-c:v','libx264','-threads','2','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
         '-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',str(mp4)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        try:
            for f in frames(ep):p.stdin.write(f)
        except BaseException:
            p.kill()
            raise
        finally:p.stdin.close()
        if p.wait():raise RuntimeError(f'Encode failed {p.returncode}')

def ff(*args):
    return subprocess.check_output(['ffmpeg','-v','error','-y',*map(str,args)])

def probe(mp4,ep):
    pr=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(mp4)]))['streams']
    v=next(s for s in pr if s['codec_type']=='video')
    a=[s for s in pr if s['codec_type']=='audio']
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(mp4),'-f','null','-'],check=True)
    text=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(mp4),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True).stderr
    peaks=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',text)
    peak=float(peaks[-1]) if peaks else None
    checks=dict(portrait=(v['width'],v['height'])==(1080,1920),thirty_fps=v['avg_frame_rate']=='30/1',
      duration=abs(float(v['duration'])-ep['duration'])<.06,aac=len(a)==1 and a[0]['codec_name']=='aac',
      decoded=True,peak=peak is not None and -44<peak<=-1)
    return dict(id=ep['id'],sha256=sha(mp4),fingerprint=fingerprint(ep),duration=float(v['duration']),
      width=v['width'],height=v['height'],fps=30,bytes=mp4.stat().st_size,peak_dbtp=peak,
      technical='TECHNICAL_PASS' if all(checks.values()) else 'TECHNICAL_FAIL',checks=checks,
      visual='NOT_REVIEWED',playback='NO_HUMAN_PHONE_REVIEW')

def review_sheet(ep,mp4,out):
    from PIL import Image,ImageDraw,ImageFont
    times=sorted(set([.35,1.25,1.85,ep['duration']-.3,*[min(ep['duration']-.08,b['t']+.15) for b in ep['beats']]]))
    # Decode one pass. Choose frames from actual MP4, no audio. Store all sampled beats.
    indices=[round(t*30) for t in times]
    terms='+'.join(f'eq(n,{i})' for i in indices)
    raw=ff('-i',mp4,'-vf',f"select='{terms}',scale=144:256",'-fps_mode','vfr','-threads','1','-f','rawvideo','-pix_fmt','rgb24','-')
    stride=144*256*3
    if len(raw)!=stride*len(indices):raise RuntimeError(f'Decode review incomplete: {len(raw)//stride}/{len(indices)}')
    cols=5; rows=math.ceil(len(indices)/cols); sheet=Image.new('RGB',(cols*144,rows*277),'#242026');d=ImageDraw.Draw(sheet)
    for j in range(len(indices)):
        x,y=j%cols*144,j//cols*277
        im=Image.frombytes('RGB',(144,256),raw[j*stride:(j+1)*stride])
        sheet.paste(im,(x,y));d.text((x+5,y+259),f'{indices[j]/30:.2f}s',fill='white')
    sheet.save(out,quality=88)

def render(ep,output):
    code=ep['id']
    d=output/code
    if (d/'QA.json').exists() and (d/f'{code}.mp4').exists():
        old=json.loads((d/'QA.json').read_text())
        if old['technical']=='TECHNICAL_PASS' and old['fingerprint']==fingerprint(ep) and old['sha256']==sha(d/f'{code}.mp4'):
            print(code,'verified checkpoint; skipped',flush=True);return
    output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output,prefix=f'.{code}-') as temp:
        temp=Path(temp);mp4=temp/f'{code}.mp4'
        sound(ep,temp/'mix.wav');encode(ep,mp4,temp/'mix.wav')
        report=probe(mp4,ep)
        if report['technical']!='TECHNICAL_PASS':raise RuntimeError(report)
        ff('-ss',ep['cover_at'],'-i',mp4,'-frames:v',1,'-q:v',2,temp/'cover.jpg')
        review_sheet(ep,mp4,temp/'review.jpg')
        (temp/'QA.json').write_text(json.dumps(report,indent=2)+'\n')
        promotion={k:ep[k] for k in ('id','title','english_title','description','tags','duration','group')}
        (temp/'metadata.json').write_text(json.dumps(promotion,indent=2,ensure_ascii=False)+'\n')
        (temp/'storyboard.md').write_text('# '+ep['title']+'\n\n'+'\n'.join(f"- **{b['t']:g}s**: {b['summary']}" for b in ep['beats'])+'\n')
        d.mkdir(exist_ok=True)
        for name in (mp4.name,'QA.json','cover.jpg','review.jpg','metadata.json','storyboard.md'):os.replace(temp/name,d/name)
    print(code,report,flush=True)

def authorized_batch(ids,out):
    if len(ids)>4 or len(ids)!=len(set(ids)) or not ids:raise ValueError('Use separate batches of at most four gym titles')
    if any(code!=PILOT for code in ids):
        d=out/PILOT
        report=json.loads((d/'QA.json').read_text())
        token=json.loads((out/'pilot_review.json').read_text())
        mp4=d/f'{PILOT}.mp4'
        if report['technical']!='TECHNICAL_PASS' or token['sha256']!=sha(mp4) or not all(token.get(k) is True for k in ('silent_rule_clear','silent_twist_clear')):
            raise ValueError('Exact pilot visual gate is not satisfied')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['render','validate'])
    p.add_argument('ids',nargs='*')
    p.add_argument('--out',type=Path,default=ROOT/'out/odd-gym')
    p.add_argument('--jobs',type=int,choices=[1,2],default=1)
    a=p.parse_args()
    ids=a.ids or sorted(IDS) if a.command=='validate' else a.ids
    eps=[load(code) for code in ids]
    if a.command=='validate':print(len(eps),'trial timelines validated');return
    authorized_batch(ids,a.out)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        list(pool.map(render,eps,[a.out]*len(eps)))
if __name__=='__main__':main()
