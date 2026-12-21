"""Build the additive shot workbook and the 20 frame-locked Lot A timelines."""
from collections import Counter, defaultdict
import csv
from itertools import combinations
from pathlib import Path
import re

from openpyxl import load_workbook
from openpyxl.styles import Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

from assets.odd_gym_250 import catalog as base_catalog
from assets.odd_gym_250.qa import dump
from assets.odd_gym_v2 import catalog as v2_catalog
from .bindings import CatalogMatcher, MOTIONS, norm
from .workbook import PRODUCTION, MATRIX, ROOT, add_columns, records, save, style_headers

BEATS = ROOT/'beats'
PLAN = Path(__file__).with_name('lot_a.txt')
NAMES=('hook','thử','leo thang','lật','kết')
BEAT_HEADER=('OG_ID','beat#','start_s','end_s','frames (30 fps)','Actor A pose/motion ID',
             'Actor B pose/motion ID','Expression A / B','Prop ID + hành động','VFX ID',
             'SFX ID @ frame','Camera','Mục đích beat','Hành động / staging','BG_ID')
A_DEFAULT,B_DEFAULT='OG-CHAR-003','OG-CHAR-013'
# Each layout gives primary and secondary story props (left to right with alpha 1).
# Plot-specific props absent from an old film list are made explicit here.
STAGING = {
    '001':(1,4,5,6), '002':(8,9,10), '021':(62,47,42), '022':(43,44,45,28),
    '041':(63,), '042':(64,36,22,11), '061':(21,15), '062':(84,36),
    '081':(24,18,46,18,46), '082':(99,100,99,99,100), '101':(103,112,97,103,103,103), '102':(45,113,11),
    '121':(178,111,28,56), '122':(107,108,97,45), '141':(128,),
    '142':(6,41,41,41,41), '161':(48,64,95,64,139,139), '162':(22,51,48,37),
    '181':(39,28,19,39), '182':(11,123,111,123),
}
ABBREVIATIONS = {
    '001':'A dumbbell rolls out of sight when Copper comes near. Slate pulls up a chair as a mirror changes the weight’s mind.',
    '002':'Slate steps onto a treadmill and its belt unrolls into a branching track. Copper runs after Slate through three turns back toward the machine.',
    '021':'A soft ball bounces upright when it hits a corner. Copper tests different angles while Slate watches a partly hidden basket.',
    '022':'A small feather tips a balance scale. Copper piles objects on the other pan while Slate tries an empty box.',
    '041':'A broom bows before sweeping. Copper points out a pile of dust and the broom turns the job into a performance.',
    '042':'A hat jumps off Copper’s head and onto a shelf. Copper gives it a job as a tray while Slate notices a plant in the sun.',
    '061':'Copper offers a high five and Slate catches a cup instead. A towel makes the second attempt even more confusing.',
    '062':'Copper knocks Slate’s picture crooked. Every correction tilts the other side until Slate reaches in to help.',
    '081':'A tall door shrinks as Copper approaches. Slate tests a detour while Copper uses a pair of posts to mark the opening.',
    '082':'Three bridge boards swap places under Copper’s first step. Slate tests the rhythm from the opposite bank.',
    '101':'Copper presses a button and two copies pop up beside it. Slate tries fitting the new buttons into a control panel.',
    '102':'A box goes through a machine and comes out tiny. Copper feeds in more objects while Slate arranges the copies.',
    '121':'A square tile has one corner missing. Slate turns spare pieces while Copper studies the gap between two objects.',
    '122':'Copper’s key jams in the lock, but its shadow looks like a fit. Slate holds the lock while Copper turns the key in the light.',
    '141':'Copper taps a little drum once and it answers twice. Slate tries a three-beat call and the drum comes back with a shorter reply.',
    '142':'A bench makes a different sound each time it touches down. Copper guides it around a square while Slate marks the four notes.',
    '161':'Copper folds a paper hat so big it hides their face. Slate makes a smaller hat and lines up the creases.',
    '162':'A seedling bends out of its pot when Copper waters it. Slate turns the pot toward the light while Copper props up a leaf.',
    '181':'Copper plants a paper flag on a hill that tilts. Slate brings a small cushion to steady the base.',
    '182':'A toy loses a wheel when it hits the floor. Copper and Slate test spare pieces until they find a larger pair.',
}


