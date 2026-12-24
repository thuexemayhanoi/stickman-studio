"""The Blue Curtain. English film from historical/films/WW2-05.film.txt. Played as a detective story: the audience sees both halves of the room, Mr Blum only sees his own."""
import inspect
import textwrap

from ...assets.bg import batch_06 as bg6
from ...assets.chr import batch_05 as chr5
from ...core.registry import asset
from ..kit import CRANE_DOWN, CRANE_UP, PULL, PUSH, SLIDE, Sc, film as make

BLUE = '#4f6a94'


def _room():
    """The attic of HC-BG-094 with two new switches: may (the painted sewing machine is there) and dai (0..1, how much of the curtain is left)."""
    src = textwrap.dedent(inspect.getsource(bg6.phong_rem))
    src = src[src.index('def phong_rem'):]
    for a, b in ((", gio='chieu'):", ", gio='chieu', may=True, dai=1.):"),
                 ('        # giường và vali, giá sách\n', '        may_giu()\n        # giường và vali, giá sách\n'),
                 ('        # máy khâu đạp chân\n', '        may_tam()\n'),
                 ('b0, b1 = lerp(842, 890, u), lerp(842, 890, v)', 'b0, b1 = y0 + 14 + (lerp(842, 890, u) - y0 - 14) * dai, y1 + 14 + (lerp(842, 890, v) - y1 - 14) * dai'),
                 ("if rem_ == 'day' or x < 950:", "if y + h < 60 + 820 * dai:")):
        assert src.count(a) == 1, a
        src = src.replace(a, b)
    i, j = src.index('        may_tam()\n'), src.index('        may_giu()\n')
    block = src[i + len('        may_tam()\n'):j]
    src = src[:i] + '        if may:\n' + textwrap.indent(block, '    ') + src[j + len('        may_giu()\n'):]
    space = dict(vars(bg6))
    exec(src, space)
    return space['phong_rem']


asset('HC-BG-971', 'The attic room: the curtain can be shorter, the sewing machine can be gone', era='WW2', basis='HC-BG-094')(_room())


@asset('HC-CHR-971', 'The Viennese tailor without his coat', era='WW2', base='HC-MOT-002', basis='HC-CHR-119, shirt sleeves and waistcoat')
def blum_shirt():
    s = chr5._blum(0)
    s.update(sleeve='#e6dfce', wear=[*chr5.so_mi('#5a4c58', nguc=.056, eo=.050, hong=.052, cuc='#c9b07c', co=False, lung=None), ('collar', chr5.P.lapel, dict(c='#5a4c58', inner='#efe8da', depth=.30)), *[q for q in s['wear'] if q[1] in (chr5.P.tie, chr5.D.thuoc_day, chr5.P.cap_hair, chr5.M.ria, chr5._mu_homburg)]])
    return s


@asset('HC-CHR-972', 'The Viennese tailor in a coat made of blue curtain', era='WW2', base='HC-MOT-002', basis='HC-CHR-119 in curtain cloth')
def blum_blue():
    s = chr5._blum(0)
    s.update(sleeve=BLUE, wear=[*chr5.ao_khoac(BLUE, inner='#efe8da', dai=.30, nguc=.060, eo=.054, hong=.058, loe=.086, ve=.36, cuc='#c9a24e', n=3, nep=1), *[q for q in s['wear'] if q[1] in (chr5.P.tie, chr5.D.thuoc_day, chr5.P.cap_hair, chr5.M.ria, chr5._mu_homburg)]])
    return s


@asset('HC-CHR-973', "The rickshaw man's wife: padded jacket with a patch, hair in a low bun", era='WW2', base='HC-MOT-001', basis='working women of the Shanghai lanes in the 1940s: side-fastened cotton jacket, wide trousers, cloth shoes')
def mrs_shen():
    c, k = '#7a5563', '#17141a'
    return dict(build=chr5.ng(chr5.NU, h=.94, head=.120, neck=.036, shoulder=.060, hip=.060, jaw=.72, eye=.98, age=.2), skin='#ecc094', blush='#dc7a60', lash=True, sleeve=c, cuff=1.3, trouser='#3e4a5c', shoe='#26242c', hair_c=k, gait='HC-MOT-017',
                wear=[*chr5.hai_quan('#3e4a5c', b=1.3, w0=1.6, w1=1.6), *chr5.ao_ngan(c, vien='#c9a45a', dai=.12, nguc=.062, eo=.056, hong=.060, loe=.070, co='cheo'), ('skirt', chr5.P.pockets, dict(c='#b98a5a', at=((-.02, .034),), w=.040, h=.040)),
                      ('hair_back', chr5.P.bun, dict(c=k, x=-.90, y=-.10, r=.38)), ('hair', chr5.P.cap_hair, dict(c=k, line=50, part=.4))])


@asset('HC-PRP-973', 'A long blue coat on a tailor dummy, one sleeve missing', era='WW2', basis='generic coat in the curtain cloth of HC-PRP-095', w=190, h=330)
def coat(g, tay=1):
    """Origin on the floor under the stand. tay: number of sleeves (1 or 2)."""
    d, l = '#38507a', '#6d8ab4'
    g.line([(0, 0), (0, -120)], 9, '#6d4a34')
    g.line([(-34, 0), (34, 0)], 9, '#6d4a34')
    if tay > 1:
        g.poly([(44, -290), (72, -268), (86, -170), (62, -164), (40, -240)], d, width=2.8, smooth=False)
    g.poly([(-24, -306), (24, -306), (54, -286), (42, -190), (66, -58), (-66, -58), (-42, -190), (-54, -286)], BLUE, width=3, smooth=False)
    g.poly([(-24, -306), (0, -238), (24, -306), (12, -312), (-12, -312)], '#efe8da', width=2.2, smooth=False)
    g.poly([(-26, -306), (-40, -270), (-22, -262), (0, -226), (-2, -240)], l, width=2.2, smooth=False)
    g.poly([(26, -306), (40, -270), (22, -262), (0, -226), (2, -240)], l, width=2.2, smooth=False)
    g.line([(0, -226), (0, -60)], 2.4, d)
    for y in (-206, -172, -138):
        g.ellipse(9, y, 4.5, 4.5, '#c9a24e')
    for x in (-34, 34):
        g.line([(x - 12, -140), (x + 12, -140)], 3, d)
    if tay:
        g.poly([(-44, -290), (-72, -268), (-86, -170), (-62, -164), (-40, -240)], l, width=2.8, smooth=False)


