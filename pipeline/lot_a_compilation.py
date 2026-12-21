"""Lot A long compilation: 20 vertical shorts centred in a 1920x1080 frame, joined by wordless door transitions.

    python -m pipeline.lot_a_compilation build      # out/lot-a/compilation/

* Sides: the film's own procedural gym layers, mirrored outwards and toned down (no black bars, no blur).
* Transitions (3.0 s, no text): Copper and Slate walk to a door, it opens, they step through to the next
  room. One supporting-cast member (assets.odd_gym_cast; compilation only) reacts by the door.
  Original percussion bed from the v2 rhythm loops, mixed low.
* Order: grouped by content group; the group holding the strongest clip goes first, the strongest clip
  first in it. "Strongest" = largest matrix cluster volume (data from the SEO matrix, not invented).
* Audio: shorts keep their own mixes; transitions are normalised to TRANSITION_LUFS so the bed stays small.
"""
import argparse
import json
import math
import shutil
import subprocess
import tempfile
import time
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

import assets.odd_gym_cast as cast
from assets import odd_gym_v2
from assets.odd_gym_v2 import art, motion
from engine import lot_a
from pipeline.lot_a import (LOT_A, ROOT, SR, cue, grab, loop_to, loudnorm, measure, probe, sha, seo_rows,
                            wav_loudness, write_wav)

W, H, FPS = 1920, 1080, 30
SW = 608                       # 1080 * 9/16, even
SX = (W - SW) // 2
TRANS = 3.0
TRANSITION_LUFS = -24.0
OUT = ROOT / 'out/lot-a/compilation'
SHORTS = ROOT / 'out/lot-a'
CAST_ORDER = ('coach', 'pip', 'robot')
CAST_MOTION = {'coach': 'whistle-call', 'pip': 'big-wave', 'robot': 'antenna-scan'}
RHYTHMS = ('OG-SFX-074', 'OG-SFX-079')
X264 = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
        '-r', str(FPS)]


# ------------------------------------------------------------------ order
def volume(v):
    try:
        return float(str(v).replace(',', '').split()[0])
    except (ValueError, IndexError):
        return 0.


def order():
    rows = seo_rows()
    eps = {c: lot_a.load(c) for c in LOT_A}
    score = {c: volume(rows[c]['Volume cụm nguồn / tháng']) for c in LOT_A}
    groups = {}
    for c in LOT_A:
        groups.setdefault(eps[c]['group'], []).append(c)
    for g in groups.values():
        g.sort(key=lambda c: (-score[c], c))
    ranked = sorted(groups.items(), key=lambda kv: (-score[kv[1][0]], kv[1][0]))
    return [c for _, members in ranked for c in members], eps, score


# ------------------------------------------------------------------ backgrounds
@lru_cache(maxsize=8)
def stage(bg_id):
    """1080x1920 composite of the film's back+mid+floor layers."""
    layers = art.layers(lot_a.asset(bg_id), 1920)
    im = Image.new('RGBA', (1080, 1920), (246, 241, 230, 255))
    for name in ('back', 'mid', 'floor'):
        im.alpha_composite(layers[name])
    return im