def plans():
    content=[line for line in PLAN.read_text(encoding='utf8').splitlines()
             if line and not line.startswith('#')]
    if len(content)%4:
        raise ValueError('Every Lot A plan needs one header and three scenes')
    return {header.split(' / ')[0]:(header.split(' / ')[1:],[
                line.split(' | ') for line in content[i+1:i+4]])
            for i,header in enumerate(content) if i%4==0}


def time_at(frame):
    return round(frame/30,6)


def expression(action,purpose,active,actor):
    if re.search('cười|mỉm cười|gật đầu',action):
        return 'happy'
    if re.search('giật mình|ngạc nhiên|há miệng|khựng|hụt',action):
        return 'surprise'
    if re.search('nhíu mày|lắc đầu|chần chừ|nghiêng đầu',action):
        return 'confused'
    if 'thở' in action:
        return 'tired'
    return 'happy' if purpose=='kết' else ('confused' if purpose=='thử' and active==actor else 'neutral')


def initial_props(serials):
    # Coordinates follow the pilot schema in pixels on the 540×960 canvas.
    props={}
    for i, serial in enumerate(serials):
        asset=f'OG-PROP-{serial:03d}'
        offsets=(270,115,425,213,331,360)
        props[f'p{i+1}']=[asset,offsets[i],688 if i else 708,.64 if i==0 else .4,0,1]
    return props


def pick_props(action,props,matcher):
    chosen=[]
    text=' '+norm(action)+' '
    for key,state in props.items():
        prop=matcher.assets[state[0]]
        if any(' '+norm(label)+' ' in text for label in (*prop['aliases'],prop['name'])
               if norm(label)):
            chosen.append(key)
    return chosen or ['p1']


def actor_state(action,num,purpose,index,matcher):
    text=norm(action)
    lead = None if re.search(r'\b(cả hai|hai người|a và b)\b',text) else (
        (re.search(r'\b([ab])\b',text) or [None,''])[1].upper())
    moves,_=matcher.suggest('motion',action,MOTIONS)
    active=moves[0] if moves else 'OG-MOT-034'
    idle='OG-MOT-033'
    values=[]
    faces=[]
    for actor,base,sign in (('A',158,1),('B',382,-1)):
        engaged=not lead or lead==actor
        motion=active if engaged else idle
        x=base+sign*(16 if num==2 else 8 if num==3 else 0)
        if engaged and motion in ('OG-MOT-026','OG-MOT-027','OG-MOT-038'):
            x+=sign*(8+4*(index%4))
        expr=expression(action,purpose,lead,actor)
        view='back' if engaged and 'quay lưng' in text else (
            'side' if engaged and motion in ('OG-MOT-026','OG-MOT-027','OG-MOT-038') else 'front')
        default=int((A_DEFAULT if actor=='A' else B_DEFAULT).rsplit('-',1)[1])
        variant={'side':8,'back':9}.get(view,('neutral','happy','laugh','surprise',
                                             'confused','sad','angry','tired').index(expr))
        values.append([x,sign,motion,0])
        faces.append(dict(expression=expr,view=view,character_id=f'OG-CHAR-{default+variant:03}'))
    return values,faces