CHR = {k: f'HC-CHR-{n:03d}' for k, n in dict(BLUM=119, SHIRT=971, COAT=972, SHEN=120, MEI=121, LOTTE=105, FRANZI=135, FENG=973, GRAN=139, LORD=148, PAWN=158, GUARD=8).items()}
V = dict(BLUM='EN-05', SHEN='EN-12', MEI='EN-28', LOTTE='EN-19', FRANZI='EN-30', FENG='EN-21', GRAN='EN-27', LORD='EN-03', PAWN='EN-08')
SET = dict(GRAN='3', PAWN='1')
LISTEN, SEW = 'HC-MOT-112', 'HC-MOT-111'
MACHINE, SHAW = 'HC-PRP-094', 'HC-PRP-096'
SEWING, WIND, RAIN, STEPS, SLIPPER, STOVE, LANE, BIRDS, KNIFE, SCISSORS, CLOCK, NIGHT, BUZZ, CHALK, WOOD, WHEEL, DOOR, SEA = (
    'HC-SFX-089', *(f'HC-SFX-{n:03d}' for n in (2, 105, 38, 40, 128, 158, 112, 6, 136, 20, 21, 63, 144, 139, 168, 165, 167)))
DUET, LOW, BED, SAD, WARM, LIGHT, END, CLUE = 'HC-MUS-048', 'HC-MUS-067', 'HC-MUS-066', 'HC-MUS-069', 'HC-MUS-020', 'HC-MUS-068', 'HC-MUS-070', 'HC-MUS-019'
CHINESE = ['HC-CHR-973', 'HC-CHR-120', 'HC-CHR-108', 'HC-CHR-107']
REFUGEES = ['HC-CHR-097', 'HC-CHR-012', 'HC-CHR-105', 'HC-CHR-057', 'HC-CHR-040']


class S(Sc):
    def shot(self, *a, do=(), **k):
        if not getattr(self, 'picked', False):
            self.picked = True
            do = [*((-1, q, 'set', {'kieu': SET[q]}, dict(fade=.01)) for q in self.d['cast'] if q in SET), *do]
        return super().shot(*a, do=do, **k)

    def put(self, key, x, face=1, base='stand', chr=None, **k):
        if key == 'FRANZI':
            k.setdefault('scale', 1.12)
        return self.who(key, CHR[chr or key], x, face, base, V.get(key), **k)


def attic(id, title, look, dai=1., may=False, gio='chieu', bare=False):
    s = S(id, title, 'HC-BG-971', look, 'room', bg_opts=dict(dai=dai, may=may, gio=gio, rem_='day' if dai else 'khong', trong_=bare))
    return s


def lane(id, title, look, gio='ngay', **o):
    return S(id, title, 'HC-BG-095', look, 'yard', bg_opts=dict(gio=gio, **o))


def s1():
    s = attic('S1', 'Both sides of the cloth', 'ww1_lan_dem', .72, may=False, gio='dem')
    s.put('BLUM', 690, 1, LISTEN, chr='SHIRT')
    s.put('LOTTE', 470, 1)
    s.put('SHEN', 1200, -1)
    s.put('FENG', 1420, -1)
    s.tell('In the war, two families shared a room in Shanghai, with a blue curtain down the middle. For more than two years, neither side could see what the other side was doing.', 'WS', at=(960, 560, 1.06), cam=PUSH)
    s.tell('That was a pity. They were both up to something.', 'CU', on='BLUM', do=[(1.6, 'BLUM', 'emo', 'HC-MOT-061')], post=.6)
    s.tell('And every month, somebody was making the curtain shorter.', 'AT', at=(960, 640, 2.3), sfx=[(.6, SCISSORS, 0), (2., SCISSORS, 0)], post=.9)
    s.shot('WS', at=(960, 560, 1.06), dur=4.2)
    s.card('THE BLUE CURTAIN', 'A story of the Second World War', 'S3+.2', 'E-.2')
    s.amb(NIGHT, -6).amb(RAIN, -10)
    s.music(DUET, -3, fade_in=1.)
    return s.cut('curtain')


def s2():
    s = attic('S2', 'A line on the floor', 'cq_som_mai', 0, bare=True)
    s.put('LORD', 960, -1)
    s.put('BLUM', 620, 1)
    s.put('LOTTE', 440, 1)
    s.put('FRANZI', 300, 1)
    s.put('SHEN', 1300, -1)
    s.put('FENG', 1490, -1)
    s.put('MEI', 1640, -1)
    s.tell(['Spring, 1943. Sixteen thousand refugees, most of them Jews from Germany and Austria, had been ordered to move into one small part of the city.', 'A hundred thousand Chinese people were living there already. It was going to be a squeeze.'], 'WS', at=(960, 600, 1.12), cam=SLIDE, sfx=[(1., CHALK, 1), (2.6, CHALK, 1)])
    s.talk(('LORD', 'One stove for everybody. One tap for everybody. The noise is free.', dict(emo='smile', to='SHEN')),
           ('LORD', 'That half is yours. This half is yours. Everybody gets a window.', dict(emo='smile', to='BLUM')),
           ('BLUM', 'Which one opens?', dict(emo='doubt', to='LORD')),
           ('LORD', 'Theirs.', dict(emo='smile', to='BLUM', post=.7)), wide='MS', over=False)
    s.tell(['Neither family spoke one word of the other one\'s language. You will understand all of them. They did not.'], 'WS', at=(960, 600, 1.12), do=[(1., 'BLUM', 'gesture', 'HC-MOT-044'), (2.2, 'SHEN', 'gesture', 'HC-MOT-038')], post=.8)
    s.amb(LANE, -8)
    s.music(LIGHT, -6, fade_in=1., t1='S3')
    return s


def s3():
    s = lane('S3', 'Forty kilos', 'cq_som_mai')
    s.prop(MACHINE, 960, z=-2, vai_=False, dap=0)
    s.put('BLUM', 760, 1)
    s.put('SHEN', 1180, -1)
    s.put('FRANZI', 1420, -1)
    s.tell(['Mr Blum had been a tailor in Vienna. He had brought one thing with him that mattered. It weighed forty kilos, and it did not want to go up the stairs.'], 'WS', at=(1040, 620, 1.3), cam=PUSH, sfx=[(4., WOOD, 0)])
    s.talk(('BLUM', 'Left! No, left!', dict(emo='angry')),
           ('SHEN', 'Right a bit. Right!', dict(emo='angry')),
           ('FRANZI', 'Papa. You are both saying the same direction.', dict(emo='calm', to='BLUM', post=.6)), wide=None)
    s.tell('They could not see each other\'s faces, because there was a sewing machine in the way. That is more or less how it went on.', 'WS', at=(980, 660, 1.6), do=[(0, 'BLUM', 'gesture', 'HC-MOT-191'), (0, 'SHEN', 'gesture', 'HC-MOT-191')], post=.8)
    s.amb(LANE, -4)
    s.music(LIGHT, -6)
    return s.cut('door')


