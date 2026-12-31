"""Original synthesized SFX + music (numpy). No samples, no external assets."""
import numpy as np, math, wave, struct
SR=48000
def save_wav(path,x):
    x=np.clip(x,-0.98,0.98); pcm=(x*32767).astype(np.int16)
    if pcm.ndim==1: pcm=np.stack([pcm,pcm],1)
    with wave.open(path,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
def tone(freq,dur,vol=0.3,kind='sine',slide=0):
    t=np.arange(int(SR*dur))/SR; f=freq*(1+slide*t/max(dur,0.01))
    ph=2*np.pi*np.cumsum(f)/SR
    if kind=='sine': y=np.sin(ph)
    elif kind=='square': y=np.sign(np.sin(ph))*0.6
    elif kind=='saw': y=2*(ph/(2*np.pi)%1)-1
    else: y=np.sin(ph)+0.4*np.sin(2*ph)+0.15*np.sin(3*ph)
    env=np.exp(-3*t/dur)*np.minimum(1,t*80)
    return y*env*vol
def noise(dur,vol=0.3,lp=0.2):
    y=np.random.default_rng(7).standard_normal(int(SR*dur))
    k=max(1,int(1/max(lp,0.01))); ker=np.ones(k)/k
    out=np.convolve(y,ker,mode='same')*np.sqrt(k)
    t=np.arange(len(y))/SR; return out*np.exp(-2.5*t/dur)*vol
def place(buf,x,start,vol=1.0):
    i=int(start*SR); j=min(len(buf),i+len(x))
    if j>i: buf[i:j]+=x[:j-i]*vol
    return buf
def _sfx_base(name,seed=0):
    """Parametric original SFX: family by keyword, pitch/repeats/duration varied by seed
    so variants (tiny/three/double/night...) are audibly distinct, never identical copies."""
    import hashlib
    h=int(hashlib.md5((name+str(seed)).encode()).hexdigest()[:6],16)
    n=name.lower(); rng=np.random.default_rng(h)
    pitch=0.82+(h%40)/100.0          # 0.82..1.21
    if "tiny" in n or "small" in n: pitch*=1.35
    if "deep" in n or "bass" in n or "giant" in n: pitch*=0.6
    reps=1
    for k,v in (("three",3),("two",2),("double",2),("six",6),("chorus",4),("crowd",3),("taps",3),("clicks",3),("ticks",4),("steps",4),("wheels",3)):
        if k in n: reps=v
    def rep(x,gap=0.14):
        if reps==1: return x
        y=np.zeros(int(SR*(len(x)/SR+gap)*reps))
        for i in range(reps): place(y,x*(1-0.08*i),i*(len(x)/SR+gap))
        return y
    if any(k in n for k in ("glass","plink","mirror","ice","crystal")):
        y=np.zeros(int(SR*0.6))
        for i,f in enumerate([2093,2637,3136][:2+h%2]): place(y,tone(f*pitch,0.45,0.2),i*0.06)
        return rep(y)
    if "squeak" in n or "rubber" in n or "wobble" in n: return rep(tone(850*pitch,0.32,0.18,'sine',1.1))
    if any(k in n for k in ("bass","footfall","thud","stomp","thump","thunk","rumble","bang","slam","knock","tap","bounce","drip","pop","clack","snap","crack","egg","splat","squish")):
        base=70 if any(k in n for k in ("bass","rumble","thud")) else 180
        y=tone(base*pitch,0.4,0.42,'sine',-0.5); place(y,noise(0.12,0.12,0.5),0); return rep(y)
    if "click" in n or "tick" in n or "shutter" in n or "stamp" in n: return rep(noise(0.07,0.3,0.85),0.11)
    if "sneeze" in n or "gasp" in n or "sniff" in n or "breath" in n or "whisper" in n or "hush" in n or "snore" in n:
        return noise(0.55,0.32,0.35)*np.linspace(0.15,1,int(SR*0.55))
    if "whistle" in n or "tweet" in n or "chirp" in n or "bird" in n or "coo" in n:
        return rep(tone(2100*pitch,0.28,0.16,'sine',0.35),0.2)
    if any(k in n for k in ("bell","ding","chime","jingle","ping","coin","notification","blip")):
        y=np.zeros(int(SR*0.9))
        for i,f in enumerate([1568,2093,2637][:2+h%2]): place(y,tone(f*pitch,0.7,0.18),i*0.05)
        return rep(y,0.25)
    if any(k in n for k in ("whoosh","wind","breeze","swish","flutter","slide","skid","wave","rewind","jet","hiss","air")):
        d=0.5+(h%5)*0.12; return noise(d,0.2,0.07+ (h%4)*0.03)*np.sin(np.linspace(0,np.pi,int(SR*d)))
    if "boing" in n or "spring" in n or "twang" in n or "elastic" in n: return tone(170*pitch,0.6,0.32,'sine',2.2)
    if any(k in n for k in ("splash","water","squirt","simmer","sizzle","drip")): return noise(0.65,0.26,0.22)
    if any(k in n for k in ("alarm","beep","buzz","hum","motor","fan","printer","toaster","phone","electric","digital","ratchet","whir")):
        f=(110 if "hum" in n or "motor" in n else 880)*pitch
        return rep(tone(f,0.22,0.2,'square' if f>300 else 'saw'),0.16)
    if any(k in n for k in ("cheer","crowd","applause","chant","murmur","fanfare","bed")):
        d=1.6 if "bed" in n else 1.1
        y=noise(d,0.13,0.3)*(0.65+0.35*np.sin(np.linspace(0,16+h%8,int(SR*d))))
        if "night" in n: y*=0.55
        if "fanfare" in n:
            for i,f in enumerate([523,659,784]): place(y,tone(f*pitch,0.5,0.16,'tri'),i*0.13)
        return y
    if any(k in n for k in ("bark","dog","meow","cluck","quack","growl","honk","horn","muffled shout")):
        f={"meow":700,"cluck":500,"quack":320,"honk":380,"horn":440}.get(next((k for k in ("meow","cluck","quack","honk","horn") if k in n),""),300)*pitch
        return rep(tone(f,0.18,0.34,'saw',-0.45),0.22)
    if "creak" in n or "groan" in n or "hinge" in n or "strain" in n: return tone(135*pitch,0.7,0.18,'saw',0.55)
    if "zip" in n or "tear" in n or "rip" in n or "scratch" in n or "scrape" in n or "paper" in n or "rustle" in n or "bag" in n or "wrapper" in n or "crunch" in n or "riffle" in n or "flutter" in n:
        return rep(noise(0.4,0.22,0.75)*np.linspace(0.3,1,int(SR*0.4)),0.2)
    if "cricket" in n: return rep(tone(4200*pitch,0.09,0.1),0.16)
    if any(k in n for k in ("sparkle","magic","shimmer","poof","puff","confetti")):
        y=np.zeros(int(SR*0.85))
        for i,f in enumerate([1318,1568,2093,2637]): place(y,tone(f*pitch,0.5,0.14),i*0.09)
        place(y,noise(0.5,0.06,0.4),0); return y
    if "silence" in n: return np.zeros(int(SR*0.8))+tone(440*pitch,0.8,0.012)
    # fallback: seeded melodic blip, distinct per name
    f=[392,440,494,523,587,659,784][h%7]*pitch
    y=tone(f,0.35,0.2,'tri'); place(y,noise(0.1,0.05,0.6),0); return rep(y,0.18)
def sfx(name,seed=0):
    """Seeded speed/pitch variant (0.90-1.10x) so no two IDs are identical copies."""
    import hashlib
    y=_sfx_base(name,seed)
    h=int(hashlib.md5((name+str(seed)).encode()).hexdigest()[:8],16)
    factor=0.88+(h%100000)/100000*0.24
    if abs(factor-1.0)>0.001 and len(y)>100:
        x=np.arange(len(y)); xi=np.arange(0,len(y),factor)
        y=np.interp(xi,x,y)
    # crickets/silence audibility floor
    if "cricket" in name.lower(): y=y*2.2
    if "silence" in name.lower(): y=y*6.0
    return y
def music_bed(dur,seed=1,energy=1.0):
    """Original playful loop: C-Am-F-G, pluck melody, bass, soft hats. Low volume bed."""
    rng=np.random.default_rng(seed); buf=np.zeros(int(SR*dur))
    chords=[[261.6,329.6,392],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]]
    bar=2.0; nb=int(dur/bar)+1
    for b in range(nb):
        ch=chords[b%4]; t0=b*bar
        for f in ch: place(buf,tone(f,bar*0.95,0.045,'tri'),t0)
        place(buf,tone(ch[0]/2,0.45,0.16,'sine'),t0); place(buf,tone(ch[0]/2,0.45,0.14,'sine'),t0+1.0)
        place(buf,tone(ch[0]*0.75,0.4,0.10,'sine'),t0+0.5); place(buf,tone(ch[0]*0.75,0.4,0.10,'sine'),t0+1.5)
        for i in range(8):
            place(buf,noise(0.05,0.05,0.9),t0+i*0.25)
            if i%2==0:
                f=ch[rng.integers(0,3)]*2; place(buf,tone(f,0.28,0.055,'tri'),t0+i*0.25)
    # fade in/out
    n=len(buf); fade=int(SR*1.5); buf[:fade]*=np.linspace(0,1,fade); buf[-fade:]*=np.linspace(1,0,fade)
    return buf*energy
def sting(kind='reveal',seed=0):
    y=np.zeros(int(SR*1.2))
    import hashlib; h=int(hashlib.md5((str(kind)+str(seed)).encode()).hexdigest()[:6],16)
    base=[261,293,329,349,392][h%5]; notes=[base,base*1.25,base*1.5,base*2] if h%2 else [base*1.5,base*1.25,base]
    for i,f in enumerate(notes): place(y,tone(f,0.7,0.16,'tri'),i*0.11)
    factor=0.88+(h%100000)/100000*0.24
    xi=np.arange(0,len(y),factor); return np.interp(xi,np.arange(len(y)),y)
