"""Compile human-authored microplots and choreography into portable episode data."""
from pathlib import Path
import csv,json,re
from collections import Counter
root=Path(__file__).resolve().parents[1]
styles={'MT':'Muay Thai','KB':'Kickboxing','BX':'Boxing','MMA':'MMA','KT':'Karate & Taekwondo','VS':'Martial Arts Comparison'}
pilots={'MT01','KB01','MMA01'}
moves=dict(zip('ibsrkdhtgc','idle bounce step reach kick duck hop turn guard celebrate'.split()))
directions={'idle':'Hold the silhouette.','bounce':'Establish the rhythm.','step':'Cross a floor mark.','reach':'Echo an open arc.','kick':'Make an air flourish without contact.','duck':'Change silhouette height.','hop':'Leave space for the landing.','turn':'Reverse the silhouette.','guard':'Hold a compact stage pose.','celebrate':'Release into the finale.'}
rows=[]
for line in (root/'scripts/slate.txt').read_text().splitlines():
    if not line.strip():continue
    code,title,plot,sequence=line.split('|')
    pre=code.rstrip('0123456789'); n=int(code[len(pre):]); ix=list(styles).index(pre)
    style=styles[pre]; tag=('Karate' if n%2 else 'Taekwondo') if pre=='KT' else style
    bounds=[0,2,7+n%3,15+ix%3,22+n%4,29+ix%4,36+n%5,42+(n+ix)%11]
    premise,_,end=plot.partition('. ')
    beats=[premise+'.','Reveal both silhouettes and the stage geography.','Contrast motion and stillness.','Change the spotlight or shift the rhythm.','Use the staging motif for a second variation.','Let the silhouettes answer each other.',end or premise]
    shots=[]
    for i,c in enumerate(sequence):
        a=moves[c]
        camera='wide' if i in {1,6} else 'close' if (n+ix+i)%4==0 else 'track'
        effect='ring' if i in {0,6} else 'trail' if c in 'krt' else 'spark' if c=='h' else 'none'
        sound='bell' if i==6 else 'whoosh' if c in 'krt' else 'tap' if c in 'bsh' or i==0 else 'none'
        shots.append(dict(start=bounds[i],end=bounds[i+1],beat=f'{beats[i]} {directions[a]}',action=a,camera=camera,effect=effect,sound=sound,tempo=round(.84+((i+n+ix)%5)*.09,2),slow_motion=i==4 and n%3==0))
    rows.append(dict(id=code,style=style,title=title,search_title=f'{title} | {tag} Stickman Short',description=plot+' A dialogue-free original 2D sporting exhibition.',tags=[tag.lower(),'stick figure animation','silent animation','sports choreography',title.lower()],hashtags=['#Shorts','#StickmanAnimation','#'+re.sub(r'[^a-zA-Z]','',tag)],duration=bounds[-1],background_id=f'BG-{((ix*2+n-1)%12)+1:02d}',character_ids=[f'CHAR-{ix+1:02d}',f'CHAR-{ix+7:02d}'],shots=shots))
assert len(rows)==60 and len({x['id'] for x in rows})==60
assert Counter(x['style'] for x in rows)==Counter({s:10 for s in styles.values()})
assert len({tuple(s['action'] for s in e['shots']) for e in rows})==60
for folder in ('storyboards','matrix'):(root/folder).mkdir(exist_ok=True)
(root/'scripts/episodes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
md=['# Shot boards','','Original visual directions, not a record of renders.']
with (root/'matrix/MASTER_MATRIX.csv').open('w',newline='') as f:
    table=csv.writer(f,lineterminator=chr(10))
    table.writerow(['id','style','title','duration','description','tags','hashtags','storyboard','pilot','status','visual_qa','technical_receipt'])
    for e in rows:
        code=e['id'];p=f'storyboards/{code}.md'
        current=root/'qa/evidence/cp02'/f'{code}.qa.json'
        receipt=current if current.exists() else root/'qa/evidence'/f'{code}.qa.json'
        status,visual=('PLANNED','NOT_REVIEWED')
        if receipt.exists():
            q=json.loads(receipt.read_text())
            status,visual=q['status'],q['visual_review']
        table.writerow([code,e['style'],e['search_title'],e['duration'],e['description'],';'.join(e['tags']),' '.join(e['hashtags']),p,str(code in pilots).lower(),status,visual,str(receipt.relative_to(root)) if receipt.exists() else ''])
        md.append(f"- [{code}]({code}.md) · {e['title']}")
        b=[f"# {code} · {e['search_title']}",'',e['description'],'','| Seconds | Direction | Motion | Camera | FX | Audio |','|---|---|---|---|---|---|']
        b.extend(f"| {s['start']}–{s['end']} | {s['beat']} | {s['action']} | {s['camera']} | {s['effect']} | {s['sound']} |" for s in e['shots'])
        (root/p).write_text('\n'.join(b)+'\n')
(root/'storyboards/INDEX.md').write_text('\n'.join(md)+'\n')
