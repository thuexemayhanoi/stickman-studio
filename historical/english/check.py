"""Check one English film before rendering: length, words, voices, spoken text, SEO data.

    python -m historical.english.check WW1-01 [--voice]     # --voice: record the lines first, so the length is real
"""
import importlib
import json
import re
import sys

from ..audio.english import VOICES
from ..core import registry
from ..core.stage import asset_ids
from ..pipeline import film as F
from ..pipeline.build import OUT, audio_stage
from ..pipeline.rehearse import voices as guess_voices

LOW, HIGH = 12 * 60, 15 * 60
VIET = re.compile('[ăâđêôơưạảãấầẩẫậắằẳẵặẹẻẽếềểễệỉĩịọỏốồổỗộớờởỡợụủũứừửữựỳỵỷỹ]', re.I)
NAMES = ('george', 'narrator speaking', 'my name is george', 'kokoro')


def module(name):
    return importlib.import_module('historical.english.films.' + name.lower().replace('-', '_'))


def seo_problems(q, film):
    out = []
    for k in ('title', 'alt_titles', 'description', 'keywords', 'hashtags', 'pinned_comment', 'playlist'):
        if not q.get(k):
            out.append(f'SEO: missing {k}')
    if out:
        return out
    if not 30 <= len(q['title']) <= 70:
        out.append(f"SEO: title {len(q['title'])} characters, want 30-70")
    if '<' in q['title'] + q['description'] or '>' in q['title'] + q['description']:
        out.append('SEO: YouTube refuses < and >')
    if not 600 <= len(q['description']) <= 3500:
        out.append(f"SEO: description {len(q['description'])} characters, want 600-3500 (chapters, sources and notices are added later)")
    tags = sum(len(t) + 2 * (' ' in t) + 1 for t in q['keywords'])
    if not 10 <= len(q['keywords']) <= 25 or tags > 480:
        out.append(f"SEO: {len(q['keywords'])} keywords, {tags} characters, want 10-25 and at most 480")
    if not 3 <= len(q['hashtags']) <= 5 or any(not re.fullmatch(r'#\w+', t) for t in q['hashtags']):
        out.append('SEO: want 3-5 hashtags like #ShortFilm')
    return out


def look(name, voice=False):
    m = module(name)
    film = F.load('EN-' + name)
    folder = OUT / film.id
    folder.mkdir(parents=True, exist_ok=True)
    if voice:
        tl, audio, wavs = audio_stage(film, folder)
        guessed = []
    else:
        audio, guessed = guess_voices(film, folder)
        tl, wavs = F.Timeline(film, audio), {}
    bad, note = [], list(tl.problems())
    try:                                                    # mọi mốc của tiếng, chữ, đạo cụ phải tính được
        tl.cues({q['key']: dict(wav='', dur=1.) for q in F.speech(film)})
        for c in tl.comps:
            for q in [*c.d['titles'], *c.d['vfx'], *c.d['props']]:
                [c.when(q[k]) for k in ('t0', 't1') if q.get(k) is not None]
        for i, c in enumerate(tl.comps):                    # chữ thấp hơn y=880 lúc có lời sẽ đè phụ đề
            for q in c.d['titles']:
                if q['y'] + .28 * q['size'] > 895 and any(min(c.when(q['t1']), ln['t1'] + .4) - max(c.when(q['t0']), ln['t0']) > .2 for ln in c.lines):
                    bad.append(f"{c.d['id']}: text {q['s']!r} at y={q['y']} sits under the subtitles, use y <= 860")
    except (ValueError, KeyError, IndexError, TypeError) as e:
        bad.append(f'time mark: {e}')
    lines = F.speech(film)
    count = sum(len(q['text'].split()) for q in lines)
    if not LOW <= tl.dur <= HIGH:
        bad.append(f'length {tl.dur / 60:.1f} min, want 12-15')
    voices, users = {}, {}
    for q in lines:
        voices.setdefault(q['speaker'], set()).add(q['vox'])
        users.setdefault(q['vox'], set()).add(q['speaker'])
        if q['vox'] not in VOICES:
            bad.append(f"{q['key']}: unknown voice {q['vox']}")
        if (q['vox'] == 'EN-01') != (q['speaker'] == 'KE'):
            bad.append(f"{q['key']}: EN-01 is the narrator, and only the narrator")
        if any(n in q['text'].lower() for n in NAMES):
            bad.append(f"{q['key']}: narrator or voice name in spoken text")
        if len(q['text'].split()) > 32:
            note.append(f"{q['key']}: {len(q['text'].split())} words in one line, split it")
    bad += [f'{k} speaks with {sorted(v)}' for k, v in voices.items() if len(v) > 1]
    note += [f'{v} is shared by {sorted(k)}' for v, k in users.items() if len(k) > 1]
    shown = [t['s'] for c in tl.comps for t in c.d['titles']] + [q['text'] for q in lines]
    for c in tl.comps:
        shown += [x for v in [*c.d['vfx'], *c.d['props']] for x in re.findall(r'"([^"]*)"', json.dumps(v['opts'], ensure_ascii=False))]
    bad += [f'Vietnamese text: {t!r}' for t in shown if VIET.search(t)]
    ids = set().union(*(asset_ids(c.d) for c in tl.comps))
    for i in ids:
        try:
            registry.get(i)
        except KeyError:
            bad.append(f'unknown asset {i}')
    if len({c.d['bg'] for c in tl.comps}) < 4:
        note.append('fewer than 4 different places')
    marks = getattr(film, 'marks', [])
    if len(marks) < 3 or marks[0][1] != film.scenes[0].d['id']:
        bad.append('chapters: at least 3, the first one at the first scene')
    bad += [f'chapter at unknown scene {s}' for _, s in marks if s not in {c.d['id'] for c in tl.comps}]
    bad += seo_problems(getattr(m, 'SEO', {}), film)
    if not getattr(m, 'THUMB', None):
        bad.append('missing THUMB')
    for k, w in wavs.items():
        if w['issues'] or (w['cer'] or 0) > .25:
            note.append(f"{k}: heard {w['heard']!r} for {w['text']!r}")
    for q in note:
        print('  note ', q)
    for q in bad:
        print('  FAIL ', q)
    shots = sum(len(c.shots) for c in tl.comps)
    still = sum(s['cam'] is None for c in tl.comps for s in c.shots)
    print(f"{'PASS' if not bad else 'FAIL'} {name}: {tl.dur / 60:.2f} min{' (estimated)' if guessed else ''}, {count} words, {len(tl.comps)} scenes, {shots} shots, {still} locked-off, {len(ids)} assets")
    return not bad


if __name__ == '__main__':
    sys.exit(not all([look(n, '--voice' in sys.argv) for n in sys.argv[1:] if not n.startswith('--')]))
