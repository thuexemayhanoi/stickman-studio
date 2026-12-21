"""Original CPU-only Odd Gym asset pack. Separate from the pilot's locked engine."""
from pathlib import Path
from math import sin,cos,pi,tau,sqrt
import json, random, wave, struct
from PIL import Image,ImageDraw,ImageColor
ROOT=Path(__file__).parent
INK='#302b38';CREAM='#fff3d9';MINT='#77a8a2';GOLD='#e5a246';RED='#b76461';BLUE='#719bb0';TAN='#c98760';DARK='#604357'
PALETTE=[MINT,GOLD,RED,BLUE,TAN,'#a99aa8','#66917c','#a58cc3']
def catalog():
    rows=[]
    def add(id,kind,name,params,aliases=()):
        rows.append(dict(id=id,kind=kind,name=name,params=params,aliases=list(aliases),license='LicenseRef-StudioOriginal',source='Odd Gym original procedural asset pack'))
    add('OG-CHAR-001','character','A / Copper',dict(body='#a14645',accent='#f7a07e',skin='#f7d8a8',head='round',height=1.0),['nhân vật','cơ thể a/b','hai nhân vật','tay'])
    add('OG-CHAR-002','character','B / Slate',dict(body='#315162',accent='#80a4a6',skin='#e9d292',head='rounded-square',height=1.08))
    rooms=[
      ('Phòng tập','#f4e6cb','#d99b81','#b7a697','gym'),
      ('Phòng thí nghiệm đồ chơi','#e6ebe4','#7da5a4','#b4c3bd','lab'),
      ('Góc đồ dùng','#f0e4dc','#a58271','#d1baab','shelf'),
      ('Sảnh sinh hoạt','#e9e1ec','#bca9bd','#b7b5ca','hall'),
      ('Sân thử thách mô hình','#dce8e3','#8eb4a4','#a6bbb0','course'),
      ('Xưởng đồ chơi','#f2e3c7','#b98854','#c2a788','workshop'),
      ('Bàn giải đố','#e6e7ed','#929ab8','#b5bccb','puzzle'),
      ('Phòng nhịp điệu','#ede0dc','#bc8686','#baacb3','rhythm'),
      ('Góc sáng tạo','#faf0dd','#c19d69','#d4bea1','craft'),
      ('Góc nghỉ và trưng bày','#dbe7df','#85a39a','#b4c0ae','rest')]
    for i,(name,wall,trim,floor,layout) in enumerate(rooms,1):
        add(f'OG-BG-{i:03d}','background',name,dict(wall=wall,trim=trim,floor=floor,layout=layout))
    for i,line in enumerate((ROOT/'props.tsv').read_text(encoding='utf8').splitlines(),1):
        slug,name,shape,v,aliases=line.split('|')
        add(f'OG-PROP-{i:03d}','prop',name,dict(slug=slug,shape=shape,variant=int(v),color=PALETTE[(i-1)%len(PALETTE)]),aliases.split(';'))
    # Pose channels: shift x/y, torso lean, left/right elbow/wrist targets, left/right foot offsets.
    # Explicit poses; tracks have anticipation, action and recovery, neutral endpoints.
    neutral=[0,0,0,-30,5,30,5,-22,0,22,0]
    poses=[
      ('point', [0,0,5,-12,9,64,-16,-20,0,25,0]),
      ('reach', [8,1,12,-5,13,66,0,-25,0,30,0]),
      ('push', [10,8,20,35,-12,62,-10,-32,0,36,0]),
      ('pull', [-12,8,-20,-56,1,-25,8,-34,0,38,0]),
      ('lift', [0,10,0,-34,-39,35,-39,-30,0,30,0]),
      ('carry', [3,0,4,-36,15,35,15,-25,0,25,0]),
      ('shrug', [0,0,0,-58,-20,58,-20,-23,0,23,0]),
      ('wave', [0,0,5,-20,12,48,-56,-22,0,22,0]),
      ('bow', [0,8,28,-20,14,20,16,-22,0,22,0]),
      ('sit', [0,30,-9,-20,26,20,26,-45,0,48,0]),
      ('squat', [0,27,15,-35,-6,35,-6,-35,0,35,0]),
      ('hop', [0,-28,0,-37,-18,37,-18,-17,-26,17,-26]),
      ('step-left', [-18,0,-6,-36,4,30,4,-40,-9,3,0]),
      ('step-right', [18,0,6,-30,4,36,4,-3,0,40,-9]),
      ('tiptoe', [0,-8,7,-29,-4,29,-4,-15,-7,15,-7]),
      ('stumble', [14,5,25,-50,-28,50,-20,-30,0,42,-13]),
      ('clap', [0,0,1,-2,-9,2,-9,-22,0,22,0]),
      ('high-five', [3,0,7,-30,15,47,-53,-22,0,25,0]),
      ('look-down', [0,2,13,-22,19,24,16,-22,0,22,0]),
      ('think', [0,0,-4,-36,12,12,-46,-19,0,19,0]),
      ('surprise', [0,-5,-9,-56,-38,56,-38,-30,0,30,0]),
      ('duck', [0,24,16,-16,-30,16,-30,-29,0,29,0]),
      ('balance', [0,0,-6,-65,-3,65,-3,-28,0,31,-14]),
      ('twist', [0,5,18,-42,-15,20,18,-28,0,28,0]),
      ('celebrate', [0,-11,0,-48,-57,48,-57,-24,-11,24,-11])]
    for i,(name,p) in enumerate(poses,1):
        pre=[round(a-.20*(b-a),2) for a,b in zip(neutral,p)]
        recover=[round(a+.16*(b-a),2) for a,b in zip(neutral,p)]
        add(f'OG-MOT-{i:03d}','motion',name,dict(duration=round(.7+(i%5)*.17,2),tracks=[[0,neutral],[.20,pre],[.53,p],[.80,recover],[1,neutral]]))
    fx=['ring','spark','dust','splash','speed-lines','trail','pop','glow','swirl','wave','drip','ripple','freeze','focus','confetti','shadow','air-flow','stretch','pulse','wipe']
    for i,n in enumerate(fx,1):
        add(f'OG-VFX-{i:03d}','vfx',n,dict(effect=n,color=PALETTE[(i+2)%8],duration=round(.3+(i%4)*.12,2),count=4+i%6))
    # Named cue functions, with authored pitch, decay and envelope. Extra timbres are separate presets, not samples from media.
    sfx=[
      ('tap-wood',390,170,.11,'triangle'),('tap-metal',1230,850,.16,'sine'),('tap-glass',1900,1000,.20,'sine'),('tap-plastic',550,230,.09,'triangle'),('thud-soft',135,55,.16,'sine'),
      ('thud-heavy',90,40,.27,'triangle'),('clack',780,220,.08,'triangle'),('click',1500,420,.055,'triangle'),('pop',510,95,.11,'sine'),('boing',660,115,.32,'sine'),
      ('spring',370,180,.27,'triangle'),('whoosh',700,130,.25,'noise'),('swipe',1600,280,.15,'noise'),('paper-rustle',2500,650,.21,'noise'),('fabric-rustle',900,350,.20,'noise'),
      ('footstep',220,85,.12,'noise'),('slide',820,180,.25,'noise'),('roll',330,110,.31,'triangle'),('squeak',980,1920,.17,'sine'),('creak',210,480,.24,'triangle'),
      ('motor',125,160,.44,'triangle'),('gear',170,260,.30,'noise'),('water-drop',930,380,.14,'sine'),('water-splash',2300,300,.24,'noise'),('bubble',670,125,.12,'sine'),
      ('chime',1320,990,.41,'sine'),('bell',980,795,.38,'triangle'),('ping',1560,1260,.19,'sine'),('ding',880,660,.25,'sine'),('plink',1760,570,.17,'sine'),
      ('clap',1400,410,.07,'noise'),('snap',2800,1000,.045,'noise'),('drum-low',116,61,.22,'sine'),('drum-high',255,107,.18,'triangle'),('tick',950,650,.045,'triangle'),
      ('zip',1740,350,.19,'noise'),('unzip',350,1520,.25,'noise'),('pluck',450,345,.20,'triangle'),('rubber',310,110,.18,'sine'),('bump',180,60,.11,'triangle'),
      ('air',730,250,.34,'noise'),('reveal',550,1100,.32,'sine'),('settle',240,100,.17,'sine')]
    for i,(name,a,z,d,w) in enumerate(sfx,1):
        add(f'OG-SFX-{i:03d}','sfx',name,dict(frequency=a,end_frequency=z,duration=d,wave=w,gain=.19,seed=27001+i))
    return rows