def s4():
    s = attic('S4', 'Theatre', 'cq_dem_vay', 0, gio='dem', bare=True)
    s.vfx('HC-VFX-054', 1080, 884, z=-5, vai=BLUE, w=1100, sang=.5)
    s.put('LOTTE', 470, 1)
    s.put('BLUM', 300, 1)
    s.tell('At night, when the lamps were lit, each family became a puppet show for the other one.', 'WS', at=(960, 560, 1.05), cam=PUSH, post=.6)
    s.shot('AT', at=(1080, 610, 1.5), lines=[('GRAN', 'That thin foreigner sews all night. He looks like a grasshopper.', dict(wait=.5, space='room'))], post=.6)
    s.talk(('LOTTE', 'The old lady is fanning herself again. In March.', dict(emo='doubt', to='BLUM')),
           ('BLUM', 'She is not fanning herself. She is fanning us away.', dict(emo='firm', to='LOTTE', post=1.)), wide=None)
    s.amb(SEWING, -4).amb(NIGHT, -8)
    s.music(DUET, -6, fade_in=1.5)
    return s.cut('curtain')


def s5():
    s = attic('S5', 'Thread', 'cq_som_mai', 1., may=True)
    s.put('FRANZI', 810, 1, 'sit_floor')
    s.put('MEI', 1110, -1, 'sit_floor')
    s.talk(('MEI', 'Xian. Red one. Please.', dict(emo='smile', say='Shyen. Red one. Please.')),
           ('FRANZI', 'Xian? Oh. Thread. Faden.', dict(emo='doubt', say='Shyen? Oh. Thread. Fahden.')),
           ('MEI', "Faden? That's not a word. That's a noise.", dict(emo='smile', tone='laugh', say="Fahden? That's not a word. That's a noise.")),
           ('FRANZI', 'How old are you?', dict(emo='smile')),
           ('MEI', 'Six. I can go under.', dict(emo='HC-MOT-240', post=.4)), wide='MS')
    s.tell(['The children learned each other\'s language in about three weeks.', 'The grown-ups did not. They had a curtain. They did not think that they needed it.'], 'WS', at=(960, 660, 1.4), cam=PULL,
           do=[(.4, 'MEI', 'move', 940, dict(dur=1.6, gait='HC-MOT-022')), (2.4, 'MEI', 'gesture', 'HC-MOT-200')], post=.8)
    s.amb(SEWING, -7).amb(BIRDS, -7)
    s.music(WARM, -5, fade_in=1.)
    return s.cut('door')


def s6():
    s = S('S6', 'Three hours', 'HC-BG-006', 'ww1_van_phong', 'hall', bg_opts=dict(mo=1, nguoi=True))
    s.put('BLUM', 'quay', 1)
    s.crowd(REFUGEES, 7, 120, 900, 850, 890, ['HC-MOT-010', 'HC-MOT-001', 'HC-MOT-003'], faces=1, seed=4, emo=['HC-MOT-060', 'HC-MOT-064'], dim=.12, s0=.92)
    s.tell(['To leave the district you needed a pass. You could wait for one all day.', 'Mr Blum had a suit to deliver on the far side of the river. They gave him three hours to get there and back.'], 'WS', at=(840, 600, 1.15), cam=SLIDE, sfx=[(8., 'HC-SFX-007', 2)], post=.3)
    s.tell('The river was two hours away on foot. Mr Blum was good at sums. He started to run.', 'MCU', on='BLUM', do=[(.2, 'BLUM', 'emo', 'HC-MOT-061'), (2.6, 'BLUM', 'emo', 'HC-MOT-058'), (3.2, 'BLUM', 'face', -1)], post=.5)
    s.amb(CLOCK, -4).amb('HC-SFX-031', -7)
    s.music(LIGHT, -6, fade_in=1.)
    return s


def s7():
    s = lane('S7', 'Sit still', 'med_lang_chieu', 'chieu')
    s.prop(SHAW, 860, z=2, scale=1.25, nang=1, mui=0, to=False)
    s.put('BLUM', 850, 1, 'sit_table', y=790, z=0)
    s.put('SHEN', 1190, 1)
    s.put('FRANZI', 1440, -1)
    s.tell('Mr Shen from behind the curtain pulled a rickshaw. He saw his neighbour running, and he stopped.', 'WS', at=(1040, 640, 1.35), cam=PUSH, sfx=[(1., WHEEL, 0)])
    s.talk(('BLUM', 'Shall I get down, and run as well?', dict(emo='worried', to='SHEN')),
           ('SHEN', 'What does he want?', dict(emo='doubt', to='FRANZI')),
           ('FRANZI', 'He wants to push.', dict(emo='calm', to='SHEN')),
           ('SHEN', 'Tell him to sit still. He is heavier when he is sorry.', dict(emo='firm', to='FRANZI', post=.7)), wide=None, over=False)
    s.tell('He would not take any money for it. Mr Blum thought about that for several days. He decided that it was suspicious.', 'MCU', on='BLUM', do=[(0, 'BLUM', 'look', (1300, 620)), (3.4, 'BLUM', 'emo', 'HC-MOT-061')], post=.9)
    s.amb(LANE, -4)
    s.music(DUET, -6, t0='S1', fade_in=1.)
    return s.cut('ink')


def s8():
    s = attic('S8', 'A good interpreter', 'ww1_lan_dem', .95, may=True, gio='dem')
    s.put('LOTTE', 1080, 1)
    s.put('FENG', 1410, -1)
    s.put('FRANZI', 1610, -1)
    s.tell('There was one stove for the two families. Lotte was looking for paprika. She found something else that was red.', 'WS', at=(1280, 640, 1.4), cam=PUSH, sfx=[(1., STOVE, 0)])
    s.talk(('LOTTE', 'Is it good?', dict(emo='smile', to='FENG')),
           ('FENG', 'I cannot feel my face.', dict(emo='HC-MOT-229', to='FRANZI')),
           ('FRANZI', 'She says that it is delicious.', dict(emo='calm', to='LOTTE')),
           ('FENG', 'This child is an excellent interpreter.', dict(emo='tears', to='LOTTE', post=.9)), wide=None)
    s.amb(STOVE, -3)
    s.music(LIGHT, -6, t0='S1')
    return s


def s9():
    s = attic('S9', 'Too quiet to sleep', 'cq_dem_vay', .93, may=True, gio='dem')
    s.put('BLUM', 700, -1, 'HC-MOT-133')
    s.prop('HC-PRP-006', 700, z=-5)
    s.put('SHEN', 1250, -1, 'squat')
    s.put('FENG', 1450, -1)
    s.tell(['That winter nobody was buying suits, and there was no cloth to make them from. The machine stopped.', 'It turned out that people had got used to it.'], 'WS', at=(960, 600, 1.16), cam=PUSH)
    s.talk(('SHEN', "Why isn't it making its noise?", dict(emo='worried')),
           ('FENG', 'They have run out of cloth.', dict(emo='sad')),
           ('SHEN', 'How is a man supposed to sleep in this silence?', dict(emo='tired', post=1.)), wide=None)
    s.amb(WIND, -2).amb(CLOCK, -6)
    return s.cut('snow')


