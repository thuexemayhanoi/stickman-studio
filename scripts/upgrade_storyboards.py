"""Version existing original stories without replacing the slate or calling remote AI."""
import csv,json,re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CAT={x['id']:x for x in json.loads((ROOT/'assets/catalog.json').read_text())['assets']}
FAMILIES={
'MT':(.92,('bell','pulse','chime'),('hop','roll','fade'),'Suspended rhythm and mid-stage bell motif.'),
'KB':(1.08,('tock','whoosh','pulse'),('slide','orbit','fade'),'Separated accents and a missing countdown beat.'),
'BX':(1.02,('tap','step','tock'),('slide','still','fade'),'Compact shapes, rhythm relay, and pauses.'),
'MMA':(.99,('pulse','brush','step'),('orbit','hop','fade'),'Alternating levels, projected shapes and a shared spotlight.'),
'KT':(.94,('chime','brush','bell'),('fade','slide','still'),'Held silhouettes with a measured release.'),
'VS':(1.00,('tap','chime','pulse'),('slide','orbit','hop'),'Two rhythm patterns, one coordinated ending.')}
# Columns: action, camera, FX, SFX, prop, motion, lead, bespoke editorial direction.
PILOTS={
'MT01':[
 ('bounce',4,'ring','bell',14,'hop','duo','The bell rebounds at center. Both silhouettes answer the pulse.'),
 ('guard',1,'none','none',14,'still','duo','Let the bell settle in open space and hold the first answer.'),
 ('hop',6,'spark','tap',14,'hop','left','Copper follows its next bounce while the partner remains quiet.'),
 ('turn',3,'trail','chime',14,'slide','right','Reverse the bell direction and mirror the timing from the other side.'),
 ('duck',4,'none','none',14,'fade','duo','False ending: sink into a slower tableau as the bell dims.'),
 ('kick',8,'trail','pulse',14,'hop','duo','The rebound restarts two matching air arcs without contact.'),
 ('celebrate',9,'ring','bell',14,'still','duo','Settle into a shared open silhouette around the final bell.'),
],
'KB01':[
 ('hop',2,'ring','tock',11,'hop','left','The center clock flicks into view with the opening hop.'),
 ('step',1,'none','step',11,'slide','duo','Establish floor lanes and clearly separate the two rhythms.'),
 ('reach',7,'trail','whoosh',15,'slide','right','An open flourish meets the next numeral, with the camera following.'),
 ('guard',4,'none','none',11,'fade','duo','One numeral is missing; hold a dot and lower the sound.'),
 ('turn',6,'spark','pulse',15,'orbit','left','A halo travels around the blank center and cues a short reply.'),
 ('kick',3,'trail','whoosh',15,'slide','right','Isolate a final non-contact air arc in the other floor lane.'),
 ('celebrate',9,'ring','chime',11,'still','duo','The clock reaches one; both find the same closing beat.'),
],
'MMA01':[
 ('hop',4,'spark','pulse',17,'hop','duo','Two overhead shapes cross as the figures rebound.'),
 ('step',2,'none','step',7,'slide','left','Let the triangle establish one half of the set.'),
 ('duck',7,'none','brush',17,'still','right','Contrast a low silhouette with a suspended square.'),
 ('turn',4,'trail','pulse',7,'orbit','duo','Projected shapes trade sides; neither performer crosses the floor seam.'),
 ('guard',6,'none','none',17,'fade','left','Break the cycle with a quiet held posture.'),
 ('reach',8,'trail','chime',15,'slide','duo','Two open gestures point toward a shared light without touching.'),
 ('celebrate',9,'ring','chime',15,'still','duo','Triangle and square frame the same final silhouette pair.'),
]}
def idof(p,n):return f'{p}-{n:02d}'
def bind(kind,semantic,ix,key=None):
    if semantic=='none':return None
    rows=sorted(x['id'] for x in CAT.values() if x['kind']==kind and (x['params'].get(key)==semantic if key else semantic in x['tags']))
    if not rows:raise ValueError((kind,semantic))
    return rows[ix%len(rows)]

