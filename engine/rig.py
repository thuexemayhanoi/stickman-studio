"""Articulated 2D rigs for stylized, non-contact animation."""
from math import cos,sin,tau,hypot,sqrt
def clamp(x,lo=0.,hi=1.):return min(hi,max(lo,x))
def ease(x):
    x=clamp(x)
    return x*x*(3-2*x)
def fk(origin,length,angle):return origin[0]+length*cos(angle),origin[1]+length*sin(angle)
def solve(a,b,l1,l2,bend=1):
    dx,dy=b[0]-a[0],b[1]-a[1]; h=hypot(dx,dy)
    ux,uy=(dx/h,dy/h) if h>1e-9 else (0.,1.)
    d=clamp(h,abs(l1-l2)+1e-7,l1+l2-1e-7)
    along=(l1*l1-l2*l2+d*d)/(2*d)
    side=bend*sqrt(max(0,l1*l1-along*along))
    return (a[0]+along*ux-side*uy,a[1]+along*uy+side*ux),(a[0]+d*ux,a[1]+d*uy)
def pulse(p,start,peak,end):
    return ease((p-start)/max(.001,peak-start)) if p<=peak else ease((end-p)/max(.001,end-peak))
def action_tempo(shot):
    return clamp(float(shot.get('tempo',1)),.35,2.0)*(.64 if shot.get('slow_motion') or shot.get('camera')=='close' else 1)
def action_cue_time(shot,offset=.09):
    phase=.55 if shot.get('action') in ('step','hop') else .25
    return max(0.,phase/action_tempo(shot)-offset)

def pose(x,floor,direction,action,t,amount=1.,tempo=1.,amplitude=1.,keyframe=None,*,style='',variant=0,stride=0.,profile=None):
    k=keyframe or {}; profile=profile or {}
    size=clamp(float(profile.get('scale',1.)),.87,1.13)
    p=(t*tempo)%1.; variation=(int(variant)%5-2)/2
    name=style.lower().replace('-',' ')
    if 'muay' in name: breadth,hang,flow=1.04,.53,.82
    elif 'kickboxing' in name: breadth,hang,flow=1.10,.48,1.02
    elif 'boxing' in name: breadth,hang,flow=.82,.40,1.12
    elif 'mma' in name or 'mixed martial' in name: breadth,hang,flow=.94,.57,.86
    elif 'karate' in name or 'taekwondo' in name: breadth,hang,flow=1.13,.5,.73
    else: breadth,hang,flow=1.,.5,1.
    a=clamp(amount)*clamp(amplitude,.55,1.35); dx=1 if direction>=0 else -1
    rise=pulse(p,.06-.02*variation,.25,.52+.08*variation)
    anticipate=pulse(p,.78,.91,1.); settle=pulse(p,.43,.61,.86)
    weight=sin(tau*p)*.62+sin(2*tau*p+.7*variation)*.23
    air=(.09<p<.55 and action=='hop' and a>1e-6)
    phase=(p-.09)/.46 if air else 0.
    jump=4*phase*(1-phase)*72*hang/.5*a*size if air else 0.
    compression=(24*pulse(p,.55,.62,.78)-6*pulse(p,.73,.82,.94))*a if action=='hop' else 0.
    compression+=(37*rise if action=='duck' else 14*rise if action=='guard' else 0.)*a
    lift=15*weight*a if action=='bounce' else 0
    shift=(19*weight+10*settle-13*anticipate)*a*flow
    if action in ('step','turn'):shift+=(20*rise-8*settle)*a
    if action=='duck':shift-=12*rise*a
    shift+=clamp(48*k.get('root_x',0),-21,21)*a
    compression+=clamp(36*k.get('root_y',0),-12,12)*a
    swing=pulse(p,.08,.30,.55) if action=='step' else rise if action=='kick' else 0.
    front=max(0.,(42 if action=='step' else 116 if action=='kick' else 0.)*swing*a*size+clamp(k.get('leg_l',0)*.32,-7,14)*swing*a)
    # Lift only unlocked feet, and return to the same planned landing coordinate.
    tuck=18*jump/72 if air else 0.
    spread=(53+clamp(stride,-34,34) if action=='step' else 91 if action=='kick' else 0)*swing*a
    lf=(x+dx*(58*breadth+spread)*size,floor-jump-front)
    rf=(x-dx*49*breadth*size,floor-jump-tuck)
    contacts=(abs(lf[1]-floor)<1e-7,abs(rf[1]-floor)<1e-7)
    hx=x+dx*shift*size
    anchors=[v[0] for v,c in zip((lf,rf),contacts) if c]
    if anchors:hx=clamp(hx,min(anchors)-54*size,max(anchors)+54*size)
    # Bound support from foot locks; apply independent limb proportions around neutral.
    ratios=profile.get('rig',{})
    l1=94*size*clamp(ratios.get('thigh',1.63)/1.63,.90,1.10)
    l2=95*size*clamp(ratios.get('shank',1.60)/1.60,.90,1.10)
    hy=floor-162*size-jump-lift+compression*size
    for (fx,fy),planted in zip((lf,rf),contacts):
        if planted:hy=max(hy,fy-sqrt(max(1.,(l1+l2-2)**2-(fx-hx)**2)))
    hip=(hx,hy)
    tilt=dx*(.09*weight+.075*(rise-anticipate)*flow)*a+dx*clamp(k.get('lean',0)*tau/360,-.19,.19)*a
    neck=fk(hip,127*size*clamp(ratios.get('torso',2.62)/2.62,.90,1.10),-tau/4+tilt)
    head=fk(neck,52*size*clamp(ratios.get('neck',1.1)/1.1,.86,1.15),-tau/4+tilt*.32+dx*.10*sin(tau*p-.45)*a)
    shoulder_roll=(4+7*weight*a)*size
    shoulder=((neck[0]+dx*shoulder_roll,neck[1]+3*weight*a*size),(neck[0]-dx*shoulder_roll,neck[1]-4*weight*a*size))
    knees=[solve(hip,lf,l1,l2,dx),solve(hip,rf,l1,l2,dx)]
    flourish=(92*rise+31*settle)*a if action=='celebrate' else 0.
    open_arc={'reach':88,'guard':28,'turn':36,'step':27,'duck':17,'kick':23,'hop':27}.get(action,12)
    near=(neck[0]+dx*(79+(open_arc*rise-23*anticipate)*a*flow)*size,neck[1]+(48-(47*rise+14*settle)*a-flourish+clamp(k.get('arm_l',0)*.69,-29,29)*a)*size)
    far=(neck[0]-dx*(63+(29*settle-17*rise)*a)*size,neck[1]+(59-24*settle*a-flourish*.79+clamp(k.get('arm_r',0)*.62,-25,25)*a)*size)
    al=69*size*clamp(ratios.get('upper_arm',1.47)/1.47,.90,1.10)
    bl=72*size*clamp(ratios.get('forearm',1.39)/1.39,.90,1.10)
    arms=[solve(shoulder[0],near,al,bl,dx),solve(shoulder[1],far,al,bl,-dx)]
    masses=[(hip,.23),(neck,.25),(head,.13)]
    for joint,tip in arms:masses.extend(((joint,.045),(tip,.035)))
    for joint,tip in knees:masses.extend(((joint,.080),(tip,.035)))
    com=tuple(sum(point[i]*weight for point,weight in masses) for i in range(2))
    return {'hip':hip,'neck':neck,'head':head,'shoulders':shoulder,'knees':knees,'arms':arms,'foot_contact':any(contacts),'contact':contacts,'com':com,'compression':compression,'phase':p}
