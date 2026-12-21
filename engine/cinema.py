"""Stylized stage direction helpers; positions are in a portrait design space."""
from math import cos, sin, tau, pi

def prop_position(mode,t,u,base_x,base_y,side=1):
    """Assign cinematic motion to one scenic prop, independent of body poses."""
    q=max(0.,min(1.,u)); ease=q*q*(3-2*q)
    if mode=='roll':return base_x+side*(ease-.5)*220,base_y-27*abs(sin(t*pi*1.55))
    if mode=='hop':return base_x+side*32*sin(t*pi),base_y-66*abs(sin(t*pi*1.1))**1.5
    if mode=='slide':return base_x+side*(ease-.5)*190,base_y
    if mode=='orbit':return base_x+63*cos(t*pi),base_y+41*sin(t*pi)
    if mode=='fade':return base_x,base_y+15*(1-ease)
    return base_x,base_y

def camera_fade(t,length):
    return min(1.,max(0.,t/.38),max(0.,(length-t)/.38))

def light_positions(t,variant,w=1080):
    d=56*sin(t*.68+variant*.42)
    return w*.24+d,w*.76-d

def score_pattern(episode_id):
    """Original generative score pattern, stable per episode, with no samples."""
    theme=episode_id.rstrip('0123456789')
    index=int(episode_id[len(theme):]) if theme!=episode_id else 1
    patterns={
        'MT':(0,7,3,10,7,3,0,12),
        'KB':(0,2,7,5,9,7,2,0),
        'BX':(0,5,7,12,7,3,5,0),
        'MMA':(0,3,8,10,3,12,7,0),
        'KT':(0,2,5,7,9,12,7,5),
        'VS':(0,7,12,5,3,10,7,2),
    }
    seq=patterns.get(theme,patterns['VS'])
    k=(index-1)%len(seq)
    return 94+((index*13+sum(map(ord,theme)))%33),seq[k:]+seq[:k], ((index-1)*2)%7