@lru_cache(maxsize=8)
def wide(bg_id, tone=.22):
    """1920x1080 room in the same style: a band of the portrait stage, mirrored outwards."""
    band = stage(bg_id).crop((0, 840, 1080, 1920)).convert('RGB')        # wall + floor, performer height
    out = Image.new('RGB', (W, H))
    out.paste(band, ((W - 1080) // 2, 0))
    m = ImageOps.mirror(band)
    out.paste(m.crop((1080 - (W - 1080) // 2, 0, 1080, H)), (0, 0))
    out.paste(m.crop((0, 0, (W - 1080) // 2, H)), ((W + 1080) // 2, 0))
    if tone:
        veil = Image.new('RGB', (W, H), (236, 226, 210))
        out = Image.blend(out, veil, tone)
    return out


def side_plate(bg_id):
    im = wide(bg_id).copy()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((SX - 10, -20, SX + SW + 9, H + 20), radius=18, fill=(64, 52, 60))
    return im


# ------------------------------------------------------------------ transition drawing
@lru_cache(maxsize=1)
def ab_side():
    rows = [a for a in odd_gym_v2.catalog() if a['kind'] == 'character' and a['params']['view'] == 'side']
    return {a['params']['rig']: a for a in rows}


def place(canvas, sprite, x, floor_y, clip_right=None):
    box = sprite.getchannel('A').getbbox()
    if not box:
        return
    px, py = round(x - sprite.width / 2), round(floor_y - box[3])
    if clip_right is not None:
        cut = round(clip_right - px)
        if cut <= 0:
            return
        if cut < sprite.width:
            sprite = sprite.copy()
            ImageDraw.Draw(sprite).rectangle((cut, 0, sprite.width, sprite.height), fill=(0, 0, 0, 0))
    canvas.alpha_composite(sprite, (px, py))


def ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def transition_frame(t, bg_id, role, k):
    """One frame of transition k at time t (0..TRANS)."""
    im = wide(bg_id, tone=0).convert('RGBA')
    d = ImageDraw.Draw(im)
    floor = 760
    door_x, door_w, door_h = 1430, 250, 430
    left, top = door_x - door_w // 2, floor - door_h
    opening = ease((t - .55) / .45) * (1 - ease((t - 2.45) / .4))
    # doorway: light of the next room
    d.rectangle((left, top, left + door_w, floor), fill=(255, 246, 214, 255))
    d.rectangle((left, floor - 8, left + door_w, floor), fill=(240, 222, 180, 255))
    d.rectangle((left - 16, top - 16, left + door_w + 16, floor), outline=(150, 104, 78, 255), width=16)
    # walkers
    rig = ab_side()
    walk = lot_a.asset('OG-MOT-026')
    size = 600
    stride_px = 54 * size / 256
    speed = 280.
    starts = (900, 760)
    for i, r in enumerate(('B', 'A')):
        x = starts[i] + speed * max(0., t - .15 * i)
        phase = (speed * max(0., t - .15 * i)) / stride_px
        expr = 'happy' if t > 1. else 'neutral'
        spr = art.character(rig[r], motion.pose(walk, phase % 1), size=size, expression=expr)
        shrink = ease((x - (left + 30)) / 160)
        if shrink > 0:
            s = 1 - .22 * shrink
            spr = spr.resize((round(size * s), round(size * s)), Image.Resampling.LANCZOS)
        place(im, spr, x, floor - 22 * shrink, clip_right=left + door_w - 18 if x > left else None)
    # door panel swings open: drawn as a narrowing panel hinged on the right jamb
    panel = lot_a.prop_texture('OG-PROP-024', 512).crop((60, 40, 452, 480)).resize((door_w + 40, door_h + 30))
    pw = max(18, round((door_w + 40) * (1 - .88 * opening)))
    panel = panel.resize((pw, door_h + 30))
    im.alpha_composite(panel, (left + door_w + 20 - pw, top - 20))
    # supporting cast by the door (compilation only)
    mot = next(a for a in cast.catalog() if a['kind'] == 'motion' and a['params']['role'] == role
               and a['name'].endswith(CAST_MOTION[role]))
    c = cast.character(role, cast.pose(mot, t / mot['params']['duration']), size=520,
                       expression='happy' if opening > .5 else 'surprise')
    place(im, ImageOps.mirror(c), door_x + door_w // 2 + 140, floor + 6)
    return im.convert('RGB')


def transition_audio(k, n):
    bus = np.zeros(n)
    bed = loop_to(cue(RHYTHMS[k % 2]), n) * .5
    fade = np.minimum(1, np.minimum(np.arange(n) / (.3 * SR), (n - np.arange(n)) / (.4 * SR)))
    bus += bed * fade
    for s in np.arange(.2, 2.5, .44):                 # footsteps, matching the walk speed
        a = cue('OG-SFX-016') * .35
        i = round(s * SR)
        bus[i:i + len(a)] += a[:n - i]
    w = cue('OG-SFX-012') * .45                       # door swing
    i = round(.6 * SR)
    bus[i:i + len(w)] += w[:n - i]
    return bus


# ------------------------------------------------------------------ segments
def run(cmd):
    subprocess.run(cmd, check=True)


def clip_segment(code, ep, tmp):
    plate = tmp / f'{code}-plate.png'
    side_plate(ep['beats'][0]['production']['bg_id']).save(plate)
    src = SHORTS / code / f'{code}.mp4'
    dur = ep['duration']
    video = tmp / f'{code}-v.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-r', str(FPS), '-i', str(plate), '-i', str(src),
         '-filter_complex', f'[1:v]scale={SW}:{H}:flags=lanczos,fps={FPS}[s];[0:v][s]overlay={SX}:0:shortest=1[v]',
         '-map', '[v]', '-t', f'{dur:.3f}', '-frames:v', str(round(dur * FPS)), '-an', *X264, str(video)])
    wav = tmp / f'{code}.wav'
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vn', '-ac', '2', '-ar', str(SR),
         '-af', f'apad,atrim=0:{dur:.6f}', '-c:a', 'pcm_s16le', str(wav)])
    return video, wav, dur


def transition_segment(k, bg_id, tmp):
    role = CAST_ORDER[k % 3]
    video = tmp / f'T{k:02}-v.mp4'
    frames = round(TRANS * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', 'pipe:0', '-an', *X264, str(video)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        for f in range(frames):
            p.stdin.write(transition_frame(f / FPS, bg_id, role, k).tobytes())
        p.stdin.close()
    raw, wav = tmp / f'T{k:02}-raw.wav', tmp / f'T{k:02}.wav'
    write_wav(raw, transition_audio(k, round(TRANS * SR)))
    lufs, _ = wav_loudness(raw)
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', f'volume={TRANSITION_LUFS - lufs:.2f}dB',
         '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_s16le', str(wav)])
    return video, wav, TRANS, role


def fmt(t):
    t = int(round(t))
    return f'{t // 3600}:{t // 60 % 60:02}:{t % 60:02}' if t >= 3600 else f'{t // 60}:{t % 60:02}'


def build():
    started = time.time()
    seq, eps, score = order()
    OUT.mkdir(parents=True, exist_ok=True)
    parts, chapters, t = [], [], 0.
    with tempfile.TemporaryDirectory(dir=OUT, prefix='.build-') as tmp:
        tmp = Path(tmp)
        for i, code in enumerate(seq):
            if i:
                v, a, d, role = transition_segment(i - 1, eps[code]['beats'][0]['production']['bg_id'], tmp)
                parts.append((v, a))
                chapters.append(dict(start=t, id=code, title=eps[code]['english_title'], transition_cast=role))
                t += d
            else:
                chapters.append(dict(start=0., id=code, title=eps[code]['english_title'], transition_cast=None))
            v, a, d = clip_segment(code, eps[code], tmp)
            parts.append((v, a))
            t += d
            print('segment', i + 1, code, f'{t:.1f}s', flush=True)
        (tmp / 'v.txt').write_text(''.join(f"file '{v}'\n" for v, _ in parts))
        (tmp / 'a.txt').write_text(''.join(f"file '{a}'\n" for _, a in parts))
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(tmp / 'v.txt'), '-c', 'copy',
             str(tmp / 'video.mp4')])
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(tmp / 'a.txt'),
             '-c:a', 'pcm_s16le', str(tmp / 'audio.wav')])
        mp4 = tmp / 'ODD_GYM_LOT_A_COMPILATION.mp4'
        run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp / 'video.mp4'), '-i', str(tmp / 'audio.wav'),
             '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR),
             '-movflags', '+faststart', '-shortest', str(mp4)])
        report = probe(mp4, t, W, H)
        report.update(id='LOT-A-COMPILATION', sha256=sha(mp4), render_seconds=round(time.time() - started, 1),
                      order=seq, strongest_first=seq[0], strongest_rule='largest matrix cluster volume',
                      transitions=len(seq) - 1, transition_seconds=TRANS, transition_lufs_target=TRANSITION_LUFS,
                      supporting_cast='assets.odd_gym_cast (compilation only)',
                      visual='NOT_REVIEWED_BY_HUMAN', human_score='UNSCORED', screen_text='none',
                      side_fill='procedural gym layers, mirrored; no black bars, no blur')
        shutil.move(str(mp4), OUT / mp4.name)
    (OUT / 'QA.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    (OUT / 'chapters.json').write_text(json.dumps(chapters, indent=2, ensure_ascii=False) + '\n')
    (OUT / 'chapters.txt').write_text(''.join(f"{fmt(c['start'])} {c['title']}\n" for c in chapters))
    print(report['technical'], round(t, 2), report['integrated_lufs'], report['true_peak_dbtp'],
          f"{report['render_seconds']}s")
    return report


# ------------------------------------------------------------------ thumbnails (1280x720, no text)
def cover_crop(code, h=600):
    im = Image.open(SHORTS / code / 'cover.jpg').convert('RGB').crop((0, 560, 1080, 1640))
    return im.resize((h, h), Image.Resampling.LANCZOS)


def framed(canvas, im, x, y, border=10):
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((x - border, y - border, x + im.width + border, y + im.height + border), radius=22,
                        fill=(64, 52, 60))
    canvas.paste(im, (x, y))


def thumbnails():
    seq, eps, score = order()
    bg = lambda c: eps[c]['beats'][0]['production']['bg_id']
    out = []
    # 1 hero: the strongest film's cover moment, big, on its own room
    t1 = wide(bg(seq[0]), tone=.1).resize((1280, 720))
    framed(t1, cover_crop(seq[0], 600), 340, 60)
    # 2 triptych: the lead film of the first three groups
    leads = []
    for c in seq:
        if eps[c]['group'] not in [eps[x]['group'] for x in leads]:
            leads.append(c)
        if len(leads) == 3:
            break
    t2 = wide(bg(leads[1]), tone=.25).resize((1280, 720))
    for i, c in enumerate(leads):
        framed(t2, cover_crop(c, 380), 30 + i * 420, 170)
    # 3 the door: Copper, Slate and the supporting cast meet at the door (compilation only)
    t3 = transition_frame(1.25, bg(seq[1]), 'coach', 0).convert('RGBA')
    for role, x in (('pip', 230), ('robot', 470)):
        mot = next(a for a in cast.catalog() if a['kind'] == 'motion' and a['params']['role'] == role
                   and a['name'].endswith(CAST_MOTION[role]))
        place(t3, cast.character(role, cast.pose(mot, .5), size=460, expression='laugh'), x, 766)
    t3 = t3.convert('RGB').crop((0, 160, 1920, 1080)).resize((1280, 613))
    t3full = wide(bg(seq[1]), tone=0).resize((1280, 720))
    t3full.paste(t3, (0, 107))
    for i, im in enumerate((t1, t2, t3full), 1):
        path = OUT / f'thumbnail_{i}.jpg'
        im.save(path, quality=92)
        out.append(path)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['build', 'order', 'preview', 'thumbnails'])
    a = p.parse_args()
    if a.command == 'order':
        seq, eps, score = order()
        for c in seq:
            print(c, eps[c]['group'], score[c], eps[c]['english_title'])
    elif a.command == 'preview':
        seq, eps, _ = order()
        sheet = Image.new('RGB', (960 * 2, 540 * 3))
        for j, tt in enumerate((.2, .9, 1.5, 2.0, 2.6, 2.95)):
            fr = transition_frame(tt, eps[seq[1]]['beats'][0]['production']['bg_id'], CAST_ORDER[j // 2], 0)
            sheet.paste(fr.resize((960, 540)), (960 * (j % 2), 540 * (j // 2)))
        sheet.save(ROOT / 'out/lot-a/.transition-preview.png')
        side_plate(eps[seq[0]]['beats'][0]['production']['bg_id']).save(ROOT / 'out/lot-a/.plate-preview.png')
    elif a.command == 'thumbnails':
        print([str(p) for p in thumbnails()])
    else:
        build()
        print([str(p) for p in thumbnails()])


if __name__ == '__main__':
    main()
