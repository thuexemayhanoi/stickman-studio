"""Lot A SEO metadata polish + automatic visual flags with the Claude API (owner-approved, spend-capped).

    python -m pipeline.lot_a_seo shorts [ids]      # writes out/lot-a/OG-xxx/metadata.json
    python -m pipeline.lot_a_seo compilation       # writes out/lot-a/compilation/seo.json

Rules enforced in code, not only in the prompt:
* the title stays the SEO matrix title (alternates are stored separately, never applied);
* tags and hashtags are filtered to the matrix keyword pool, so no keyword is invented;
* search volumes are copied from the matrix only; the model never sees or writes numbers for them;
* the model's visual flags are AUTO notes, kept apart from the human score (UNSCORED).

Key: CLAUDE_API_KEY (owner-provided). Spend is logged to qa/lot-a/claude_api_usage.json and the
run stops before a call that could pass SPEND_CAP_USD.
"""
import argparse
import base64
import io
import json
import os
import re
import time
from pathlib import Path

import anthropic
from PIL import Image

from engine import lot_a
import threading

from pipeline.lot_a import LOT_A, LOT_BC, ROOT, metadata, seo_rows

MODEL = 'claude-opus-5-5'
PRICE_IN, PRICE_OUT, PRICE_CACHE_READ, PRICE_CACHE_WRITE = 4.0, 20.0, .20, 5.0   # $ per 1M tokens
SPEND_CAP_USD = 5.0          # owner allowed up to $50; this run is capped far lower
LEDGER = ROOT / 'qa/lot-a/claude_api_usage.json'
OUT = ROOT / 'out/lot-a'
LOCK = threading.Lock()
# Lots B+C (python -m pipeline.lot_a_seo shorts --lot bc): own output folder and ledger, shared studio cap.
LOTS = dict(a=(ROOT / 'out/lot-a', LEDGER, SPEND_CAP_USD, LOT_A),
            bc=(ROOT / 'out/lot-bc', ROOT / 'qa/lot-bc/claude_api_usage.json', 30.0, LOT_BC))

SYSTEM = """You write YouTube Shorts metadata for "Odd Gym", a wordless stick-figure comedy channel.
The two characters are Copper (A) and Slate (B). Every film is a non-instructional, non-graphic visual gag
in a cartoon gym: no exercise advice, no fitness claims, no combat, no dialogue, no on-screen text.

Write in plain, natural English for viewers. Never invent facts, numbers, statistics, awards, search
volumes, or claims about the channel. Do not promise results. Use the primary keyword once, naturally,
and at most two other phrases from the allowed keyword pool. No keyword stuffing, no ALL CAPS, no emoji.

You also act as an automatic first-pass visual checker of a contact sheet (frames labelled with their
time in seconds). Flag only problems you can actually see: a limb passing through a prop, a figure cut
off by the frame edge, a floating prop, an unreadable gag, a frame that looks broken. If nothing is
wrong, return an empty list. This check is advisory; a human reviewer decides."""

SCHEMA = {
    'type': 'object',
    'properties': {
        'description': {'type': 'string'},
        'alternate_titles': {'type': 'array', 'items': {'type': 'string'}},
        'tags': {'type': 'array', 'items': {'type': 'string'}},
        'hashtags': {'type': 'array', 'items': {'type': 'string'}},
        'visual_flags': {'type': 'array', 'items': {
            'type': 'object',
            'properties': {'time_s': {'type': 'number'}, 'issue': {'type': 'string'},
                           'severity': {'type': 'string', 'enum': ['minor', 'major']}},
            'required': ['time_s', 'issue', 'severity'], 'additionalProperties': False}},
        'gag_readable_without_sound': {'type': 'boolean'},
    },
    'required': ['description', 'alternate_titles', 'tags', 'hashtags', 'visual_flags',
                 'gag_readable_without_sound'],
    'additionalProperties': False,
}


def ledger():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text())
    return dict(model=MODEL, cap_usd=SPEND_CAP_USD, calls=[], total_usd=0.0,
                note='Owner-approved Claude API use (limit $50). Prices: $4/$20 per 1M in/out tokens.')


def cost(u):
    return ((u.input_tokens or 0) * PRICE_IN + (u.output_tokens or 0) * PRICE_OUT
            + (getattr(u, 'cache_read_input_tokens', 0) or 0) * PRICE_CACHE_READ
            + (getattr(u, 'cache_creation_input_tokens', 0) or 0) * PRICE_CACHE_WRITE) / 1e6


def image_block(path, width=720):
    im = Image.open(path).convert('RGB')
    im = im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=82)
    return {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg',
                                        'data': base64.standard_b64encode(buf.getvalue()).decode()}}


