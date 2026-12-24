"""Render one English film and pack it for YouTube: MP4, SRT, JPG thumbnail, JSON metadata.

    python -m historical.english.make WW1-01 [--jobs 4] [--pack]     # --pack: no rendering, only thumbnail, SRT and JSON

Output: out/english/<ID>/<slug>.{mp4,srt,jpg,json}. Nothing is uploaded.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from functools import lru_cache

import skia

from ..core import motion, registry
from ..core.stage import FPS, HGT, Renderer, W
from ..matrix import filmfmt
from ..pipeline import film as F
from ..pipeline.build import OUT, build
from .check import module
from .sources import name as source

PACK = registry.ROOT.parent / 'out/english'
ERA = {'WW1': 'World War I', 'WW2': 'World War II', 'WW3': 'World War III (fiction)', 'MED': 'the Middle Ages', 'CQ': "China's Warring States period"}
VOICE = 'Voices are computer-generated (AI). Pictures are original 2D animation made in code.'


@lru_cache(maxsize=1)
def heavy():
    return skia.Typeface.MakeFromFile(str(registry.ROOT / 'fonts/Inter-ExtraBold.otf'))


def thumbnail(tl, q, path):
    """q: scene, at (seconds into the scene), text ('TWO|LINES'), side left/right, zoom, dx, dy (pixels at 1920 wide), accent, hide [cast keys]."""
    c = next(c for c in tl.comps if c.d['id'] == q['scene'])
    c.d['titles'], keep = [], c.d['titles']
    for k in q.get('hide', ()):
        c.actors[k].cue(0., 'hide', None, {})
    blink, motion.blink = motion.blink, lambda seed, t: 1.      # nobody blinks on a thumbnail
    try:
        img = Renderer(c).frame(q['at'])
    finally:
        motion.blink = blink
    c.d['titles'] = keep
    surf = skia.Surface(1280, 720)
    g, k, z = surf.getCanvas(), 1280 / W, q.get('zoom', 1.15)
    g.save()
    g.translate(640 + q.get('dx', 0) * k, 360 + q.get('dy', 0) * k)
    g.scale(k * z, k * z)
    lift = skia.ColorFilters.Matrix([1.24, 0, 0, 0, .02, 0, 1.20, 0, 0, .018, 0, 0, 1.15, 0, .015, 0, 0, 0, 1, 0])
    g.translate(-W / 2, -HGT / 2)                           # dời khung thì mép ảnh kéo dài ra, không hở dải đen
    g.drawPaint(skia.Paint(ColorFilter=lift, Shader=img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.CubicResampler.Mitchell()))))
    g.restore()
    left = q.get('side', 'left') == 'left'
    shade = skia.GradientShader.MakeLinear([(0, 0), (1280, 0)], [0xD8000000, 0x90000000, 0x00000000] if left else [0x00000000, 0x90000000, 0xD8000000], [0., .38, .72] if left else [.28, .62, 1.])
    g.drawRect(skia.Rect.MakeWH(1280, 720), skia.Paint(Shader=shade))
    rows = q['text'].split('|')
    size = 150.
    while max(skia.Font(heavy(), size).measureText(r) for r in rows) > 720:
        size -= 4
    font, step = skia.Font(heavy(), size), size * 1.04
    y = 360 - step * len(rows) / 2 + size * .86
    for n, r in enumerate(rows):
        x = 48 if left else 1232 - font.measureText(r)
        edge = skia.Paint(Color=0xFF000000, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=size * .11, StrokeJoin=skia.Paint.kRound_Join)
        g.drawString(r, x, y + n * step, font, edge)
        g.drawString(r, x, y + n * step, font, skia.Paint(Color=skia.Color(*(int(q.get('accent', '#ffd24a')[i:i + 2], 16) for i in (1, 3, 5))) if n == len(rows) - 1 else 0xFFFFFFFF, AntiAlias=True))
    surf.makeImageSnapshot().save(str(path), skia.kJPEG, 90)


def preview(name, path):
    """Thumbnail before the voices exist: line lengths are estimated."""
    from ..pipeline.rehearse import voices
    film = F.load('EN-' + name)
    thumbnail(F.Timeline(film, voices(film, OUT / film.id)[0]), module(name).THUMB, path)


def settled(film, tl, q):
    """The thumbnail moment was picked with estimated line lengths: find the same shot, and the same place in it, with the real voices."""
    from ..pipeline.rehearse import voices
    plan = F.Timeline(film, voices(film, OUT / 'none yet')[0])
    i = next(i for i, c in enumerate(tl.comps) if c.d['id'] == q['scene'])
    a, b, t = plan.comps[i], tl.comps[i], q['at']
    n = max(k for k, sh in enumerate(a.shots) if sh['t0'] <= t)

    def span(c):
        return c.shots[n]['t0'], (c.shots[n + 1]['t0'] if n + 1 < len(c.shots) else c.dur)
    (p0, p1), (r0, r1) = span(a), span(b)
    return dict(q, at=round(r0 + min(1., (t - p0) / (p1 - p0)) * (r1 - r0 - 1 / FPS), 3))


def clock(t):
    t = int(t)
    return f'{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}'


def pack(name):
    m, vid = module(name), 'EN-' + name
    film, folder = F.load(vid), OUT / vid
    tl = F.Timeline(film, json.loads((folder / 'audio.json').read_text()))
    slug = re.sub(r'[^a-z0-9]+', '-', f'{name} {film.title}'.lower()).strip('-')
    out = PACK / name
    out.mkdir(parents=True, exist_ok=True)
    video, sub, pic = out / f'{slug}.mp4', out / f'{slug}.srt', out / f'{slug}.jpg'
    if (folder / f'{vid}.mp4').exists():
        video.unlink(missing_ok=True)
        video.hardlink_to(folder / f'{vid}.mp4')
    shutil.copyfile(folder / f'{vid}.srt', sub)
    thumbnail(tl, settled(film, tl, m.THUMB), pic)
    script, seo = filmfmt.parse(filmfmt.FILMS / f'{name}.film.txt'), m.SEO
    ids = [c.d['id'] for c in tl.comps]
    chapters = [dict(time=clock(0 if n == 0 else tl.starts[ids.index(s)]), title=t) for n, (t, s) in enumerate(film.marks)]
    fiction = 'World War III in this film is entirely fictional.' if name.startswith('WW3') else f'The characters and the story are fictional, set against real history ({ERA[name.split("-")[0]]}).'
    body = [seo['description'].strip(), 'CHAPTERS\n' + '\n'.join(f"{q['time']} {q['title']}" for q in chapters), f'{fiction} {VOICE}']
    if script['sources']:
        body.insert(2, 'HISTORICAL SOURCES\n' + '\n'.join(f"- {source(s['title'])} ({source(s['publisher'])}): {s['url']}" for s in script['sources']))
    body.append(' '.join(seo['hashtags']))
    sha = hashlib.sha256(video.read_bytes()).hexdigest() if video.exists() else None
    data = dict(id=name, series='Stickman Historical Cinema', era=ERA[name.split('-')[0]], title=seo['title'], alternative_titles=seo['alt_titles'], description='\n\n'.join(body), keywords=seo['keywords'],
                hashtags=seo['hashtags'], chapters=chapters, playlist=seo['playlist'], pinned_comment=seo['pinned_comment'],
                youtube=dict(categoryId='1', category='Film & Animation', defaultLanguage='en', defaultAudioLanguage='en', madeForKids=False, license='youtube', embeddable=True, privacyStatus='private',
                             containsSyntheticMedia=False, note='Animated story with AI narration. Check the altered-content question in YouTube Studio when uploading.'),
                files=dict(video=video.name, subtitles=sub.name, thumbnail=pic.name), duration_seconds=round(tl.dur, 2), duration=clock(tl.dur), resolution='1920x1080', fps=24, video_sha256=sha)
    if len(data['description']) > 5000:
        raise SystemExit(f"description {len(data['description'])} characters, YouTube takes 5000")
    (out / f'{slug}.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), 'utf-8')
    size = video.stat().st_size / 1e6 if video.exists() else 0
    print(f'{name} {data["duration"]} {size:.0f} MB -> {out}/{slug}.*')
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('film')
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--pack', action='store_true')
    o = ap.parse_args()
    if not o.pack:
        build('EN-' + o.film, o.jobs)
    pack(o.film)
    sys.exit(0)