def s10():
    s = attic('S10', 'Spring comes early', 'cq_dem_vay', .9, may=True, gio='dem')
    s.put('BLUM', 760, -1, chr='SHIRT')
    s.put('LOTTE', 470, 1)
    s.put('GRAN', 1330, -1, 'sit_table')
    s.prop('HC-PRP-006', 1330, z=-5)
    s.prop('HC-PRP-087', 850, z=4, scale=.55, lua_=0., phen=False, bat=0, vung=False)
    s.tell('In January 1944 he came home with an enormous pot of porridge, and without his coat.', 'WS', at=(900, 620, 1.25), cam=PUSH)
    s.talk(('LOTTE', 'Where is your coat?', dict(emo='worried')),
           ('BLUM', 'It is warm out. Spring comes early here.', dict(emo='HC-MOT-229')),
           ('LOTTE', 'That is porridge for ten people.', dict(emo='doubt')),
           ('BLUM', 'They measured it wrong.', dict(emo='HC-MOT-232', post=.4)), wide=None)
    s.tell('He put half of it in another pot, and pushed that one under the curtain with his foot. Then he looked at the ceiling.', 'MS', on='BLUM', do=[(.6, 'BLUM', 'face', 1), (3.6, 'BLUM', 'gesture', 'HC-MOT-039')], sfx=[(2.6, WOOD, -2)], post=.5)
    s.shot('MCU', on='GRAN', lines=[('GRAN', 'The grasshopper has sold his wings.', dict(wait=.5, tone='quiet'))], do=[(0, 'GRAN', 'look', (960, 700)), ('L0', 'GRAN', 'emo', 'HC-MOT-062')], post=1.2)
    s.amb(WIND, -3)
    s.music(SAD, -6, t0='S5', fade_in=2.)
    return s.cut('curtain')


def s11():
    s = attic('S11', 'As much as a house', 'cq_dem_vay', 0, gio='dem', bare=True)
    s.prop('HC-PRP-095', 1080, 890, z=-5, scale=1.7, do_dai=2, den=1., bong='me', cot=False)
    s.put('LOTTE', 640, 1, LISTEN)
    s.put('FRANZI', 420, 1)
    s.tell(['In March there was a fever in the lanes, the kind that goes to the head. It took more than a thousand people that year.', 'Little Mei had been lying down for two days. On the curtain, her mother bent over and did not straighten up again.'], 'WS', at=(900, 610, 1.18), cam=PUSH)
    s.talk(('FRANZI', 'Mama. There is a medicine for it. Mr Shen has asked. It costs as much as a house.', dict(emo='worried', to='LOTTE')),
           ('LOTTE', 'What else costs as much as a house?', dict(emo='worried', to='FRANZI', tone='quiet')),
           ('FRANZI', "Nothing. Nothing that we've got.", dict(emo='sad', to='LOTTE', post=.5)), wide=None)
    s.shot('CU', on='LOTTE', dur=3.4, do=[(.2, 'LOTTE', 'base', 'HC-MOT-016'), (.3, 'LOTTE', 'look', (300, 700)), (1.8, 'LOTTE', 'emo', 'HC-MOT-063')])
    s.amb(CLOCK, -4).amb(WIND, -7)
    s.music(LOW, -4, fade_in=2.)
    return s.cut('ink')


def s12():
    s = attic('S12', 'Forty kilos, again', 'cq_som_mai', .9)
    s.put('BLUM', 480, -1, chr='SHIRT')
    s.put('LOTTE', 790, -1)
    s.put('FRANZI', 180, 1)
    s.tell('Two mornings later, Mr Blum woke up, and his sewing machine was gone.', 'WS', at=(620, 620, 1.35), cam=PUSH, post=.8)
    s.talk(('BLUM', 'Forty kilos! Who carries forty kilos down the stairs without me hearing it?', dict(emo='angry', to='LOTTE')),
           ('LOTTE', 'You were asleep.', dict(emo='worried', to='BLUM', tone='quiet')),
           ('BLUM', 'I have not been asleep since 1938.', dict(emo='firm', to='LOTTE', post=.6)), wide=None)
    s.tell(['His wife looked at the floor. His daughter looked at the ceiling. He did not notice either of them.', 'He was a tailor, not a detective. But that was about to change.'], 'WS', at=(560, 620, 1.35),
           do=[(.4, 'LOTTE', 'look', (760, 890)), (1.8, 'FRANZI', 'look', (260, 100)), (5.4, 'BLUM', 'gesture', 'HC-MOT-032')], post=.8)
    s.amb(LANE, -9)
    s.music(CLUE, -6, t0='S4', fade_in=1.)
    return s


def s13():
    s = attic('S13', 'The first suspect', 'cq_som_mai', .85)
    s.put('BLUM', 700, 1, chr='SHIRT')
    s.put('FRANZI', 470, 1)
    s.put('SHEN', 1240, -1)
    s.tell('There was only one man in the building who could carry that machine. Mr Blum could see his legs.', 'WS', at=(960, 620, 1.2), cam=PUSH, sfx=[(4., SLIPPER, 2)])
    s.shot('AT', at=(1150, 830, 2.5), dur=1.8)
    s.talk(('BLUM', 'Ask him where he was last night.', dict(emo='angry', to='FRANZI')),
           ('FRANZI', 'I am not translating that.', dict(emo='firm', to='BLUM')),
           ('BLUM', 'Then ask him how he is.', dict(emo='HC-MOT-232', to='FRANZI')),
           ('FRANZI', 'Mr Shen! How are you?', dict(emo='smile', to='SHEN', do=[(0, 'FRANZI', 'look', (1240, 640))])),
           ('SHEN', 'Tired.', dict(emo='tired', to='FRANZI')),
           ('FRANZI', 'He says he is tired.', dict(emo='worried', to='BLUM')),
           ('BLUM', 'Aha.', dict(emo='HC-MOT-225', frame='CU', post=1.)), wide=None, over=False)
    s.amb(LANE, -9)
    s.music(LIGHT, -6, fade_in=1.)
    return s.cut('cloth')


def s14():
    s = attic('S14', 'Purple ink', 'med_lang_chieu', .82)
    s.prop('HC-PRP-012', 1560, 900, z=-6, giay=None)
    s.put('MEI', 1540, -1, 'sit_table', y=850, z=2)
    s.put('FENG', 1330, -1)
    s.put('LOTTE', 1080, 1)
    s.tell(['A week later, Mei sat up in bed, and asked for some red thread.', 'A doctor had come with the medicine. It had been paid for. He would not say who by.'], 'WS', at=(1320, 640, 1.4), cam=PUSH)
    s.talk(('FENG', 'Who paid for it?', dict(emo='worried')),
           ('LOTTE', 'I do not know. Somebody good.', dict(emo='HC-MOT-231')),
           ('FENG', 'Then somebody good has purple ink on her thumb.', dict(emo='tender', wait=.7, post=.8)), wide='MS')
    s.tell(['When you sold something to the pawnshop, you signed for it with your thumb.', 'Lotte put her hand behind her back. Neither of them ever said another word about it. In fact, neither of them had said anything. They had no language to say it in.'], 'CU', on='LOTTE',
           do=[(3.6, 'LOTTE', 'look', (1200, 860)), (6., 'LOTTE', 'look', 'FENG'), (6.6, 'LOTTE', 'emo', 'HC-MOT-238')], post=1.)
    s.amb(BIRDS, -5)
    s.music(DUET, -4, t0='S2', fade_in=2.)
    return s.cut('curtain')


