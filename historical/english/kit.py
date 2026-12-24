"""Shorthand for writing the 12-15 minute English films. One film = one module in historical/english/films/, see docs/ENGLISH.md.

    s = Sc('S1', 'The queue', 'HC-BG-002', 'ww1_ben_cang', 'yard')
    s.who('LANH', 'HC-CHR-001', 'thung', 1, 'write_knee', 'EN-02', hold=...)
    s.tell('January, 1917.', 'WS', on=['KEN', 'LANH'], cam=PUSH)
    s.talk(('LANH', 'One penny a letter.'), ('KEN', 'Is it cheaper if I laugh?', dict(emo='smile')))
    s.hush('CU', 'LANH', 2.5, emo='sad')
talk() covers a conversation by itself: opening two-shot, then singles that cut to whoever speaks, eyelines set both ways, back to the two-shot now and then.
"""
import functools

from .alive import PUSHED
from ..core.stage import Scene
from ..pipeline.film import Film

PUSH, PULL, SLIDE, CRANE_UP, CRANE_DOWN = (f'HC-CAM-00{n}' for n in range(1, 6))        # cam=None: locked camera, also the fastest to render


def _m(**q):
    return {k: f'HC-MOT-{n:03d}' for k, n in q.items()}


EMO = _m(calm=51, smile=52, fading_smile=53, sad=54, tears=55, worried=56, afraid=57, angry=58, surprised=59, tired=60, doubt=61, tender=62, firm=63, listening=64)
BASE = _m(tired=1, formal=2, cold=3, stick=4, sit_table=5, write_knee=6, squat=7, kneel=8, sit_floor=9, queue=10, carry=11, asleep=12, phone=13, lean=14, baby=15, stand=16)
WALK = _m(walk=17, slow=18, old=19, limp=20, run=21, child=22, sneak=23, stately=24, load=25, headwind=26)
ACT = _m(shrug=27, give=28, take=29, point=30, write=31, think=32, carve=33, blow_dust=34, pocket_letter=35, read=36, shake_head=37, nod=38, look_up=39, look_back=40, sigh=41, hush=42,
         hand_on_shoulder=43, bow=44, wipe_eye=45, tap=46, lift_phone=47, startle=48, stamp=50)
CUTS = dict(ink=('HC-VFX-021', 1.4), doors=('HC-VFX-022', 1.4), lights=('HC-VFX-025', 1.4), letter=('HC-VFX-026', 2.4), glow=('HC-VFX-028', 1.4), snow=('HC-VFX-029', 1.6), mist=('HC-VFX-030', 1.4),
            page=('HC-VFX-105', 1.4), curtain=('HC-VFX-106', 1.4), match=('HC-VFX-107', 1.8), wave=('HC-VFX-108', 1.6), sand=('HC-VFX-109', 1.6), rice=('HC-VFX-110', 1.6), breath=('HC-VFX-111', 1.6),
            train=('HC-VFX-112', 1.4), chalk=('HC-VFX-113', 1.4), cloth=('HC-VFX-114', 1.4), earth=('HC-VFX-115', 1.4), torn=('HC-VFX-116', 1.4), door=('HC-VFX-117', 1.4), ripple=('HC-VFX-118', 1.4),
            egrets=('HC-VFX-119', 1.6), rewind=('HC-VFX-120', 1.4))


def closer(fn, speed=.005):
    """For full-frame inserts drawn with screen=True: they ignore the camera, so they drift closer by themselves and never stand still."""
    @functools.wraps(fn)
    def draw(g, *a, **k):
        with g.at(960, 540, scale=1 + speed * g.t), g.at(-960, -540):
            return fn(g, *a, **k)
    return draw


def _pick(table, v):
    return v if v is None or v.startswith('HC-') else table[v]


