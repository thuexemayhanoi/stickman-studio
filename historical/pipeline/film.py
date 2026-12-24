"""Phim = danh sách cảnh + giọng. Từ khai báo ra mốc thời gian tuyệt đối, bảng âm và phụ đề."""
import importlib
import re
from dataclasses import dataclass, field

from ..core import registry
from ..core.stage import Compiled, line_key


@dataclass
class Film:
    id: str                     # 'WW1-01'
    title: str
    era: str
    scenes: list                # [Scene, ...]
    voices: dict = field(default_factory=dict)      # {'KE': 'HC-VOX-..'} người nói không có hình
    chapters: list = field(default_factory=list)    # [(tên, [mã cảnh, ...])], bỏ trống = một chương
    notice: str = ''            # dòng ghi hư cấu
    names: dict = field(default_factory=dict)       # {'KE': 'Người kể'} tên hiện trong phụ đề
    score: list = field(default_factory=list)       # nhạc chạy xuyên nhiều cảnh: [dict(id=, t0='S4', t1='S9e-2', gain=0., fade_in=, fade_out=)]
    marks: list = field(default_factory=list)       # [('Tên chương cho người xem', 'S1'), ...] ghi vào mô tả YouTube
    lang: str = 'vi'            # 'en': thoại, khẩu hình và phụ đề tiếng Anh
    luat: int = 2               # 3 = dựng nhanh cho phim dài (nền gộp lớp, máy đứng yên thì diễn 12 hình/giây); 1 = cách nhìn, cách đặt miệng của bản lõi trước; chỉ dùng cho phim đã dựng và đã chấm, để mã vẫn dựng lại đúng MP4 ấy


def load(name):
    """'WW1-01' -> historical/trials/ww1_01.py: film()"""
    if name.startswith('EN-'):                  # 'EN-WW1-01' -> historical/english/films/ww1_01.py: phim tiếng Anh 12–15 phút
        return breathe(importlib.import_module('historical.english.films.' + name[3:].lower().replace('-', '_')).film())
    return breathe(importlib.import_module('historical.trials.' + name.lower().replace('-', '_')).film())


def breathe(film):
    """Chừa chỗ cho chuyển cảnh: câu đầu chờ hình cũ tan hết, câu cuối dứt trước khi hình mới vào."""
    for i, sc in enumerate(film.scenes):
        if film.luat in (1, 3):
            sc.d['luat'] = film.luat
        head = film.scenes[i - 1].d['into'] if i else None
        first, last = sc.d['shots'][0], sc.d['shots'][-1]
        if head and first['lines']:
            wait = first['lines'][0].get('wait', 0.)
            first['pre'] = max(first['pre'], head['dur'] + .25 - wait)
        if sc.d['into'] and last['lines']:
            last['post'] = max(last['post'], sc.d['into']['dur'] + .25)
    return film


def speech(film):
    """Danh sách câu cho tts.synth."""
    out = []
    for sc in film.scenes:
        for i, shot in enumerate(sc.d['shots']):
            for j, ln in enumerate(shot['lines']):
                who = ln['who']
                vox = ln.get('vox') or (sc.d['cast'].get(who) or {}).get('vox') or film.voices.get(who)
                if not vox:
                    raise ValueError(f"{sc.d['id']}: {who} chưa có giọng")
                out.append(dict(key=line_key(sc.d['id'], i, j), speaker=who, vox=vox, text=ln['text'],
                                **{k: ln[k] for k in ('tone', 'say', 'take') if k in ln}))
    return out