def _drawing(im):
    d=ImageDraw.Draw(im)
    def rect(b,c,r=5):d.rounded_rectangle(b,radius=r,fill=c,outline=INK,width=3)
    def ell(b,c):d.ellipse(b,fill=c,outline=INK,width=3)
    def poly(points,c):d.polygon(points,fill=c,outline=INK,width=3)
    def line(points,c=INK,w=5):d.line(points,fill=c,width=w,joint='curve')
    def arc(b,start,end,col=INK,w=5):d.arc(b,start,end,fill=col,width=w)
    return d,rect,ell,poly,line,arc

def prop(asset,size=256):
    p=asset['params'];k=p['shape'];v=p['variant'];c=p['color']
    im=Image.new('RGBA',(200,200));d,r,e,g,l,a=_drawing(im)
    # Each recipe draws semantic silhouettes; variant switches change actual parts, not solely palette.
    if k=='dumbbell':
        l([(28,101),(172,101)],INK,12)
        for x in ((37,151) if v==0 else (26,46,154,174)):r((x-9,66,x+9,136),c,5)
        if v:l([(68,95),(132,95)],CREAM,3)
    elif k=='disc':
        e((35,35,165,165),c);e((51,51,149,149),CREAM if v==1 else c);e((90,90,110,110),INK)
        if v in (0,2,3):
            for ang in range(0,360,60):l([(100+43*cos(ang*pi/180),100+43*sin(ang*pi/180)),(100+55*cos(ang*pi/180),100+55*sin(ang*pi/180))],INK,3)
        if v==2:r((55,155,145,169),DARK)
        if v==3:e((79,79,121,121),GOLD)
    elif k=='column':r((66,22,134,174),c,5);r((48,20,152,35),CREAM);r((48,161,152,177),TAN);l([(82,43),(82,154)],CREAM,4)
    elif k=='frame':
        r((35,27,165,173),TAN,8);r((45,37,155,163),BLUE if v==0 else CREAM,4)
        if v==0:l([(62,145),(139,60)],CREAM,7);l([(73,152),(141,83)],CREAM,3)
        elif v==1:g([(52,142),(82,83),(121,137),(145,103),(145,152),(52,152)],MINT);e((111,50,132,71),GOLD)
        elif v==2:r((54,46,146,154),'#d9cbb8',4)
        else:l([(58,50),(145,145)],BLUE,5);l([(60,145),(145,50)],BLUE,5)
    elif k=='seat':
        top=83 if v==2 else 106;r((29,top,171,top+17),c)
        for x in (45,155):l([(x,top+17),(x-6 if x<100 else x+6,169)],INK,8)
        if v==0:r((30,36,54,111),c)
        if v==1:r((35,89,165,112),c);l([(50,130),(150,155)],TAN,5)
        if v==2:r((43,100,157,109),TAN)
    elif k=='machine':
        r((20,105,179,154),DARK);e((28,118,59,149),CREAM);e((144,118,175,149),CREAM);r((33,113,165,136),c)
        if v==0:l([(140,109),(151,48),(177,48)],INK,7);r((147,39,180,55),CREAM)
        elif v==1:
            for x in (56,90,124):l([(x,115),(x,136)],INK,2)
        elif v==2:r((50,57,151,105),c);l([(65,47),(101,37),(135,47)],INK,4)
        else:r((35,41,164,112),c);r((47,54,153,77),CREAM);g([(80,78),(120,78),(111,109),(89,109)],GOLD)
    elif k=='sheet':
        g([(34,57),(168,72),(151,151),(20,136)],c)
        if v==0:l([(34,66),(159,79)],CREAM,5);l([(28,131),(145,143)],DARK,3)
        else:
            for y in (87,107,127):l([(49,y),(137,y+8)],CREAM,3)
    elif k=='toy':
        for b,col in [((43,95,89,153),c),((98,84,153,153),GOLD),((64,46,130,87),BLUE)]:r(b,col)
        for x in (55,78,111,139):e((x-5,83 if x<90 else 72,x+5,94 if x<90 else 83),CREAM)
    elif k=='rope':
        if v in (0,3):
            a((35,30,164,158),0,310,c,11);l([(37,91),(34,151)],INK,8);l([(151,54),(165,39)],INK,8)
        elif v==1:
            g([(97,100),(41,54),(30,95),(97,112),(165,52),(175,97),(105,113),(132,158),(109,150),(100,116),(79,157),(59,153)],c);e((90,93,110,113),GOLD)
        elif v in (2,4):e((35,45,165,155),c);e((54,62,146,138),CREAM);l([(75,48),(75,66)],INK,3)
        else:l([(25,126),(65,59),(105,135),(147,55),(178,112)],c,16);l([(25,126),(65,59),(105,135),(147,55),(178,112)],CREAM,3)
    elif k=='hook':a((48,62,151,169),330,265,c,14);l([(100,67),(100,25),(132,25)],INK,8)
    elif k=='weight':g([(61,58),(139,58),(165,158),(35,158)],c);a((77,28,123,78),180,360,INK,11);e((89,93,111,115),CREAM)
    elif k=='sphere':
        radius=[70,55,71,30,23,49][v];x=100;y=102;e((x-radius,y-radius,x+radius,y+radius),c if v!=2 else '#c6e5eb')
        e((x-radius*.64,y-radius*.65,x-radius*.13,y-radius*.18),CREAM)
        if v in (0,1):a((x-radius+12,y-radius+8,x+radius-12,y+radius-8),70,270,INK,3)
        if v==2:a((x-radius+8,y-radius+8,x+radius-8,y+radius-8),195,278,BLUE,4)
        if v==5:
            for dx,dy in [(-20,15),(12,22),(22,-17),(-10,-16)]:e((x+dx-3,y+dy-3,x+dx+3,y+dy+3),TAN)
    elif k=='cone':g([(99,29),(145,150),(54,150)],GOLD);g([(69,110),(130,110),(136,127),(63,127)],CREAM);r((44,147,156,159),c)
    elif k=='cushion':r((31,55,169,148),c,24);r((43,67,157,136),c,17)
        
    elif k=='bottle':
        if v==0:r((76,27,124,48),DARK);r((61,48,139,170),c,14);r((68,92,132,138),CREAM)
        else:r((58,38,142,58),GOLD);r((50,58,150,168),'#b6d4d3',18);e((76,100,124,144),c)
    elif k=='vessel':
        g([(43,56),(148,56),(132,163),(58,163)],c);e((43,45,148,72),CREAM)
        if v==0:a((119,73,177,135),-70,100,INK,9)
        else:l([(54,87),(138,87)],GOLD,5)
    elif k=='plant':
        g([(49,110),(151,110),(136,176),(64,176)],TAN);l([(100,110),(100,45)],INK,5);e((44,52,99,85),MINT);e((100,29,158,71),c);l([(100,90),(72,70)],INK,3)
    elif k=='cabinet':
        r((42,25,158,173),c)
        if v==0:l([(100,29),(100,169)],INK,3);e((83,89,91,97),CREAM);e((109,89,117,97),CREAM)
        elif v in (1,2):
            for y in (60,105,150):r((50,y-13,150,y+8),CREAM)
            if v==2:
                for y in (60,105,150):r((86,y-7,114,y+1),TAN)
        else:r((65,45,135,157),CREAM);l([(100,47),(100,155)],INK,3);e((140,88,150,98),GOLD)
    elif k=='door':
        r((36,24,164,178),TAN,7);r((48,36,152,174),CREAM,3)
        if v==0:r((57,42,144,171),c,3);e((121,100,133,112),GOLD)
        elif v==1:
            for x in range(57,145,22):l([(x,45),(x,172)],INK,5)
        else:d.pieslice((52,45,148,145),180,360,fill=c,outline=INK,width=4);r((52,95,148,171),c)
    elif k=='tool':r((40,105,160,151),TAN);l([(63,106),(62,47)],INK,8);e((47,30,79,60),CREAM);l([(113,104),(134,40)],c,11);g([(117,45),(142,29),(150,45),(130,60)],GOLD)
    elif k=='clock':
        e((30,30,170,170),c);e((42,42,158,158),CREAM)
        for n in range(12):
            t=n*tau/12;l([(100+49*cos(t),100+49*sin(t)),(100+56*cos(t),100+56*sin(t))],INK,3)
        l([(100,67),(100,100),(134,114)],INK,6);e((94,94,106,106),GOLD)
    elif k=='block':
        g([(39,68),(111,35),(163,62),(91,95)],CREAM);g([(39,68),(91,95),(91,165),(39,137)],c);g([(91,95),(163,62),(163,135),(91,165)],TAN if v!=2 else RED)
        if v==3:
            for x,y in [(57,100),(70,122),(111,117),(140,98)]:e((x-3,y-3,x+3,y+3),CREAM)
        if v==2:l([(39,100),(91,125),(163,94)],CREAM,5)
        if v==1:e((112,99,137,124),GOLD)
    elif k=='shoe':g([(40,73),(83,73),(101,114),(159,127),(171,152),(34,152)],c);r((30,149,175,167),CREAM);l([(57,91),(96,91)],INK,3);l([(63,103),(102,103)],INK,3)
    elif k=='chalk':r((34,111,167,163),c);r((44,92,157,119),CREAM);l([(58,91),(125,50)],CREAM,17);l([(77,89),(145,59)],GOLD,14)
    elif k=='fan':
        if v==0:
            e((32,25,168,161),c);e((42,35,158,151),CREAM)
            for n in range(3):
                q=n*tau/3;g([(100,93),(100+50*cos(q),93+50*sin(q)),(100+47*cos(q+.8),93+47*sin(q+.8))],BLUE)
            e((89,82,111,104),GOLD);l([(100,161),(100,174)],INK,7);r((64,174,136,181),c)
        else:
            g([(100,159),(29,81),(54,43),(100,28),(148,43),(171,81)],c)
            for xx,yy in [(29,81),(54,43),(100,28),(148,43),(171,81)]:l([(100,159),(xx,yy)],INK,3)
    elif k=='bike':e((25,111,85,171),c);e((110,111,170,171),c);l([(55,141),(88,74),(140,141),(55,141),(113,100),(140,141)],INK,5);l([(87,74),(66,64)],INK,7);l([(140,141),(150,55),(175,55)],INK,6)
    elif k=='glove':r((63,77,136,158),c,20)
        
    elif k=='grip':r((53,43,147,159),c,18);r((70,57,130,145),CREAM,12);l([(70,101),(130,101)],INK,12)
    elif k=='drop':
        g([(100,29),(62,104),(64,136),(100,165),(136,136),(138,104)],BLUE if v==0 else RED);e((81,100,96,123),CREAM)
        if v: e((92,123,115,146),GOLD)
    elif k=='axle':
        r((33,78,167,125),c,21);e((29,78,66,125),CREAM);e((134,78,171,125),TAN)
        if v==1:l([(55,101),(145,101)],CREAM,8)
        if v==2:
            for x in range(67,136,15):l([(x,82),(x,121)],INK,2)
        if v==3:e((136,86,167,116),DARK)
    elif k=='flag':l([(56,26),(56,178)],INK,7);g([(59,35),(164,55),(139,88),(59,78)],c);r((37,174,76,183),TAN)
    elif k=='board':
        r((26,35,174,157),TAN,6);r((34,43,166,149),CREAM)
        if v==0:l([(55,112),(82,65),(117,112),(145,79)],c,7)
        elif v==1:
            for x in (56,100,144):e((x-13,65,x+13,91),c);r((x-11,112,x+11,130),GOLD)
        else:
            for x in range(46,165,24):l([(x,48),(x,145)],DARK,2)
            for y in range(58,145,24):l([(38,y),(162,y)],DARK,2)
            r((70,83,94,106),c)
    elif k=='mark':l([(33,130),(165,63)],c,8);e((37,50,53,66),GOLD);e((92,94,108,110),GOLD);e((147,136,163,152),GOLD)
    elif k=='basket':
        g([(39,73),(161,73),(142,157),(58,157)],c);a((50,27,150,111),180,360,INK,7)
        for x in (72,100,128):l([(x,88),(x,146)],CREAM,3)
        if v:e((65,47,100,82),RED);e((102,46,138,82),BLUE)
    elif k=='feather':g([(44,153),(62,71),(101,33),(155,25),(140,76),(107,118)],c);l([(42,165),(142,41)],INK,4);l([(84,112),(68,83)],CREAM,3);l([(107,85),(142,80)],CREAM,3)
    elif k=='balance':l([(100,46),(100,164)],INK,8);r((58,161,142,174),c);l([(40,66),(160,66)],INK,6)
        
    elif k=='box':
        g([(35,72),(100,45),(165,72),(100,99)],CREAM);g([(35,72),(100,99),(100,162),(35,135)],c);g([(100,99),(165,72),(165,135),(100,162)],TAN)
        if v==1:l([(67,61),(133,87),(133,148)],RED,10);l([(131,59),(67,86),(67,148)],RED,10)
        if v==2:r((46,94,86,119),GOLD)
        if v==3:l([(100,47),(100,24),(139,24)],INK,6);e((132,17,147,31),GOLD)
    elif k=='tile':g([(28,90),(100,53),(173,90),(100,139)],c);g([(28,90),(100,139),(100,151),(28,102)],TAN);g([(100,139),(173,90),(173,102),(100,151)],DARK)
    elif k=='wall':g([(30,40),(169,40),(169,161),(30,161)],c);a((48,55,151,139),0,360,CREAM,7);l([(47,100),(151,100)],INK,3)
    elif k=='paper':
        if v==6:r((25,61,175,143),c);l([(26,62),(100,110),(174,62)],INK,3)
        elif v==5:g([(41,44),(88,31),(143,42),(165,90),(146,132),(117,169),(58,157),(32,106)],CREAM);l([(41,44),(117,169),(143,42),(58,157)],TAN,2)
        else:
            g([(43,30),(130,30),(158,57),(158,170),(43,170)],c if v in (2,4) else CREAM);g([(130,30),(130,57),(158,57)],TAN)
            if v==1:l([(55,78),(93,65),(115,113),(145,100),(67,145)],BLUE,5)
            elif v==2:e((65,70,134,139),GOLD)
            elif v==3:l([(50,50),(144,150)],TAN,3)
            elif v==4:
                for x,y in [(67,60),(122,65),(90,114)]:e((x-8,y-8,x+8,y+8),DARK)
            else:l([(62,88),(140,88)],TAN,3);l([(62,109),(125,109)],TAN,3)
    elif k=='funnel':g([(30,40),(170,40),(115,114),(115,164),(86,164),(86,114)],c);e((30,29,170,56),CREAM)
    elif k=='footprint':
        for x,y in [(67,129),(128,76)]:e((x-14,y-29,x+14,y+24),c);e((x-12,y-43,x+9,y-27),c)
    elif k=='magnet':a((31,41,169,172),0,180,c,28);r((31,49,60,113),RED);r((140,49,169,113),BLUE);r((31,37,60,63),CREAM);r((140,37,169,63),CREAM)
    elif k=='polygon':
        n=3 if v==0 else 6;g([(100+69*cos(-pi/2+i*tau/n),102+69*sin(-pi/2+i*tau/n)) for i in range(n)],c)
        if v:e((88,88,112,112),CREAM)
    elif k=='broom':l([(115,21),(88,122)],TAN,9);g([(70,113),(108,123),(130,173),(45,173)],GOLD);l([(59,151),(116,151)],INK,3)
    elif k=='hat':e((25,117,175,156),TAN);r((58,51,142,134),c,24);r((60,104,140,120),DARK)
    elif k=='pencil':
        g([(34,147),(135,42),(153,60),(52,165)],c);g([(34,147),(52,165),(26,174)],CREAM)
        if v:r((134,33,164,63),DARK);l([(69,135),(146,58)],CREAM,4)
        else:g([(135,42),(153,60),(166,47),(148,29)],RED)
    elif k=='bag':r((44,58,156,167),c,21);a((75,26,125,83),180,360,INK,7);r((62,110,138,154),TAN,8);l([(61,104),(139,104)],CREAM,4)
    elif k=='sock':g([(65,30),(113,30),(113,114),(154,130),(154,163),(85,163),(65,137)],c);r((64,29,114,50),CREAM);l([(88,134),(119,155)],INK,3)
    elif k=='wedge':g([(35,151),(165,151),(165,64)],c);l([(46,146),(157,73)],CREAM,4)
        
    elif k=='tape':e((33,39,139,145),c);e((66,72,106,112),DARK);g([(128,79),(172,125),(161,143),(118,119)],CREAM if v==0 else GOLD)
    elif k=='calendar':r((35,42,165,164),CREAM);r((35,42,165,72),c)
        
    elif k=='coat':g([(72,35),(95,49),(105,49),(128,35),(170,65),(152,96),(136,84),(136,167),(64,167),(64,84),(48,96),(30,65)],c);l([(100,49),(100,165)],INK,3)
        
    elif k=='ruler':r((22,75,178,125),GOLD,3)
        
    elif k=='light':
        if v==0:r((48,82,143,125),c,9);g([(135,73),(173,63),(173,144),(135,134)],TAN);e((163,64,181,144),CREAM)
        elif v==1:e((65,48,135,118),GOLD);r((83,116,117,152),DARK);r((68,152,132,164),c)
        elif v==2:l([(100,75),(100,166)],INK,7);g([(66,35),(134,35),(153,96),(47,96)],GOLD);r((57,163,143,177),c)
        else:e((49,45,151,155),GOLD);r((72,37,128,48),TAN);r((72,151,128,165),TAN)
            
    elif k=='button':
        r((37,43,163,157),c,12)
        if v==2:e((62,62,138,138),CREAM);r((83,82,94,119),DARK);r((107,82,118,119),DARK)
        elif v==0:r((78,65,122,134),CREAM);l([(89,105),(111,83)],INK,8)
        else:e((62,62,138,138),RED);e((77,74,101,98),CREAM)
    elif k=='brush':l([(130,34),(83,113)],TAN,13);r((70,100,100,124),DARK);g([(69,122),(102,122),(121,170),(49,170)],c)
    elif k=='medal':g([(55,24),(91,24),(123,91),(96,105)],RED);g([(109,24),(145,24),(105,105),(78,91)],BLUE);e((62,84,138,160),GOLD);e((80,102,120,142),CREAM)
    elif k=='trophy':g([(63,37),(137,37),(127,96),(100,120),(73,96)],GOLD);a((34,47,77,103),90,270,INK,6);a((123,47,166,103),-90,90,INK,6);l([(100,119),(100,159)],INK,7);r((62,157,138,174),TAN)
    elif k=='podium':r((31,98,169,161),c,4);r((68,65,132,131),TAN,4)
        
    elif k=='hand':r((73,83,134,158),c,16)
        
    elif k=='horn':g([(33,87),(114,87),(166,47),(166,150),(114,113),(33,113)],c);e((156,47,180,150),CREAM);r((21,90,35,110),TAN)
    elif k=='ring':e((29,29,171,171),c);d.ellipse((47,47,153,153),fill=(0,0,0,0),outline=INK,width=3)
    elif k=='plank':g([(25,82),(171,66),(178,116),(32,132)],TAN);l([(42,94),(157,81)],CREAM,3)
    elif k=='platform':g([(29,75),(100,38),(172,75),(153,148),(51,148)],c);l([(38,83),(100,112),(163,83)],CREAM,4)
    elif k=='arrow':g([(22,79),(113,79),(113,43),(178,100),(113,157),(113,121),(22,121)],c)
    elif k=='key':e((28,40,94,106),GOLD);d.ellipse((44,56,78,90),fill=(0,0,0,0),outline=INK,width=2);g([(80,95),(142,157),(162,138),(149,125),(139,135),(127,123),(136,114),(100,76)],GOLD)
    elif k=='puzzle':g([(42,45),(91,45),(91,63),(116,63),(116,45),(158,45),(158,91),(140,91),(140,116),(158,116),(158,158),(42,158),(42,111),(60,111),(60,87),(42,87)],c)
    elif k=='robot':r((54,34,146,97),c,12);r((66,101,134,163),TAN);e((72,55,89,72),CREAM);e((111,55,128,72),CREAM);l([(100,34),(100,17)],INK,5);e((93,12,107,26),GOLD);l([(66,113),(32,138)],INK,8);l([(134,113),(168,138)],INK,8);l([(80,163),(80,180)],INK,8);l([(120,163),(120,180)],INK,8)
    elif k=='gear':
        pts=[]
        for i in range(48):
            ang=tau*i/48;rad=74 if i%4 in (0,1) else 61;pts.append((100+rad*cos(ang),100+rad*sin(ang)))
        g(pts,c);e((80,80,120,120),CREAM)
    elif k=='origami':
        if v==0:g([(27,130),(79,74),(100,27),(118,86),(172,111),(105,125),(99,161)],c)
        elif v==1:g([(40,128),(47,77),(69,42),(93,77),(140,47),(160,115),(147,156),(54,156)],c);e((77,108,87,118),INK);e((118,108,128,118),INK)
        elif v==2:g([(25,112),(175,112),(145,157),(54,157)],c);g([(59,109),(100,36),(145,109)],CREAM)
        else:g([(24,104),(76,71),(108,30),(119,80),(170,70),(128,118),(79,154)],c)
        l([(76,71),(119,80),(79,154 if v==3 else 125)],INK,2)
    elif k=='vehicle':
        r((28,83,172,145),c,8);e((41,131,75,165),DARK);e((125,131,159,165),DARK)
        if v==0:r((38,61,126,91),TAN);l([(160,85),(180,49)],INK,6)
        else:r((31,46,169,98),GOLD,10)
            
    elif k=='wheel':e((29,29,171,171),DARK);e((49,49,151,151),c);e((86,86,114,114),CREAM)
        
    elif k=='house':g([(29,82),(100,27),(171,82)],RED);r((44,83,156,169),c);r((84,113,116,169),TAN);r((53,97,75,121),CREAM);r((126,97,148,121),CREAM)
    elif k=='drum':r((43,56,157,155),c,14);e((43,42,157,82),CREAM);l([(54,87),(145,142),(145,87),(54,142)],DARK,4);l([(67,24),(109,57)],TAN,6)
    elif k=='pendulum':r((37,30,163,170),TAN);r((49,42,151,158),CREAM);l([(100,52),(125,129)],INK,6);e((106,111,144,149),GOLD)
    elif k=='note':l([(119,42),(119,131)],INK,11);e((67,111,126,159),c);g([(119,42),(159,66),(147,85),(119,68)],c)
    elif k=='triangle':l([(100,30),(32,155),(168,155),(111,49)],GOLD,8);l([(137,136),(179,75)],INK,5);l([(100,30),(100,16)],INK,4)
    elif k=='pig':e((31,61,156,147),c);e((130,87,177,126),TAN);g([(60,62),(71,33),(95,66)],c);e((135,73,145,83),INK);l([(60,145),(60,163)],INK,9);l([(123,145),(123,163)],INK,9);l([(75,71),(110,71)],INK,4);a((16,79,48,110),30,300,INK,4)
    elif k=='sandwich':g([(35,61),(165,61),(165,91),(35,91)],TAN);g([(35,92),(165,92),(151,114),(49,114)],MINT);r((35,113,165,143),GOLD)
    elif k=='earbuds':a((46,60,154,168),0,180,INK,5);l([(46,114),(46,57)],INK,5);l([(154,114),(154,57)],INK,5);e((29,34,63,68),c);e((137,34,171,68),c);l([(100,168),(100,181)],INK,4)
    elif k=='book':g([(31,43),(96,61),(96,170),(31,151)],c);g([(104,61),(169,43),(169,151),(104,170)],CREAM);l([(100,61),(100,170)],INK,5)
        
    elif k=='glasses':e((25,65,92,135),BLUE);e((108,65,175,135),BLUE);l([(92,95),(108,95)],INK,7);l([(25,82),(13,63)],INK,5);l([(175,82),(187,63)],INK,5)
    elif k=='star':
        g([(100+(73 if i%2==0 else 33)*cos(-pi/2+i*pi/5),100+(73 if i%2==0 else 33)*sin(-pi/2+i*pi/5)) for i in range(10)],GOLD)
    elif k=='kite':g([(100,24),(155,85),(100,150),(45,85)],c);l([(100,24),(100,151)],INK,3);l([(45,85),(155,85)],INK,3);l([(100,150),(121,167),(103,181)],RED,5)
    else:raise ValueError(f'No recipe for {k}')
    # Secondary details on select shapes, all are geometry not labels.
    if k=='cushion' and v: 
        for x,y in [(54,80),(93,75),(125,98),(74,126),(142,126)]:e((x-4,y-4,x+4,y+4),CREAM)
    if k in ('glove','hand'):
        for i,x in enumerate((69,86,103,120)):r((x,40+(i%2)*8,x+15,93),c,7)
        l([(70,123),(46,97)],c,16)
    if k=='balance':
        for x in (40,160):l([(x,67),(x-24,116),(x+24,116),(x,67)],INK,3);a((x-26,102,x+26,131),0,180,c,6)
    if k=='calendar':
        for x in (53,85,117,149):
            for y in (91,119,145):r((x-6,y-7,x+5,y+4),c,2)
    if k=='coat':
        for y in (70,90,110,130):e((96,y,104,y+8),GOLD)
    if k=='ruler':
        for x in range(32,174,10):l([(x,78),(x,88+(x%20==12)*7)],INK,2)
    if k=='light' and v==3:
        for x in (75,100,125):a((x-15,48,x+15,153),90,270,TAN,2)
    if k=='podium' and v:r((31,117,70,161),GOLD);r((130,117,169,161),GOLD)
    if k=='wedge' and v:l([(62,137),(153,80)],GOLD,8)
    if k=='vehicle' and v:
        for x in (44,72,100,128):r((x,54,x+20,78),BLUE,2)
    if k=='wheel':
        for n in range(6):
            t=n*tau/6;l([(100+16*cos(t),100+16*sin(t)),(100+48*cos(t),100+48*sin(t))],INK,3)
    if k=='book':
        for y in (82,102,122,142):l([(115,y),(155,y-10)],TAN,2)
    return im.resize((size,size),Image.Resampling.LANCZOS)