def s15():
    s = attic('S15', 'Mice', 'cq_ngay_gio', .72)
    s.put('BLUM', 790, 1, chr='SHIRT')
    s.put('LOTTE', 500, 1)
    s.tell('In April there was a second mystery. The curtain was shorter.', 'WS', at=(860, 620, 1.3), cam=PUSH, post=.5)
    s.talk(('BLUM', 'Mice.', dict(emo='doubt', do=[(0, 'BLUM', 'look', (960, 640))])),
           ('LOTTE', 'Mice?', dict(emo='doubt')),
           ('BLUM', 'Mice with scissors. Look at this. Perfectly straight, and along the grain. It is a beautiful cut.', dict(emo='surprised')),
           ('LOTTE', 'Is that a compliment?', dict(emo='smile')),
           ('LOTTE', 'You have got a missing machine and a short curtain. Go to sleep.', dict(emo='worried')),
           ('BLUM', 'It is evidence.', dict(emo='firm', post=1.)), wide=None)
    s.amb(LANE, -8).amb(RAIN, -8)
    s.music(CLUE, -6)
    return s.cut('ink')


def s16():
    s = attic('S16', 'The investigation', 'ww1_lan_dem', 0, gio='dem', bare=True)
    s.prop('HC-PRP-095', 1080, 890, z=-5, scale=1.7, do_dai=4, den=1., bong='quat', cot=False)
    s.put('BLUM', 760, 1, chr='SHIRT')
    s.put('FRANZI', 480, 1)
    s.tell('He took the tape measure from round his neck, and he opened an investigation. Every Sunday evening he measured the curtain, and wrote down the number.', 'WS', at=(900, 610, 1.18), cam=PUSH, do=[(3., 'BLUM', 'gesture', 'HC-MOT-030'), (6., 'BLUM', 'gesture', 'HC-MOT-031')], sfx=[(6., 'HC-SFX-145', 2)])
    s.talk(('BLUM', 'Four centimetres since Easter. What do mice want with four centimetres of blue cotton?', dict(emo='doubt', to='FRANZI')),
           ('FRANZI', 'Perhaps they are cold.', dict(emo='worried', to='BLUM', post=.5)), wide=None)
    s.shot('AT', at=(1080, 610, 1.9), lines=[('GRAN', 'Move that lamp a little to the left. The grasshopper has gone all blurry.', dict(wait=.5))], post=.9)
    s.tell('He heard the old lady say something. He asked Franzi what it was. Franzi said that it was about insects.', 'MCU', on='BLUM', do=[(0, 'BLUM', 'look', (1200, 500)), (2.4, 'BLUM', 'look', 'FRANZI'), (4.6, 'BLUM', 'emo', 'HC-MOT-061')], post=.7)
    s.amb(CLOCK, -5).amb(NIGHT, -7)
    s.music(CLUE, -6, fade_in=1.)
    return s


def s17():
    s = attic('S17', 'The third bearing', 'cq_dem_vay', .66, gio='dem')
    s.put('BLUM', 640, 1, 'sit_floor', chr='SHIRT')
    s.put('LOTTE', 380, 1, 'sit_floor')
    s.tell('And then, one night in May, he sat straight up in the dark.', 'WS', at=(560, 660, 1.5), sfx=[(2., SEWING, -3)], post=.5)
    s.talk(('BLUM', 'Listen. The third bearing squeaks. That is my machine.', dict(emo='surprised', tone='quiet')),
           ('LOTTE', 'You are dreaming.', dict(emo='afraid', tone='quiet')),
           ('BLUM', 'That is my machine, Lotte. I know that noise the way I know your cough.', dict(emo='firm', tone='quiet', post=.5)), wide=None)
    s.tell(['What Mr Blum did not know was that his wife had sold the machine.', 'What his wife did not know was how on earth it could be on the other side of the curtain.'], 'CU', on='LOTTE', do=[(0, 'LOTTE', 'look', (960, 700)), (3.4, 'LOTTE', 'emo', 'HC-MOT-059')], post=1.2)
    s.amb(SEWING, -9).amb(NIGHT, -7)
    s.music(CLUE, -5, t0='S4', fade_in=1.)
    return s.cut('lights')


def s18():
    s = lane('S18', 'What colour', 'cq_som_mai')
    s.put('FRANZI', 760, 1)
    s.put('SHEN', 1050, -1, 'HC-MOT-011', hold={'n': 'HC-PRP-018'})
    s.prop(SHAW, 1560, 850, z=-20, scale=.8, nang=1, mui=1, to=False)
    s.who('MAN2', 'HC-CHR-108', 1760, 1, 'stand', y=850, z=-18, scale=.82)
    s.tell('Franzi was collecting mysteries as well. Mr Shen went to work on foot now. He carried other people\'s boxes, and his ankles were swollen.', 'WS', at=(1080, 640, 1.3), cam=SLIDE)
    s.talk(('FRANZI', 'Where is your rickshaw?', dict(emo='doubt')),
           ('SHEN', 'It is being painted.', dict(emo='HC-MOT-231')),
           ('FRANZI', 'What colour?', dict(emo='doubt')),
           ('SHEN', 'Blue.', dict(emo='worried', post=.4)), wide=None)
    s.shot('AT', at=(1600, 740, 2.6), lines=[('FRANZI', 'That man there is pulling a red one. It has got your scratch on it.', dict(wait=.3))], post=.4)
    s.shot('CU', on='SHEN', lines=[('SHEN', 'That is another one that you do not translate.', dict(wait=.8))], do=[(0, 'SHEN', 'look', 'FRANZI'), ('L0', 'SHEN', 'emo', 'HC-MOT-060')], post=1.)
    s.amb(LANE, -3).amb(WHEEL, -8)
    return s


def s19():
    s = attic('S19', 'The iron animal', 'med_lang_chieu', .52)
    s.put('FRANZI', 800, 1, 'sit_floor')
    s.put('MEI', 1110, -1, 'sit_floor')
    s.tell('That summer Mr Blum told Franzi not to talk to the other side any more. So they whispered.', 'WS', at=(960, 660, 1.4), cam=PUSH)
    s.talk(('MEI', 'There is an iron animal under our bed.', dict(emo='HC-MOT-240', tone='quiet')),
           ('FRANZI', 'What sort of animal?', dict(emo='doubt', tone='quiet')),
           ('MEI', 'I do not know. Mama feeds it cloth. Only at night.', dict(emo='worried', tone='quiet')),
           ('FRANZI', 'Do not tell my father.', dict(emo='afraid', tone='quiet')),
           ('MEI', 'Is he scared of animals?', dict(emo='doubt', tone='quiet')),
           ('FRANZI', 'He would be scared of that one.', dict(emo='worried', tone='quiet', post=.9)), wide='MS')
    s.amb(BIRDS, -6)
    s.music(WARM, -5, fade_in=1.)
    return s.cut('snow')