def stage(e,ix):
    pre=re.match('[A-Z]+',e['id'])[0]; n=int(e['id'][len(pre):]);rate,sfx,props,direction=FAMILIES[pre]
    e.update(timeline_version=2,staging=direction,
      background_id={'MT01':'BG-06','KB01':'BG-08','MMA01':'BG-12'}.get(e['id'],idof('BG',(2*ix+n-1)%12+1)),
      character_ids=[idof('CHAR',ix+1),idof('CHAR',ix+7)])
    shots=[]
    for j,s in enumerate(e['shots']):
        a=s['action']; b=s['beat']; lead='duo' if j in (0,3,6) else 'left' if (j+n)%2 else 'right'
        cam=4 if j==0 else 1 if j==1 else 9 if j==6 else (2,3,5,6,7,8)[(ix+j+n)%6]
        fx='ring' if j in (0,6) else 'trail' if a in ('kick','reach','turn') else 'spark' if a=='hop' else 'none'
        snd='none' if j==4 else 'whoosh' if fx=='trail' else sfx[(j+ix+n)%3]
        prop=(n*3+ix*2+j)%20+1
        mv=props[(j+n)%3] if j not in {1,6} else 'still'
        if e['id'] in PILOTS:a,cam,fx,snd,prop,mv,lead,b=PILOTS[e['id']][j]
        cam_id=idof('CAM',cam)
        category='combo' if e['id'] not in PILOTS and j==3 and len([x for x in CAT.values() if x['kind']=='combo' and x['params']['action']==a]) else 'basic_motion' if j==1 and e['id'] not in PILOTS else 'sport_motion'
        shots.append(dict(start=s['start'],end=s['end'],beat=b,action=a,camera=CAT[cam_id]['params']['mode'],
         effect=fx,sound=snd,motion_id=bind(category,a,ix+n+j,'action'),camera_id=cam_id,
         effect_id=bind('vfx',fx,ix+n),sound_id=bind('sfx',snd,ix+n),prop_id=idof('PROP',prop),
         prop_motion=mv,featured=lead,tempo=round(rate*(1.12,1,.95,1.04,.83,1.08,.90)[j],2),
         slow_motion=j==4 and (n%3==0 or e['id'] in PILOTS)))
    e['shots']=shots
    return e

def main():
    source=ROOT/'scripts/episodes.json'
    episodes=json.loads(source.read_text());table=[];index=['# V2 storyboards','','All 60 plans; 420 explicit shot timelines.']
    for e in episodes:
        pre=re.match('[A-Z]+',e['id'])[0];e=stage(e,list(FAMILIES).index(pre))
        code=e['id'];path=f'storyboards/{code}.md'
        assert e['shots'][0]['end']<=2 and all(a['end']==b['start'] for a,b in zip(e['shots'],e['shots'][1:]))
        assert e['shots'][-1]['end']==e['duration'] and 35<=e['duration']<=55
        index.append(f"- [{code}]({code}.md) · {e['title']}")
        md=[f"# {code} · {e['search_title']}",'',e['description'],'',f"{e['background_id']} · {' / '.join(e['character_ids'])} · {e['staging']}",'',
        '| Time | Beat | Motion | Camera / lead | Effect | Sound | Prop |','|---|---|---|---|---|---|---|']
        md.extend(f"| {s['start']}–{s['end']} | {s['beat']} | {s['motion_id']} | {s['camera_id']} / {s['featured']} | {s['effect_id'] or 'none'} | {s['sound_id'] or 'none'} | {s['prop_id']} / {s['prop_motion']} |" for s in e['shots'])
        (ROOT/path).write_text('\n'.join(md)+'\n')
        receipt=f'qa/evidence/v2/{code}.qa.json'
        q=json.loads((ROOT/receipt).read_text()) if (ROOT/receipt).exists() else {}
        table.append([code,e['style'],e['search_title'],e['duration'],e['description'],';'.join(e['tags']),' '.join(e['hashtags']),path,str(code in PILOTS).lower(),q.get('status','PLANNED'),q.get('visual_review','NOT_REVIEWED'),receipt if q else '',2,e['background_id'],';'.join(e['character_ids'])])
    assert len(episodes)==60 and set(Counter(e['style'] for e in episodes).values())=={10}
    source.write_text(json.dumps(episodes,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'storyboards/INDEX.md').write_text('\n'.join(index)+'\n')
    with (ROOT/'matrix/MASTER_MATRIX.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['id','style','title','duration','description','tags','hashtags','storyboard','pilot','status','visual_qa','technical_receipt','timeline_version','background_id','character_ids']);w.writerows(table)
    print('60 V2 storyboards, 420 asset-bound shots')
if __name__=='__main__':main()
