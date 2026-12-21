"""Exercise explicit catalog IDs in the production renderer without rendering episodes."""
import hashlib,json
from collections import Counter
from assets.library import load_catalog,synthesize
from engine.render import frame_image
from engine.scene import resolve
def main():
    lib=load_catalog();counts=Counter();proofs={}
    args={'camera':'camera_id','vfx':'effect_id','prop':'prop_id','sfx':'sound_id',
          'basic_motion':'motion_id','sport_motion':'motion_id','combo':'motion_id'}
    for asset_id,a in lib.items():
        kind=a['kind'];p=a['params']
        ep=dict(id='MT01',title='Asset runtime proof',style='Muay Thai',duration=2,background_id='BG-01',character_ids=['CHAR-01','CHAR-07'])
        shot=dict(start=0,end=2,action=p.get('action','reach'),camera='track',effect='spark',sound='tap')
        if kind=='background':ep['background_id']=asset_id
        elif kind=='character':ep['character_ids'][0]=asset_id
        else:
            field=args[kind];shot[field]=asset_id
            if kind=='camera':shot['camera']=p['mode']
            if kind=='vfx':shot['effect']=p['mode']
        ep['shots']=[shot]
        if kind in args:
            assert resolve(ep,0)[field]['id']==asset_id
        if kind=='sfx':
            pcm=synthesize(a,16000); assert pcm and max(abs(x) for x in pcm)<1
            b=json.dumps(pcm,separators=(',',':')).encode()
        else:
            # Two instants are deliberate: pose and visual accents evolve on the same ID.
            frames=[frame_image(ep,162,288,t).tobytes() for t in (.24,.43)]
            assert all(len(x)==162*288*3 for x in frames)
            b=b''.join(frames)
        counts[kind]+=1
        proofs[asset_id]=hashlib.sha256(b).hexdigest()
    print(json.dumps(dict(scope='production renderer snapshots or original sound synthesis, not human approval',count=len(proofs),
                      by_kind=dict(counts),sha256_by_id=proofs),separators=(',',':')))
if __name__=='__main__':main()