def s20():
    s = attic('S20', 'I only want to see', 'cq_dem_vay', .4, gio='dem')
    s.put('BLUM', 700, 1, 'cold', chr='SHIRT')
    s.put('LOTTE', 450, 1)
    s.tell(['January 1945. There was ice in the washing bowl. Mr Blum still had no coat, and he was still saying that spring was early.', 'He sang in the evenings, to keep warm. On the other side of the curtain, the machine was going faster and faster.'], 'WS', at=(660, 640, 1.4), cam=PUSH, sfx=[(9., SEWING, 1)])
    s.talk(('BLUM', 'That is enough.', dict(emo='angry', do=[('L0', 'BLUM', 'move', 850, dict(dur=1.2, gait='HC-MOT-017'))])),
           ('LOTTE', "Don't. Please.", dict(emo='afraid')),
           ('BLUM', 'I only want to see the face of the person who is sitting at my machine.', dict(emo='firm', post=.3)), wide=None)
    s.shot('AT', at=(920, 500, 1.75), dur=2.4, do=[(.1, 'BLUM', 'gesture', 'HC-MOT-191')], sfx=[(1.4, KNIFE, 4)])
    s.amb(SEWING, -4).amb(WIND, -5)
    s.music(LOW, -4, fade_in=1.5, fade_out=.3)
    return s


def s21():
    s = attic('S21', 'Half a centimetre', 'ww1_lan_dem', 0, gio='dem')
    s.put('BLUM', 780, 1, chr='SHIRT')
    s.put('LOTTE', 480, 1)
    s.put('FRANZI', 280, 1)
    s.prop(MACHINE, 1210, z=2, dap=0, vai_=True)
    s.put('FENG', 1330, -1, 'sit_table', z=1)
    s.prop('HC-PRP-006', 1330, z=-5)
    s.prop('HC-PRP-973', 1050, z=-6, tay=1)
    s.put('SHEN', 1500, -1)
    s.put('GRAN', 1660, -1, 'sit_table')
    s.prop('HC-PRP-006', 1660, z=-5)
    s.put('MEI', 1790, -1)
    s.shot('WS', at=(1000, 600, 1.12), dur=3.6, cam=PULL, do=[(.6, 'FENG', 'gesture', 'HC-MOT-048'), (0, 'FENG', 'look', 'BLUM')], sfx=[(.2, 'HC-SFX-148', 2), (.7, 'HC-SFX-148', 0), (1.3, 'HC-SFX-148', -2)])
    s.tell('For the first time in two years, everybody could see everybody. And next to the machine there was a coat.', 'AT', at=(1080, 700, 1.9), post=.5)
    s.tell('It was a long blue coat, cut from a curtain, in exactly his size. It had one sleeve.', 'CU', on='BLUM', do=[(0, 'BLUM', 'look', (1050, 680)), (1., 'BLUM', 'emo', 'HC-MOT-059')], post=1.2)
    s.shot('MCU', on='BLUM', lines=[('BLUM', 'The left shoulder is out. By half a centimetre.', dict(wait=.7))], do=[(0, 'BLUM', 'look', (1050, 680)), ('L0', 'BLUM', 'emo', 'HC-MOT-229')], post=.2)
    s.shot('CU', on='FRANZI', lines=[('FRANZI', 'Papa!', dict(wait=.1))], do=[(0, 'FRANZI', 'look', 'BLUM'), (0, 'FRANZI', 'emo', 'HC-MOT-058')], post=.2)
    s.shot('CU', on='BLUM', lines=[('BLUM', 'Only half a centimetre. Who took my measurements?', dict(wait=.4, tone='quiet'))], do=[('L0', 'BLUM', 'emo', 'HC-MOT-055'), (0, 'BLUM', 'look', 'FENG')], post=.4)
    s.shot('MCU', on='GRAN', lines=[('GRAN', 'I did. From your shadow. I had two years to get it right.', dict(wait=.5))], do=[(0, 'GRAN', 'look', 'BLUM'), ('L0', 'GRAN', 'emo', 'HC-MOT-062')], post=1.3)
    s.amb(CLOCK, -5).amb(WIND, -8)
    s.music(DUET, -4, t0='S2', fade_in=2.)
    return s.cut('curtain')


def s22():
    s = attic('S22', 'Any more confessions', 'ww1_lan_dem', 0, gio='dem')
    s.put('BLUM', 730, 1, 'sit_floor', chr='SHIRT')
    s.put('LOTTE', 480, 1, 'sit_floor')
    s.put('FRANZI', 930, 1, 'sit_floor')
    s.put('MEI', 1080, -1, 'sit_floor')
    s.put('SHEN', 1300, -1, 'sit_floor')
    s.put('FENG', 1520, -1, 'sit_floor')
    s.tell('They sat down on both sides of the chalk line, with the interpreters in the middle. This time, the interpreters translated everything.', 'WS', at=(980, 660, 1.25), cam=PUSH)
    s.talk(('BLUM', 'Who sold my machine?', dict(emo='firm', to='SHEN')),
           ('LOTTE', 'I did.', dict(emo='afraid', to='BLUM', wait=.7)),
           ('BLUM', 'You?', dict(emo='surprised', to='LOTTE')),
           ('LOTTE', 'For the medicine. I put it in a pram at four in the morning.', dict(emo='sad', to='BLUM', post=.6)),
           ('BLUM', 'And who bought it back?', dict(emo='doubt', to='FRANZI')),
           ('SHEN', 'I did.', dict(emo='worried', to='BLUM', wait=.6)),
           ('MEI', 'With the rickshaw! It was never being painted!', dict(emo='smile', to='BLUM', post=.6)), wide=None, over=False, every=9)
    s.amb('HC-SFX-131', -8)
    return s.cut('ripple')