def background(asset,size=(270,480)):
    p=asset['params'];w,h=size
    im=Image.new('RGB',(270,480),p['wall']);d=ImageDraw.Draw(im)
    d.rectangle((0,298,270,480),fill=p['floor']);d.rectangle((0,284,270,298),fill=p['trim'])
    d.polygon([(0,0),(142,0),(270,274),(122,274)],fill='#fff9ec')
    layout=p['layout']
    if layout in ('gym','hall','rest'):
        for x in (20,112,204):d.rounded_rectangle((x,62,x+48,209),18,outline=p['trim'],width=3)
    elif layout in ('lab','workshop','craft','shelf'):
        for y in (92,177,252):
            d.rectangle((12,y,258,y+7),fill=p['trim'])
            for x in range(25,245,44):d.rectangle((x,y-26,x+28,y-5),outline=p['trim'],width=2)
    elif layout in ('course','puzzle'):
        for y in (76,135,194,253):
            for x in range(22,260,49):d.rectangle((x,y-35,x+33,y),outline=p['trim'],width=2)
    else:
        for i in range(6):d.arc((24+i*12,67+i*10,248-i*12,252-i*10),200,344,fill=p['trim'],width=3)
    d.polygon([(54,310),(216,310),(249,414),(20,414)],fill=p['wall'],outline=p['trim'],width=3)
    for x in range(-100,500,80):d.line((x,480,135+(x-135)*.35,299),fill=p['trim'],width=1)
    return im.resize(size,Image.Resampling.LANCZOS)