class Sc(Scene):
    def __init__(self, id, title, bg, look, space='room', bg_opts=None, **k):
        super().__init__(id, title, bg=bg, look=look, space=space, bg_opts=bg_opts, **k)

    def who(self, key, chr, x, face=1, base='stand', vox=None, **k):
        """Place a character. base: name in BASE or an HC-MOT code. vox: EN-xx. Extra: y, z, scale, hold, emo, hidden."""
        k['emo'] = _pick(EMO, k.get('emo'))
        return self.cast(key, chr, x, face=face, base=_pick(BASE, base), vox=vox, **k)

    def _doing(self, at, who, o):
        do = [(at, who, 'emo', _pick(EMO, o['emo']))] if o.get('emo') else []
        return do + ([(at, who, 'gesture', _pick(ACT, o['act']))] if o.get('act') else [])

    def tell(self, text, frame='WS', on=None, at=None, cam=None, wait=.6, do=(), **k):
        """Narrator over a picture. text: one sentence or a list of sentences (kept in one shot)."""
        lines = [('KE', q, dict(wait=wait if not n else .25)) for n, q in enumerate([text] if isinstance(text, str) else text)]
        return self.shot(frame, on=on, at=at, cam=cam, lines=lines, do=do, **k)

    def hush(self, frame, on, dur, emo=None, act=None, cam=None, do=(), **k):
        """A silent beat on a face or a place."""
        who = [on] if isinstance(on, str) else list(on or [])
        return self.shot(frame, on=on, dur=dur, cam=cam, do=[*(self._doing(.2, who[0], dict(emo=emo, act=act)) if who else []), *do], **k)

    def talk(self, *lines, wide='MS', close=('MCU', 'CU'), every=5, over=True, group=None):
        """lines: (who, 'text', {emo, act, hear, to, frame, tone, wait, say, cam, do, post, sfx}). 'KE' or anyone not in the scene is heard over the listener's face.
        hear: the listener's emotion. to: who is addressed. frame: force a size. wide=None starts on a single."""
        cast = self.d['cast']
        seen = [q for q in dict.fromkeys(w for w, *_ in lines) if q in cast]
        group = group or seen or list(cast)[:1]
        last = next((q for q in group if q != lines[0][0]), None)
        for n, (who, text, *rest) in enumerate(lines):
            o = dict(rest[0]) if rest else {}
            here = who in cast
            other = o.pop('to', None) or (last if last != who else next((q for q in group if q != who), None))
            face = who if here else (other or group[0])
            both = len(group) > 1 and here and other in cast and (n == 0 if wide else False) or (n and n % every == 0 and len(group) > 1 and here and other in cast)
            frame = o.pop('frame', None) or (wide or 'MS' if both else close[n % len(close)])
            on = [who, other] if both and frame in ('MS', 'MLS', 'FS', 'WS', 'EWS') else face
            do = list(o.pop('do', ()))
            if here and other in cast:
                do += [(0, who, 'look', other), (0, other, 'look', who)]
            if here:
                do += self._doing('L0', who, dict(emo=o.pop('emo', None), act=o.pop('act', None)))
            hear = o.pop('hear', None)
            if hear and other in cast:
                do.append(('L0+.5', other, 'emo', _pick(EMO, hear)))
            kw = {k: o.pop(k) for k in ('cam', 'post', 'sfx', 'dur', 'dx', 'dy', 'pre') if k in o}
            shoulder = other if over and here and other in cast and not isinstance(on, list) and frame in ('CU', 'MCU') and n % 3 != 2 else None
            self.shot(frame, on=on, over=shoulder, lines=[(who, text, o)], do=do, **kw)
            last = who if here else last
        return self

    def card(self, big, small='', t0=.6, t1=5.4, y=780):
        """Film title over the opening shot, clear of two-line subtitles."""
        self.text(big, t0, t1, y=y, size=100, spacing=5, plate=.7)
        return self.text(small, t0, t1, y=y + 88, size=52, c='#efe2c8') if small else self

    def place(self, s, t0=.5, t1=4.2, y=860):
        """Small caption: place and date."""
        return self.text(s, t0, t1, x=110, y=y, size=58, align='left', c='#efe2c8', plate=.4)

    def cut(self, name):
        """Transition into the next scene, a name in CUTS. Without it the scenes cut hard."""
        return self.into(*CUTS[name])


def film(id, title, scenes, voices=None, names=None, score=(), notice='', chapters=()):
    """chapters: [('Name for viewers', 'S1'), ...], first one must be S1, at least 3, each 10 s or longer (YouTube rule)."""
    for q in scenes:                                        # cảnh cận đồ vật không có gì nhúc nhích: máy tiến nhẹ vào
        for n in PUSHED.get(id, {}).get(q.d['id'], ()):
            q.d['shots'][n]['cam'] = q.d['shots'][n]['cam'] or PUSH
    return Film('EN-' + id, title, id.split('-')[0], scenes, voices={'KE': 'EN-01', **(voices or {})}, names={'KE': 'Narrator', **(names or {})}, score=list(score), notice=notice,
                marks=list(chapters), luat=3, lang='en')
