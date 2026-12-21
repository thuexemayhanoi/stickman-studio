"""Compile asset references and check non-contact 2D choreography."""
from functools import lru_cache
from math import dist
from assets.library import by_kind,load_catalog,sample_motion

CHOICES={'motion_id':('sport_motion','action'),'camera_id':('camera','mode'),
         'effect_id':('vfx','mode'),'sound_id':('sfx',None),'prop_id':('prop',None)}

@lru_cache(maxsize=256)
def eligible(kind,value,key):
    return tuple(x for x in by_kind(load_catalog(),kind)
                 if value is None or (x['params'].get(key)==value if key else value in x['tags']))

@lru_cache(maxsize=1024)
def pick(code,index,field,semantic,override=None):
    kind,key=CHOICES[field]
    lib=load_catalog()
    if override is not None:
        allowed={kind} | ({'basic_motion','combo'} if field=='motion_id' else set())
        if override not in lib or lib[override]['kind'] not in allowed:
            raise ValueError(f'{code}: invalid {field} {override}')
        return lib[override]
    if semantic=='none': return None
    options=eligible(kind,semantic,key)
    if not options:
        options=eligible(kind,None,key) if field=='camera_id' else ()
    if not options:return None
    seed=sum((j+1)*ord(ch) for j,ch in enumerate(code))
    return options[(seed+index*7)%len(options)]

def resolve(episode,index):
    row=episode['shots'][index]
    values=dict(zip(CHOICES,(row['action'],row['camera'],row['effect'],row.get('sound','none'),None)))
    return {f:pick(episode['id'],index,f,v,row.get(f)) for f,v in values.items()}

def track(asset,t):
    if asset is None:return None
    return sample_motion(asset, t/asset['params']['duration']%1)

def point_segment(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    total=dx*dx+dy*dy
    q=max(0.,min(1.,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/total)) if total else 0.
    return dist(p,(a[0]+dx*q,a[1]+dy*q))

def segment_distance(a,b,c,d):
    def orient(p,q,r):return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    if orient(a,b,c)*orient(a,b,d)<0 and orient(c,d,a)*orient(c,d,b)<0:return 0.
    return min(point_segment(a,c,d),point_segment(b,c,d),point_segment(c,a,b),point_segment(d,a,b))

def colliders(body):
    hip,neck,head=body['hip'],body['neck'],body['head']
    yield head,head,46
    yield hip,neck,18
    for i,(joint,end) in enumerate(body['arms']):
        yield body.get('shoulders',(neck,neck))[i],joint,14
        yield joint,end,13
    for joint,end in body['knees']:
        yield hip,joint,14
        yield joint,end,13

def overlap(a,b):
    c1,c2=list(colliders(a)),list(colliders(b))
    right=max(max(p[0],q[0])+r for p,q,r in c1)
    left=min(min(p[0],q[0])-r for p,q,r in c2)
    if right<=left:return False
    return any(segment_distance(p,q,u,v)<r+s for p,q,r in c1 for u,v,s in c2)