def pose(asset,t):
    ks=asset['params']['tracks'];t=min(1,max(0,t))
    if t==0:return list(ks[0][1])
    if t==1:return list(ks[-1][1])
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b:
            q=(t-a)/(b-a);q=q*q*(3-2*q);return [x+(y-x)*q for x,y in zip(u,v)]
    return ks[-1][1]
def character(asset,channels=None,size=256):
    p=asset['params'];ch=channels or [0,0,0,-30,5,30,5,-22,0,22,0]
    dx,dy,lean,lhx,lhy,rhx,rhy,lfx,lfy,rfx,rfy=ch
    im=Image.new('RGBA',(256,256));d,r,e,g,l,a=_drawing(im);body=p['body'];accent=p['accent'];skin=p['skin']
    # Rig points in a stable neutral coordinate system; elbow/knee midpoint bend.
    hx=128+dx;hip=(hx,146+dy);chest=(hx+lean,146+dy-57*p['height']);head=(chest[0],chest[1]-24)
    feet=[(128+lfx,205+lfy),(128+rfx,205+rfy)]
    hands=[(chest[0]+lhx,chest[1]+lhy+12),(chest[0]+rhx,chest[1]+rhy+12)]
    for end,side in zip(feet,(-1,1)):
        knee=((hip[0]+end[0])/2+side*8,(hip[1]+end[1])/2);l([hip,knee,end],body,9);l([end,(end[0]+side*12,end[1])],skin,7)
    for end,side in zip(hands,(-1,1)):
        elbow=((chest[0]+end[0])/2+side*7,(chest[1]+end[1])/2+7);l([chest,elbow,end],body,9);e((end[0]-4,end[1]-4,end[0]+4,end[1]+4),skin)
    l([hip,chest],body,16);l([(hip[0]-9,hip[1]-4),(hip[0]+9,hip[1]-4)],accent,5)
    x,y=head;bb=(x-19,y-20,x+19,y+20)
    if p['head']=='round':e(bb,body)
    else:r(bb,body,10)
    l([(x-11,y-12),(x+9,y-12)],accent,4);e((x+5,y-4,x+15,y+7),skin);e((x+10,y-1,x+14,y+3),INK)
    return im.resize((size,size),Image.Resampling.LANCZOS)