def episode(film,scenes,screen,match,dress):
    id,group,_,english,duration,*_=film[1:]
    key=id[-3:]
    (title,cover,loop_note), authored=screen
    cover_at=scenes[-1][4]+float(cover)
    initial=initial_props(STAGING[key])
    beats=[]
    scene_bg=match.shot(film,scenes[0])['bg']
    room_tone=next(asset['id'] for asset in match.assets.values()
                   if asset['kind']=='sfx' and asset['params'].get('bg_id')==scene_bg)
    for scene,actions in zip(scenes,authored,strict=True):
        number=scene[3]
        start,end=(int(v*30) for v in scene[4:6])
        for i,action in enumerate(actions):
            first=start+(end-start)*i//len(actions)
            last=start+(end-start)*(i+1)//len(actions)
            purpose=NAMES[0] if number==1 else (
                NAMES[1 if i<len(actions)//2 else 2] if number==2 else NAMES[3 if i<3 else 4])
            actors,faces=actor_state(action,number,purpose,i,match)
            props={k:v[:] for k,v in initial.items()}
            prop_keys=pick_props(action,props,match)
            for slot, asset in enumerate(dress):
                props[f'dress{slot+1}']=[asset,49+slot*443,786,.28,0,1]
            # Staging follows the focus prop; colliding/held states stay as
            # explicit direction for the shot rig listed in ENGINE_GAPS.
            for k in prop_keys:
                state=props[k]
                if 'lăn' in action or 'trượt' in action:
                    state[1]=min(455,state[1]+24+(i%3)*15)
                    state[4]+=13
                if 'nhấc' in action or 'nhô' in action or 'bật lên' in action:
                    state[2]=max(520,state[2]-42)
                    state[4]-=6
                if 'nghiêng' in action or 'lệch' in action:
                    state[4]-=16
                if 'đặt' in action or 'đáp' in action or 'đứng yên' in action:
                    state[4]=0
            initial={k:props[k][:] for k in initial}
            binding=match.shot(film,scene)
            camera=binding['camera']
            if number==3 and i==len(actions)-1:
                camera='MATCH CUT / opening composition'
            sound=binding['sfx'][0] if binding['sfx'] and (
                (number==1 and i==1) or (number==2 and i in (1,4,6)) or
                (number==3 and i in (1,3))) else None
            fx=binding['vfx'][0] if binding['vfx'] and (
                (number==1 and i==1) or (number==3 and i==2)) else None
            if key in ('141','142') and purpose=='leo thang' and i in (4,6):
                sound='OG-SFX-074' if key=='141' else 'OG-SFX-075'
            production=dict(start_frame=first,end_frame=last,purpose=purpose,
                            camera=camera,bg_id=scene_bg,room_tone_id=room_tone,faces=faces,
                            focus_props=[props[k][0] for k in prop_keys],
                            sound_frame=first if sound else None,screen_text=None)
            beat=dict(t=time_at(first),summary=action,actors=actors,props=props,
                      production=production)
            if fx:
                state=props[prop_keys[0]]
                beat['fx']=[fx,state[1],state[2]-26]
            if sound:
                beat['sfx']=sound
            beats.append(beat)
    return dict(id=id,title=title,english_title=english,description=ABBREVIATIONS[key],
                tags=['oddstick gym','wordless animation','stick figure comedy'],
                duration=duration,group=group,cover_at=cover_at,beats=beats)


def film_dressing(rows,films):
    props=[a['id'] for a in rows if a['kind']=='prop' and a['params'].get('dressing')]
    # Cycle the featured decoration and choose a different pair for every film.
    available=list(combinations(props,2))
    assigned={}
    for idx,film in enumerate(films):
        lead=props[idx%len(props)]
        choices=[pair for pair in available if lead in pair]
        if choices:
            pair=choices[(idx//len(props)+idx)%len(choices)]
        else:
            pair=available[0]
        available.remove(pair)
        assigned[film[1]]=pair
    return assigned


def coverage(rows):
    return {k:sum(bool(row[k]) for row in rows) for k in ('prop','bg','motion','vfx','sfx')}


def run():
    wb=load_workbook(PRODUCTION)
    films,scenes=(records(wb[name]) for name in ('Phim_200','Phan_canh_600'))
    by_id={f[1]:f for f in films}
    by_scene=defaultdict(list)
    for s in scenes:
        by_scene[s[2]].append(s)
    baseline,new=base_catalog(),v2_catalog()
    before=CatalogMatcher(baseline)
    matcher=CatalogMatcher(baseline+new)
    shots=[matcher.shot(by_id[s[2]],s) for s in scenes]
    dress=film_dressing(new,films)
    BEATS.mkdir(exist_ok=True)
    authored=plans()
    episodes={}
    for f in films:
        if f[3]=='A - Thử 20':
            id=f[1]
            episodes[id]=episode(f,by_scene[id],authored[id[-3:]],matcher,dress[id])
            dump(BEATS/(id+'.json'),episodes[id])
    if len(episodes)!=len(authored):
        raise ValueError('Lot A workbook and authored plans differ')
    join=lambda ids:'; '.join(ids)
    add_columns(wb['Phan_canh_600'],[(col,width) for col,width in (
        ('BG_ID',15),('CHAR_A',16),('CHAR_B',16),('PROP_IDS',49),('MOTION_IDS',32),
        ('VFX_IDS',30),('SFX_IDS',27),('CAMERA',29),('ENGINE_FEATURE',48),
        ('BIND_STATUS',18),('BIND_NOTES',94))],[
            (s['bg'],A_DEFAULT,B_DEFAULT,join(s['prop']),join(s['motion']),join(s['vfx']),
             join(s['sfx']),s['camera'],join(s['engine']),s['status'],join(s['missing']+s['notes']))
            for s in shots])
    film_updates=[]
    for id,film in by_id.items():
        ep=episodes.get(id)
        if ep:
            cover,note=ep['cover_at'],authored[id[-3:]][0][-1]
        else:
            last=by_scene[id][-1]
            cover=last[4]+(last[5]-last[4])//2
            note=f"Match cut cần duyệt: giữ hình cuối «{last[9]}», dùng một cạnh đạo cụ hoặc động tác để nối cảnh mở «{by_scene[id][0][9]}»."
        film_updates.append((cover,note,join(dress[id])))
    add_columns(wb['Phim_200'],[('cover_at',12),('loop_note',96),('SET_DRESSING_IDS',40)],film_updates)
    add_columns(wb['QA_200'],[('MP4_SHA256',32),('Đường dẫn master',37),('Thời gian render',20),
                             ('Người duyệt',22),('Ngày duyệt',18),('Điểm người duyệt',24)],
                [(None,None,None,None,None,'UNSCORED')]*len(films))
    beats=wb.create_sheet('Beat_LotA')
    beats.append(BEAT_HEADER)
    beats.freeze_panes='C2'
    style_headers(beats,1,1,len(BEAT_HEADER))
    for ep in episodes.values():
        for nth,b in enumerate(ep['beats'],1):
            p=b['production']
            beats.append((ep['id'],nth,b['t'],time_at(p['end_frame']),
                          p['end_frame']-p['start_frame'],*(a[2] for a in b['actors']),
                          ' / '.join(x['expression']+' '+x['character_id'] for x in p['faces']),
                          join(p['focus_props'])+' · '+b['summary'],
                          b.get('fx',[None])[0],
                          f"{b['sfx']} @ {p['sound_frame']}" if 'sfx' in b else None,
                          p['camera'],p['purpose'],b['summary'],p['bg_id']))
    table=Table(displayName='LotABeats',ref=f'A1:O{beats.max_row}')
    table.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True)
    beats.add_table(table)
    for col,w in zip('ABCDEFGHIJKLMNO',(13,8,11,11,14,19,19,60,75,17,23,35,16,70,18)):
        beats.column_dimensions[col].width=w
    for row in beats.iter_rows(min_row=2):
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top')
        for c in row[2:4]:
            c.number_format='0.000'
        beats.row_dimensions[row[0].row].height=32
    over=wb['Tong_quan']
    status=Counter(s['status'] for s in shots)
    first=over.max_row+2
    over.cell(first,2,'Độ phủ asset v2')
    over.cell(first,3,'Số cảnh / beat')
    style_headers(over,first,2,3)
    caches={}
    for i,value in enumerate(('EXACT','APPROX','MISSING','Beat lô A'),first+1):
        over.cell(i,2,value)
        formula=(f'=COUNTIF(Phan_canh_600!Y7:Y606,"{value}")' if value!='Beat lô A'
                 else f'=COUNTA(Beat_LotA!A2:A{beats.max_row})')
        cell=over.cell(i,3,formula)
        caches[cell.coordinate]=('n',status[value] if value!='Beat lô A' else beats.max_row-1)
    summary=dict(scene_status={key:status[key] for key in ('EXACT','APPROX','MISSING')},
                 coverage_before=coverage([before.shot(by_id[s[2]],s) for s in scenes]),
                 coverage_after=coverage(shots),layered_background_shots=sum(
                     bool(s['bg'] and int(s['bg'][-3:])>10) for s in shots),
                 missing_by_kind=dict(Counter(kind.split(':',1)[0]
                                              for s in shots for kind in s['missing'])),
                 lot_a_films=len(episodes),lot_a_beats=beats.max_row-1)
    missing=MATRIX/'MISSING_v2.csv'
    with missing.open('w',encoding='utf-8-sig',newline='') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow(['Scene ID','Film ID','Unresolved asset intents','Engine requirements'])
        for s in shots:
            if s['missing']:
                writer.writerow([s['shot'],s['shot'][:6],join(s['missing']),join(s['engine'])])
    duration=Counter()
    for s in scenes:
        duration[s[2]]+=s[5]-s[4]
    mismatches=sum(duration[f[1]]!=f[5] for f in films)
    if mismatches:
        raise ValueError(f'{mismatches} phim lệch tổng thời lượng cảnh')
    target=save(wb,PRODUCTION,{'xl/worksheets/sheet1.xml':caches})
    if load_workbook(target,data_only=True)['Tong_quan']['C11'].value!=mismatches:
        raise ValueError('Cached duration formula differs from source timecodes')
    dump(MATRIX/'production_v2_summary.json',summary)
    return summary


if __name__=='__main__':
    print(run())