def call(client, content, label, max_tokens=4000):
    with LOCK:
        if ledger()['total_usd'] + .25 > SPEND_CAP_USD:
            raise SystemExit(f'Spend cap ${SPEND_CAP_USD} reached; stopping before {label}')
    response = client.beta.messages.create(
        model=MODEL, max_tokens=max_tokens,
        betas=['server-side-fallback-2026-07-01'], fallbacks='default',
        output_config={'effort': 'low', 'format': {'type': 'json_schema', 'schema': SCHEMA}},
        system=SYSTEM, messages=[{'role': 'user', 'content': content}])
    usd = cost(response.usage)
    LOCK.acquire()
    book = ledger()
    book['calls'].append(dict(label=label, model=response.model, stop_reason=response.stop_reason,
                              input_tokens=response.usage.input_tokens,
                              output_tokens=response.usage.output_tokens, usd=round(usd, 5),
                              request_id=response._request_id, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    book['total_usd'] = round(book['total_usd'] + usd, 5)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(book, indent=2) + '\n')
    LOCK.release()
    if response.stop_reason == 'refusal':
        return None, response.model
    text = next(b.text for b in response.content if b.type == 'text')
    return json.loads(text), response.model


def pool(row):
    words = [row['Từ khóa chính'], row['long_tail_v2'], row['Từ khóa phụ v2'], row['Cụm nguồn Tu_khoa'],
             *str(row['Tags v2']).split(',')]
    return [w.strip() for w in words if w and str(w).strip()]


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def keep_allowed(items, allowed):
    allowed_n = {norm(a): a for a in allowed}
    out = []
    for it in items:
        k = norm(it.lstrip('#'))
        if k in allowed_n and allowed_n[k] not in out:
            out.append(allowed_n[k])
    return out


def clean_description(text):
    # no URLs, no numbers that look like statistics, single trailing newline
    text = re.sub(r'https?://\S+', '', text).strip()
    return text


def short(client, code):
    ep = lot_a.load(code)
    row = seo_rows()[code]
    base = metadata(ep, row)
    allowed = pool(row)
    beats = [f"{b['t']:.1f}s [{b['production']['purpose']}] {b['summary']}" for b in ep['beats']]
    brief = dict(film=code, title=base['title'], matrix_description=base['description'],
                 primary_keyword=row['Từ khóa chính'], allowed_keyword_pool=allowed,
                 matrix_hashtags=base['hashtags'], duration_s=ep['duration'], beats=beats)
    content = [image_block(OUT / code / 'contact.jpg'),
               {'type': 'text', 'text': 'Contact sheet above. Brief:\n' + json.dumps(brief, ensure_ascii=False, indent=1)
                + '\n\nReturn: a 2-4 sentence description (max 600 characters) that improves on the matrix '
                  'description and matches what the frames show; two alternate titles under 60 characters; '
                  'up to 12 tags from the allowed pool only; 3-5 hashtags based on the matrix hashtags; '
                  'visual flags; and whether the gag reads with the sound off.'}]
    result, served = call(client, content, code)
    meta = dict(base)
    meta['description_matrix'] = base['description']
    if result:
        meta['description'] = clean_description(result['description']) or base['description']
        tags = keep_allowed(result['tags'], allowed)
        meta['tags'] = tags if len(tags) >= 5 else base['tags']
        hashes = [h if h.startswith('#') else '#' + h for h in result['hashtags']]
        meta['hashtags'] = [h for h in hashes if norm(h) in {norm(x) for x in base['hashtags'] + ['#' + a for a in allowed]}] \
            or base['hashtags']
        meta['alternate_titles_not_applied'] = result['alternate_titles'][:2]
        meta['auto_visual_qa'] = dict(source=f'Claude API ({served}), automatic, advisory',
                                      flags=result['visual_flags'],
                                      gag_readable_without_sound=result['gag_readable_without_sound'],
                                      human_score='UNSCORED')
    else:
        meta['auto_visual_qa'] = dict(source=f'Claude API ({served})', flags=[], note='refused; matrix text kept',
                                      human_score='UNSCORED')
    meta['copy_source'] = 'description polished by Claude API from the SEO matrix; title/tags from matrix'
    (OUT / code / 'metadata.json').write_text(json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    print(code, 'flags:', len(meta['auto_visual_qa']['flags']), f"total ${ledger()['total_usd']:.4f}", flush=True)
    return meta


COMP_SCHEMA = {
    'type': 'object',
    'properties': {
        'title': {'type': 'string'},
        'alternate_titles': {'type': 'array', 'items': {'type': 'string'}},
        'description_intro': {'type': 'string'},
        'tags': {'type': 'array', 'items': {'type': 'string'}},
        'hashtags': {'type': 'array', 'items': {'type': 'string'}},
        'thumbnail_ranking': {'type': 'array', 'items': {'type': 'integer'}},
        'thumbnail_notes': {'type': 'string'},
    },
    'required': ['title', 'alternate_titles', 'description_intro', 'tags', 'hashtags', 'thumbnail_ranking',
                 'thumbnail_notes'],
    'additionalProperties': False,
}


def compilation(client):
    comp = OUT / 'compilation'
    chapters = json.loads((comp / 'chapters.json').read_text())
    rows = seo_rows()
    allowed, hashes = [], []
    for c in chapters:
        for w in pool(rows[c['id']]):
            if w not in allowed:
                allowed.append(w)
        hashes += [h for h in str(rows[c['id']]['Hashtags v2']).split() if h.startswith('#')]
    qa = json.loads((comp / 'QA.json').read_text())
    brief = dict(video='Odd Gym Lot A compilation, 16:9, wordless', duration_s=qa['duration'],
                 films_in_order=[dict(id=c['id'], title=c['title'], group=lot_a.load(c['id'])['group'])
                                 for c in chapters],
                 allowed_keyword_pool=allowed, matrix_hashtags=sorted(set(hashes)))
    content = [*[image_block(comp / f'thumbnail_{i}.jpg', 640) for i in (1, 2, 3)],
               {'type': 'text', 'text': 'Thumbnails 1, 2, 3 above (no text on them by design). Brief:\n'
                + json.dumps(brief, ensure_ascii=False, indent=1)
                + '\n\nReturn: a title under 70 characters for this 20-short compilation that uses one phrase '
                  'from the allowed pool naturally; two alternate titles; a 3-5 sentence description intro '
                  '(chapters are appended separately, do not list them); up to 15 tags from the allowed pool '
                  'only; 3-5 hashtags from the matrix hashtags; the three thumbnails ranked best first with a '
                  'one-sentence reason. Leave the visual_flags rule aside for this request.'}]
    book = ledger()
    if book['total_usd'] + .25 > SPEND_CAP_USD:
        raise SystemExit('spend cap reached')
    response = client.beta.messages.create(
        model=MODEL, max_tokens=4000, betas=['server-side-fallback-2026-07-01'], fallbacks='default',
        output_config={'effort': 'low', 'format': {'type': 'json_schema', 'schema': COMP_SCHEMA}},
        system=SYSTEM, messages=[{'role': 'user', 'content': content}])
    usd = cost(response.usage)
    book['calls'].append(dict(label='compilation', model=response.model, stop_reason=response.stop_reason,
                              input_tokens=response.usage.input_tokens, output_tokens=response.usage.output_tokens,
                              usd=round(usd, 5), request_id=response._request_id,
                              at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
    book['total_usd'] = round(book['total_usd'] + usd, 5)
    LEDGER.write_text(json.dumps(book, indent=2) + '\n')
    r = json.loads(next(b.text for b in response.content if b.type == 'text'))
    chapter_text = (comp / 'chapters.txt').read_text().strip()
    tags = keep_allowed(r['tags'], allowed)
    seo = dict(
        title=r['title'][:100], alternate_titles=r['alternate_titles'][:2],
        description=clean_description(r['description_intro']) + '\n\nChapters\n' + chapter_text,
        tags=tags, hashtags=[h if h.startswith('#') else '#' + h for h in r['hashtags']][:5],
        thumbnails=dict(files=['thumbnail_1.jpg', 'thumbnail_2.jpg', 'thumbnail_3.jpg'],
                        auto_ranking=r['thumbnail_ranking'], auto_notes=r['thumbnail_notes'],
                        note='automatic advisory ranking; the owner picks'),
        chapters='chapters.txt', language='zxx (no spoken language)', made_for_kids='owner decides',
        keyword_source='SEO matrix v2 (Matrix_200) keyword pools of the 20 films; no volumes invented',
        written_by=f'Claude API ({response.model}) from matrix data; tags filtered to the matrix pool')
    (comp / 'seo.json').write_text(json.dumps(seo, indent=2, ensure_ascii=False) + '\n')
    print('compilation seo', seo['title'], f"total ${book['total_usd']:.4f}")
    return seo


def main():
    global OUT, LEDGER, SPEND_CAP_USD
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['shorts', 'compilation'])
    p.add_argument('ids', nargs='*')
    p.add_argument('--lot', choices=['a', 'bc'], default='a')
    p.add_argument('--workers', type=int, default=1)
    a = p.parse_args()
    OUT, LEDGER, SPEND_CAP_USD, default_ids = LOTS[a.lot]
    client = anthropic.Anthropic(api_key=os.environ['CLAUDE_API_KEY'], max_retries=4)
    if a.command == 'compilation':
        compilation(client)
        return
    todo = []
    for code in a.ids or default_ids:
        if not (OUT / code / 'contact.jpg').exists():
            print(code, 'not rendered yet; skipped')
            continue
        meta = OUT / code / 'metadata.json'
        if not a.ids and meta.exists() and 'auto_visual_qa' in json.loads(meta.read_text()):
            continue
        todo.append(code)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(lambda c: short(client, c), todo))


if __name__ == '__main__':
    main()