class Timeline:
    """Đặt các cảnh lên trục thời gian phim. Chuyển cảnh chồng `dur` giây cuối cảnh trước lên đầu cảnh sau."""

    def __init__(self, film, audio):
        self.film, self.audio = film, audio
        self.comps = [Compiled(sc.d, audio) for sc in film.scenes]
        self.segments, self.starts, t = [], [], 0.
        for i, c in enumerate(self.comps):
            fx = film.scenes[i - 1].d['into'] if i else None
            head = round(fx['dur'] * 24) / 24 if fx else 0.
            t -= head
            self.starts.append(t)
            nxt = c.d['into'] if i + 1 < len(self.comps) else None
            tail = round(nxt['dur'] * 24) / 24 if nxt else 0.
            if head + tail > c.dur - .5:
                raise ValueError(f"{c.d['id']}: cảnh ngắn hơn hai chuyển cảnh")
            self.segments.append(dict(kind='scene', i=i, t0=head, t1=c.dur - tail, at=t + head))
            if nxt:
                self.segments.append(dict(kind='into', i=i, fx=nxt['id'], dur=tail, at=t + c.dur - tail))
            t += c.dur
        self.dur = t
        self.frames = sum(round((s['t1'] - s['t0'] if s['kind'] == 'scene' else s['dur']) * 24) for s in self.segments)

    def problems(self):
        """Lỗi dàn thời gian mà mắt khó thấy: thoại rơi vào chuyển cảnh, câu quá sát mép."""
        out = []
        for i, c in enumerate(self.comps):
            seg = next(s for s in self.segments if s['kind'] == 'scene' and s['i'] == i)
            for ln in c.lines:
                if ln['t0'] < seg['t0'] - .05 or ln['t1'] > seg['t1'] + .15:
                    out.append(f"{ln['key']}: thoại chồng chuyển cảnh")
            for ten, dv in c.actors.items():             # động tác khai meta `kem` mà đạo diễn quên lệnh đi cùng: chân trượt, người bật về chỗ cũ
                co = dict(move=[q[0] for q in dv.moves], face=[q[0] for q in dv.faces], set=[q[0] for q in dv.sets])
                for t, ma, _ in dv.gestures:
                    for tk, viec, *_ in registry.get(ma).meta.get('kem', ()) if isinstance(ma, str) else ():
                        if t + tk < c.dur and not any(abs(q - t - tk) < .35 for q in co.get(viec, [t + tk])):
                            out.append(f"{c.d['id']} giây {t:.2f}: {ten} diễn {ma} thiếu lệnh {viec!r} ở giây {t + tk:.2f}")
        return out

    def at(self, mark):
        """'S4' đầu cảnh S4, 'S4e' cuối cảnh, cộng trừ giây: 'S9e-2'."""
        m = re.fullmatch(r'([A-Za-z]+\d+)(e?)([+-][\d.]+)?', mark)
        i = next((k for k, c in enumerate(self.comps) if m and c.d['id'] == m[1]), None)
        if i is None:
            raise KeyError(f'{self.film.id}: mốc nhạc lạ {mark!r}')
        return self.starts[i] + (self.comps[i].dur if m[2] else 0.) + float(m[3] or 0)

    def scene_of(self, t):
        i = max((k for k, s in enumerate(self.starts) if s <= t + 1e-6), default=0)
        return i, t - self.starts[i]

    def cues(self, wavs):
        """Bảng âm toàn phim cho historical.audio.mix.build."""
        q = dict(id=self.film.id, lang=self.film.lang, title=self.film.title, fps=24, duration=round(self.dur, 4), dialogue=[], music=[], sfx=[], quiet=[])
        for i, (c, at) in enumerate(zip(self.comps, self.starts)):
            d, end = c.d, c.dur
            for ln in c.lines:
                w = wavs[ln['key']]
                space = ln.get('space') or ('narrator' if ln['who'] == 'KE' else d['space'])
                q['dialogue'].append(dict(key=ln['key'], t=round(at + ln['t0'], 4), wav=w['wav'], dur=w['dur'], speaker=self.name(d, ln['who']), who=ln["who"], off=ln["who"] not in d["cast"], text=ln["text"],
                                          gain=ln.get('gain', 0.), pan=ln.get('pan', 0.), space=space))
            for m in d['music']:
                q['music'].append(dict(id=m['id'], t0=round(at + c.when(m['t0'] or 0.), 4), t1=round(at + (c.when(m['t1']) if m['t1'] is not None else end), 4),
                                       gain=m['gain'], fade_in=m['fade_in'], fade_out=m['fade_out']))
            for a in d['amb']:
                t0, t1 = c.when(a['t0'] or 0.), c.when(a['t1']) if a['t1'] is not None else end
                over = min(.6, a['fade'] / 2 if isinstance(a['fade'], (int, float)) else .6)     # nền hai cảnh gối nhau: chỗ nối không rơi về im lặng
                if i and t0 < .05:
                    t0 -= over
                if i < len(self.comps) - 1 and t1 > end - .05:
                    t1 += over
                q['sfx'].append(dict(id=a['id'], t=round(at + t0, 4), dur=round(t1 - t0, 4), gain=a['gain'], pan=0., fade=a['fade'], bed=True))
            for s in c.sfx:
                q['sfx'].append(dict(id=s['id'], t=round(at + s['t'], 4), gain=s['gain'], pan=s['pan'], **({'dur': s['dur']} if s['dur'] else {})))
            q['quiet'] += [[round(at + c.when(a), 4), round(at + c.when(b), 4)] for a, b in d['quiet']]
        for m in self.film.score:
            q['music'].append(dict(id=m['id'], t0=round(self.at(m['t0']), 4), t1=round(self.at(m['t1']), 4), gain=m.get('gain', 0.), fade_in=m.get('fade_in', .5), fade_out=m.get('fade_out', 1.)))
        for k in ('dialogue', 'sfx'):
            q[k].sort(key=lambda e: e['t'])
        q['music'].sort(key=lambda e: e['t0'])
        return q

    def name(self, d, who):
        return self.film.names.get(who) or (d['cast'].get(who) or {}).get('name') or who

    def assets(self):
        from ..core.stage import asset_ids
        ids = set().union(*(asset_ids(c.d) for c in self.comps)) | {v for v in self.film.voices.values() if v.startswith('HC-')}
        for i in list(ids):
            if i.split('-')[1] == 'CHR' and registry.get(i)().get('gait'):
                ids.add(registry.get(i)()['gait'])
        return sorted(ids)