def vfx(asset,t,size=256):
    p=asset['params'];effect=p['effect'];c=p['color'];n=p['count'];t=min(1,max(0,t))
    im=Image.new('RGBA',(200,200));d,r,e,g,l,a=_drawing(im)
    radius=20+55*t
    if effect in ('ring','ripple','pulse','glow','focus'):
        count={'ring':2,'ripple':3,'pulse':1,'glow':4,'focus':2}[effect]
        for j in range(count):
            rad=radius-j*10
            if rad>3:a((100-rad,100-rad,100+rad,100+rad),0 if effect!='focus' else 35,360 if effect!='focus' else 325,c,4 if effect!='glow' else 8)
    elif effect in ('spark','dust','splash','pop','confetti','drip'):
        for i in range(n):
            q=i*tau/n;rad=radius*(.5+.5*(i%3)/2);x=100+rad*cos(q);y=100+rad*sin(q)+(28*t if effect in ('splash','drip') else 0)
            if effect=='spark':l([(x-7,y),(x+7,y)],c,3);l([(x,y-7),(x,y+7)],GOLD,3)
            elif effect=='confetti':g([(x-4,y-7),(x+6,y-4),(x+4,y+7),(x-6,y+4)],PALETTE[i%8])
            elif effect=='dust':e((x-8,y-5,x+8,y+5),CREAM)
            elif effect in ('splash','drip'):g([(x,y-10),(x-5,y),(x,y+8),(x+5,y)],BLUE)
            else:e((x-4,y-4,x+4,y+4),c)
    elif effect in ('speed-lines','trail','air-flow','stretch','wipe'):
        for i in range(n):
            y=35+i*125/max(1,n-1);x=28+int(30*t)+i%3*12
            if effect=='air-flow':l([(x,y),(x+35,y-8),(x+85,y+8),(x+120,y)],c,3)
            elif effect=='wipe':r((x,y,x+55+int(t*45),y+8),c,4)
            elif effect=='stretch':l([(x,y),(x+30,y+8),(x+90,y)],c,4)
            else:l([(x,y),(x+55+int(t*30),y)],c,3+i%3)
    elif effect in ('swirl','wave'):
        for i in range(n):
            q=i*tau/n+t*tau;x=100+radius*cos(q);y=100+radius*sin(q)
            if effect=='swirl':a((x-17,y-17,x+17,y+17),0,270,c,4)
            else:l([(25+i*145/n,100+sin(q)*25),(25+(i+1)*145/n,100+sin(q+tau/n)*25)],c,5)
    elif effect=='freeze':
        for i in range(6):
            q=i*tau/6;u=(100+radius*cos(q),100+radius*sin(q));l([(100,100),u],BLUE,4)
    elif effect=='shadow':
        dx=round(-12+24*t);e((45+dx,85,155+dx,135),DARK);e((79+dx,28,121+dx,68),DARK);l([(100+dx,65),(100+dx,121),(67+dx,163)],DARK,9);l([(100+dx,121),(134+dx,163)],DARK,9)
    else:raise ValueError(effect)
    return im.resize((size,size),Image.Resampling.LANCZOS)