def s23():
    s = S('S23', 'The pawnshop', 'HC-BG-012', 'ww1_lan_dem', 'store')
    s.put('PAWN', 690, 1)
    s.put('LOTTE', 1070, -1)
    s.put('SHEN', 1070, -1, hidden=True)
    s.prop('HC-PRP-094', 870, 896, z=6, chi=None, vai_=False, dap=0)
    s.prop(SHAW, 1480, z=-4, scale=1.1, flip=True, to=False, t0='S1')
    s.tell('On the Tuesday, Lotte had put her thumb in the ink, and sold it for the price of the medicine.', 'WS', at=(900, 640, 1.4), cam=PUSH, do=[(1.4, 'LOTTE', 'gesture', 'HC-MOT-028'), (5., 'LOTTE', 'emo', 'HC-MOT-054')])
    s.tell('On the Friday, a man had come in about the same machine.', 'WS', at=(1060, 640, 1.3), do=[(0, 'LOTTE', 'hide'), (0, 'SHEN', 'show')], post=.2)
    s.talk(('SHEN', 'The lady who sold it to you. Did she say what it was for?', dict(emo='worried', to='PAWN')),
           ('PAWN', 'Medicine. For a child. I thought it was her own.', dict(emo='sad', to='SHEN', wait=.4, post=.8)),
           ('PAWN', 'It is a rickshaw. It is all you have got. How are you going to work?', dict(emo='worried', to='SHEN')),
           ('SHEN', 'I have got legs.', dict(emo='firm', to='PAWN', wait=.7, post=1.)), wide=None)
    s.amb(CLOCK, -4).amb('HC-SFX-109', -9)
    s.music(SAD, -5, fade_in=1.5)
    return s.cut('ripple')


def s24():
    s = attic('S24', 'It was not spring', 'ww1_lan_dem', 0, gio='dem')
    s.put('BLUM', 730, 1, 'sit_floor', chr='SHIRT')
    s.put('LOTTE', 480, 1, 'sit_floor')
    s.put('FRANZI', 930, 1, 'sit_floor')
    s.put('MEI', 1080, -1, 'sit_floor')
    s.put('SHEN', 1300, -1, 'sit_floor')
    s.put('FENG', 1520, -1, 'sit_floor')
    s.put('GRAN', 1720, -1, 'sit_table')
    s.prop('HC-PRP-006', 1720, z=-5)
    s.talk(('BLUM', 'You have had my machine for ten months. Why did you not give it back?', dict(emo='doubt', to='SHEN')),
           ('SHEN', 'You would have asked who sold it.', dict(emo='worried', to='BLUM', wait=.6, post=.6)),
           ('BLUM', 'And the curtain?', dict(emo='tender', to='FENG', tone='quiet')),
           ('FENG', 'That was me. A little every month. I thought nobody would notice.', dict(emo='worried', to='BLUM', wait=.5)),
           ('BLUM', 'It was the only wall in the house.', dict(emo='doubt', to='FENG')),
           ('FENG', 'I never liked that wall.', dict(emo='firm', to='BLUM', wait=.4, post=.7)),
           ('FENG', 'You sold your coat, and gave us half the porridge. And you said that it was spring.', dict(emo='tender', to='BLUM', wait=.5)),
           ('FENG', 'It was not spring.', dict(emo='tears', to='BLUM', frame='CU', wait=.5, post=1.4)), wide='MS', over=False, every=9, group=['BLUM', 'SHEN', 'FENG'])
    s.shot('MCU', on='BLUM', lines=[('BLUM', 'Has anybody got anything else to confess? Quickly, please. I am freezing.', dict(wait=.9))], do=[(0, 'BLUM', 'emo', 'HC-MOT-238'), ('L0', 'BLUM', 'look', None)], post=.4)
    s.shot('MCU', on='GRAN', lines=[('GRAN', 'I do not like his singing.', dict(wait=.6))], do=[(0, 'GRAN', 'look', 'BLUM'), ('L0', 'GRAN', 'emo', 'HC-MOT-232')], post=1.)
    s.amb('HC-SFX-131', -8)
    s.music(DUET, -5, t0='S2', fade_in=2.)
    return s


def s25():
    s = attic('S25', 'The other sleeve', 'ww1_binh_minh', 0)
    s.prop(MACHINE, 960, z=2, dap=1.3, vai_=True)
    s.put('FENG', 1110, -1, 'sit_table', z=1)
    s.prop('HC-PRP-006', 1110, z=-5)
    s.put('BLUM', 760, 1, chr='SHIRT')
    s.put('SHEN', 1390, -1, hold={'n': 'HC-PRP-157'})
    s.tell('They made the second sleeve together, before it got light. There was just enough curtain left. There were two tailors, which is one too many.', 'WS', at=(1040, 640, 1.4), cam=PUSH, sfx=[(1., SEWING, 0)])
    s.talk(('BLUM', 'The shoulder. Let me at least fix the shoulder.', dict(emo='worried', to='FENG')),
           ('FENG', 'The shoulder is right. It is you that has got thinner.', dict(emo='firm', to='BLUM')),
           ('BLUM', 'Then leave it. It will fit next year. I am planning to be fat.', dict(emo='smile', to='FENG', post=1.)), wide=None)
    s.amb(SEWING, -5)
    s.music(DUET, -3, fade_in=1.)
    return s.cut('mist')


def s26():
    s = lane('S26', 'Left', 'ww1_nha_may', phoi=False)
    s.vfx('HC-VFX-016', 960, 60, z=30, h=830, w=1700, hits=(.6, 2.6), strength=1.2)
    s.put('BLUM', 820, 1, chr='COAT')
    s.put('SHEN', 1240, 1)
    s.put('LOTTE', 520, 1)
    s.prop(SHAW, 1000, z=3, scale=1.15, nang=1, mui=0, to=False)
    s.crowd([*CHINESE, *REFUGEES], 9, 1420, 1900, 846, 890, ['HC-MOT-007', 'HC-MOT-009', 'HC-MOT-016'], faces=-1, seed=14, emo=['HC-MOT-057', 'HC-MOT-054'], dim=.2, s0=.88)
    s.tell('Six months later, at noon on the 17th of July 1945, bombs fell on the district.', 'WS', at=(1040, 600, 1.15), cam=SLIDE, sfx=[(.6, BUZZ, 3), (2.6, BUZZ, 1)], post=.5)
    s.tell('Afterwards the whole lane was one big first-aid station. Nobody asked anybody which half they came from. The last piece of the curtain was used up as bandages.', 'WS', at=(1100, 640, 1.35), do=[(0, 'LOTTE', 'emo', 'HC-MOT-057')], post=.3)
    s.talk(('BLUM', 'This time I am running too!', dict(emo='firm', to='SHEN')),
           ('SHEN', 'Links! Left! Left!', dict(emo='firm', to='BLUM')),
           ('LOTTE', 'Cloth! Who has got clean cloth?', dict(emo='worried', to='SHEN', post=.8)), wide=None, over=False)
    s.amb('HC-SFX-031', 0)
    s.music(LOW, -4, t0='S1', fade_in=1.)
    return s.cut('mist')


