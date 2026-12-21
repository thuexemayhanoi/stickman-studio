"""Deterministic pose sampling in screen space."""
from math import cos, sin, tau, hypot, sqrt

def ease(x):
    x=max(0.0,min(1.0,x))
    return x*x*(3-2*x)

def fk(origin, length, angle):
    return origin[0]+length*cos(angle),origin[1]+length*sin(angle)

def solve(a,b,l1,l2,bend=1):
    dx,dy=b[0]-a[0],b[1]-a[1]
    h=hypot(dx,dy)
    ux,uy=(dx/h,dy/h) if h>1e-9 else (0.,1.)
    d=max(abs(l1-l2)+1e-7,min(l1+l2-1e-7,h))
    along=(l1*l1-l2*l2+d*d)/(2*d)
    side=bend*sqrt(max(0,l1*l1-along*along))
    return (a[0]+along*ux-side*uy,a[1]+along*uy+side*ux),(a[0]+d*ux,a[1]+d*uy)

def pose(x,floor,direction,action,t,amount=1.,tempo=1.,amplitude=1., keyframe=None):
    p=t*tempo%1
    a=amount*min(1.35,max(.55,amplitude))
    wave=sin(tau*p)
    hit=max(0,wave)**2
    jump=74*hit*a if action=='hop' else 0
    rise=18*wave*a if action=='bounce' else 0
    squat=(47 if action=='duck' else 16 if action=='guard' else 0)*hit*a
    shift=(41 if action=='step' else 21 if action in ('turn','reach','kick') else 13)*wave*a
    dx=direction
    k=keyframe or {}
    shift+=max(-22,min(22,45*k.get('root_x',0)))*a
    squat+=max(-12,min(12,36*k.get('root_y',0)))*a
    hip=x+dx*shift,floor-162-jump-rise+squat
    tilt=dx*(.11*wave*a if action!='idle' else .04*wave)
    tilt+=max(-.21,min(.21,k.get('lean',0)*tau/360))*a
    neck=fk(hip,127,-tau/4+tilt)
    head=fk(neck,52,-tau/4+tilt*.5)
    lf=(x+dx*58,floor-jump)
    rf=(x-dx*49,floor-jump)
    if action=='step':lf=(lf[0]+dx*49*hit*a,lf[1]-35*hit*a)
    if action=='kick':lf=(lf[0]+dx*87*hit*a,lf[1]-138*hit*a)
    if jump==0:
        for foot in (lf,rf):
            if abs(foot[1]-floor)<1e-6:
                hip=(hip[0],max(hip[1],floor-sqrt(max(1,188**2-(foot[0]-hip[0])**2))))
        neck=fk(hip,127,-tau/4+tilt)
        head=fk(neck,52,-tau/4+tilt*.5)
    if action in ('kick','step','hop'):
        lf=(lf[0], min(floor-jump,lf[1]-max(-10,min(17,k.get('leg_l',0)*.4))*hit*a))
    knees=[solve(hip,lf,94,95,dx),solve(hip,rf,94,95,dx)]
    lift=115*hit*a if action=='celebrate' else 0
    reach=(112*hit*a if action=='reach' else 46*hit*a if action in ('guard','turn','step') else 26*wave*a)
    fa=(neck[0]+dx*(79+reach),neck[1]+48-54*hit*a-lift)
    ba=(neck[0]-dx*(70+24*wave*a),neck[1]+63-lift)
    fa=(fa[0], fa[1]+max(-30,min(30,k.get('arm_l',0)*.78))*a)
    ba=(ba[0], ba[1]+max(-25,min(25,k.get('arm_r',0)*.78))*a)
    return {'hip':hip,'neck':neck,'head':head,'knees':knees,'arms':[solve(neck,fa,69,72,dx),solve(neck,ba,69,72,-dx)],'foot_contact':abs(jump)<1e-6}


def action_tempo(shot):
    return float(shot.get("tempo",1))*(.64 if shot.get("slow_motion") or shot["camera"]=="close" else 1)