def synth(asset,sr=48000):
    p=asset['params'];n=round(p['duration']*sr);rng=random.Random(p['seed']);out=[];last=0.0
    for i in range(n):
        t=i/sr;u=i/max(1,n-1);phase=tau*(p['frequency']*t+(p['end_frequency']-p['frequency'])*t*t/(2*p['duration']))
        if p['wave']=='noise':
            last=.62*last+.38*rng.uniform(-1,1);s=last
        elif p['wave']=='triangle':s=2/pi*__import__('math').asin(sin(phase))
        else:s=sin(phase)+.17*sin(1.51*phase);s/=1.17
        env=min(1,t/.007)*(1-u)**1.65;out.append(round(32767*p['gain']*env*s))
    return out

def render(asset,t=.53,size=256):
    k=asset['kind']
    if k=='prop':return prop(asset,size)
    if k=='background':return background(asset,(round(size*9/16),size))
    if k=='character':return character(asset,size=size)
    if k=='motion':return character(catalog()[0],pose(asset,t),size)
    if k=='vfx':return vfx(asset,t,size)
    if k=='sfx':
        samples=synth(asset,16000);im=Image.new('RGB',(size,size),CREAM);d=ImageDraw.Draw(im);mid=size/2
        d.line((8,mid,size-8,mid),fill=TAN,width=2)
        pts=[(8+(size-16)*i/(size-16),mid-samples[round((len(samples)-1)*i/(size-16))]*size/13500) for i in range(size-15)]
        d.line(pts,fill=INK,width=2);return im
    raise ValueError(k)
def write_wav(asset,path,sr=48000):
    pcm=synth(asset,sr)
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,sr,len(pcm),'NONE','not compressed'));w.writeframes(struct.pack(f'<{len(pcm)}h',*pcm))