def s27():
    s = lane('S27', 'In and out', 'med_lang_chieu', 'ngay')
    s.put('BLUM', 700, 1, chr='COAT')
    s.put('FRANZI', 1080, -1)
    s.put('LOTTE', 1300, -1)
    s.crowd([*CHINESE, *REFUGEES], 6, 1450, 1900, 850, 890, ['HC-MOT-016', 'HC-MOT-001'], faces=-1, seed=6, emo=['HC-MOT-052'], dim=.15, s0=.9)
    s.tell('In August the war was over, and nobody asked for passes any more. Mr Blum went out, and came in again. He did it three times.', 'WS', at=(960, 620, 1.2), cam=CRANE_DOWN,
           do=[(2.6, 'BLUM', 'move', 330, dict(dur=2., gait='HC-MOT-024')), (5., 'BLUM', 'move', 760, dict(dur=2., gait='HC-MOT-024'))])
    s.talk(('FRANZI', 'Papa. It is August. Take the coat off.', dict(emo='smile', to='BLUM')),
           ('BLUM', 'Spring comes early here.', dict(emo='smile', to='FRANZI', wait=.5, post=1.)), wide=None)
    s.amb(LANE, -3)
    s.music(LIGHT, -6, fade_in=1.)
    return s.cut('page')


def s28():
    s = attic('S28', 'The window', 'cq_som_mai', 0, bare=True)
    s.prop(MACHINE, 1500, z=-3, dap=0, vai_=False)
    s.put('BLUM', 760, 1, chr='COAT')
    s.put('LOTTE', 600, 1)
    s.put('FENG', 1290, -1)
    s.put('SHEN', 1080, -1)
    s.tell('When the Blums had their papers for the ship, the two families stood on the chalk line, and argued about who owed what to whom.', 'WS', at=(1000, 620, 1.22), cam=PUSH)
    s.talk(('BLUM', 'The machine stays here. The third bearing squeaks. You have to oil it.', dict(emo='firm', to='FENG')),
           ('FENG', 'I know. I have been listening to it for longer than you have.', dict(emo='HC-MOT-238', to='BLUM', post=.6)), wide=None)
    s.shot('WS', at=(700, 580, 1.35), lines=[('KE', "Mr Shen walked over to the Blums' window, the one that did not open. He gave it a push.", dict(wait=.4))], do=[(.4, 'SHEN', 'move', 470, dict(dur=3., gait='HC-MOT-017')), (3.8, 'SHEN', 'gesture', 'HC-MOT-219'), (0, 'BLUM', 'look', 'SHEN'), (3., 'BLUM', 'face', -1), (4.4, 'BLUM', 'emo', 'HC-MOT-059')], sfx=[(5., DOOR, 3)], post=.6)
    s.shot('MCU', on='SHEN', lines=[('SHEN', 'It is only the paint. Three years. Did you never try it?', dict(wait=.4))], do=[(0, 'SHEN', 'face', 1), (0, 'SHEN', 'look', 'BLUM'), (0, 'SHEN', 'emo', 'HC-MOT-061')], post=1.1)
    s.amb(BIRDS, -4).amb(LANE, -8)
    s.music(WARM, -5, fade_in=1.5)
    return s.cut('door')


def s29():
    s = S('S29', 'Thread', 'HC-BG-009', 'ww1_binh_minh', 'yard', bg_opts=dict(hoi_huong=True))
    s.put('BLUM', 1180, -1, chr='COAT')
    s.put('LOTTE', 1360, -1)
    s.put('FRANZI', 960, -1)
    s.put('MEI', 700, 1)
    s.put('FENG', 500, 1)
    s.put('SHEN', 310, 1)
    s.talk(('MEI', 'Faden.', dict(emo='tears', say='Fahden.', wait=.5)),
           ('FRANZI', 'Xian.', dict(emo='HC-MOT-238', say='Shyen.', wait=.6, post=1.)), wide='MS')
    s.tell(['There was one strip of blue cloth left over. They cut it down the middle, along the grain, and each family kept half.',
            'They wrote to each other for thirty years. The letters were mostly about who still owed whom.'], 'WS', at=(860, 600, 1.12), cam=CRANE_UP, wait=.7, do=[(1., 'BLUM', 'gesture', 'HC-MOT-199'), (2., 'SHEN', 'gesture', 'HC-MOT-199')], post=6.8)
    s.text('THE END', 'E-5', 'E', y=890, size=96, spacing=8, plate=.6)
    s.text('Fictional characters, real history. AI-generated voices.', 'E-4.6', 'E', y=970, size=46, c='#efe2c8')
    s.amb('HC-SFX-111', -4).amb(SEA, -7)
    return s


def film():
    return make('WW2-05', 'The Blue Curtain', [globals()[f's{n}']() for n in range(1, 30)], voices=V,
                names=dict(BLUM='Mr Blum', SHEN='Mr Shen', FENG='Mrs Shen', GRAN='Grandmother', LORD='Landlord', PAWN='Pawnbroker'),
                score=[dict(id=END, t0='S29', t1='S28e', gain=0, fade_in=1.5, fade_out=3.)],
                chapters=[('One room, two families', 'S1'), ('Forty kilos', 'S3'), ('Three hours', 'S6'), ('A coat for porridge', 'S10'), ('The machine is gone', 'S12'), ('Mice with scissors', 'S15'), ('A noise in the night', 'S17'), ('Behind the curtain', 'S20'), ('The window', 'S28')])


THUMB = dict(scene='S15', at=10.7, text='WHO CUT|THE CURTAIN?', side='right', zoom=1.12, dx=-130, dy=0)
SEO = dict(
    title='Two Families, One Room, One Curtain. Who Was Cutting It? Shanghai, WW2',
    alt_titles=['The Blue Curtain | An Animated Story from Wartime Shanghai', 'He Heard His Stolen Sewing Machine Behind the Curtain'],
    description="""Shanghai, 1943. A tailor from Vienna and a rickshaw man have to share one attic room, with a blue curtain down the middle. They have no language in common. Then the tailor's sewing machine disappears, the curtain gets a little shorter every month, and Mr Blum, who is a tailor and not a detective, starts to investigate.

He has one suspect, one interpreter who refuses to translate the good questions, and one very straight cut along the grain.

The Blue Curtain is an animated short film set in the Second World War. The two families, the room, the machine and the curtain are fictional. The history is real: in February 1943 about sixteen thousand stateless refugees, most of them Jews from Germany and Austria, were ordered into one small district of Shanghai, where around a hundred thousand Chinese people were living already. They needed a pass to leave it. There was an epidemic in 1944, bombs fell on the district in July 1945, and the restrictions ended that August.

A warm, funny and quiet film. No battle scenes, no blood.

New animated history stories on this channel. Subscribe if you like war stories about ordinary people.""",
    keywords=['shanghai ghetto', 'shanghai ww2', 'jewish refugees shanghai', 'hongkou', 'ww2 story', 'world war 2 animation', 'animated short film', 'stickman animation', 'emotional short film', 'historical short film', 'untold history', 'animated history', 'story with a twist'],
    hashtags=['#WW2', '#Shanghai', '#AnimatedShortFilm', '#History'],
    playlist='Stickman Historical Cinema: World War II',
    pinned_comment='At which moment did you work out who was cutting the curtain?')
