"""Lots B and C (the 180 films outside Lot A): Claude-authored beat plans, then frame-locked timelines.

    python -m scripts.odd_gym_matrix.lot_bc author [ids] [--workers 6]   # Claude API, cached per film
    python -m scripts.odd_gym_matrix.lot_bc build                         # beats/lot-bc + recipes JSON

Lot A was authored by hand (lot_a.txt, STAGING, ABBREVIATIONS, engine/lot_a_recipes.py). For the other 180
films the same four pieces are written by the Claude API from the film's matrix row and its three scene
rows, in the same format, then checked in code before any timeline is built:

* 3 / 8 / 5 wordless beat clauses for the three scenes (the Lot A rhythm: hook, try/escalate, turn/end);
* 1-6 story props from the asset catalog (no set dressing), the first one is the hero;
* a two-sentence English description;
* a staging recipe that uses only behaviours implemented in engine/lot_a.py.

Owner-approved API use (limit $50 for the whole studio; this step stops at SPEND_CAP_USD). Spend is logged
to qa/lot-bc/claude_api_usage.json. The output is editorial direction; nothing here is a human review.
"""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import threading
import time

from openpyxl import load_workbook

from assets.odd_gym_250 import catalog as base_catalog
from assets.odd_gym_250.qa import dump
from assets.odd_gym_v2 import catalog as v2_catalog
from . import production
from .bindings import CatalogMatcher, norm
from .workbook import PRODUCTION, ROOT, records, versioned

MODEL = 'claude-opus-5-5'
PRICE_IN, PRICE_OUT, PRICE_CACHE_READ, PRICE_CACHE_WRITE = 4.0, 20.0, .20, 5.0   # $ per 1M tokens
SPEND_CAP_USD = 30.0
LEDGER = ROOT / 'qa/lot-bc/claude_api_usage.json'
PLANS = Path(__file__).with_name('lot_bc_plans.json')
BEATS = ROOT / 'beats/lot-bc'
RECIPES = ROOT / 'engine/lot_bc_recipes.json'
COUNTS = (3, 8, 5)
BEHAVIOURS = ('roll', 'bounce', 'hop', 'tilt', 'tip', 'bow', 'sway', 'spin', 'press', 'glow', 'grow',
              'ripple', 'fold', 'shrink', 'slide', 'hit', 'float', 'wobble', 'stretch', 'spill')
STAGES = ('hook', 'mid', 'turn', 'end')
MUSIC = tuple(f'OG-SFX-{n:03}' for n in range(74, 82))
LOCK = threading.Lock()
# Films whose first render had performers cut by the frame edge (engine metric out_of_frame > 0):
# their recipes get 'wide_frame' (performers kept within x 80-460 and a wider camera margin).
WIDE_FRAME = frozenset({'OG-003', 'OG-005', 'OG-006', 'OG-010', 'OG-011', 'OG-012', 'OG-013', 'OG-016', 'OG-024', 'OG-025', 'OG-026', 'OG-029', 'OG-033', 'OG-036', 'OG-037', 'OG-040', 'OG-044', 'OG-048', 'OG-049', 'OG-051', 'OG-052', 'OG-054', 'OG-057', 'OG-066', 'OG-069', 'OG-073', 'OG-074', 'OG-075', 'OG-076', 'OG-080', 'OG-084', 'OG-086', 'OG-089', 'OG-092', 'OG-096', 'OG-098', 'OG-111', 'OG-112', 'OG-117', 'OG-118', 'OG-120', 'OG-125', 'OG-128', 'OG-132', 'OG-133', 'OG-134', 'OG-135', 'OG-150', 'OG-158', 'OG-159', 'OG-164', 'OG-165', 'OG-167', 'OG-170', 'OG-171', 'OG-177', 'OG-179', 'OG-180', 'OG-183', 'OG-186', 'OG-188', 'OG-189', 'OG-192', 'OG-198', 'OG-199'})

STAGE_SCHEMA = {'type': 'string', 'enum': [*BEHAVIOURS, 'none']}
SCHEMA = {
    'type': 'object',
    'properties': {
        'title_vi': {'type': 'string'},
        'scene1': {'type': 'array', 'items': {'type': 'string'}},
        'scene2': {'type': 'array', 'items': {'type': 'string'}},
        'scene3': {'type': 'array', 'items': {'type': 'string'}},
        'staging': {'type': 'array', 'items': {'type': 'string'}},
        'description_en': {'type': 'string'},
        'cover_offset_s': {'type': 'integer'},
        'loop_note': {'type': 'string'},
        'recipe': {
            'type': 'object',
            'properties': {
                'slots': {'type': 'array', 'items': {
                    'type': 'object',
                    'properties': {'slot': {'type': 'integer'},
                                   **{s: STAGE_SCHEMA for s in STAGES}},
                    'required': ['slot', *STAGES], 'additionalProperties': False}},
                'snap': {'type': 'boolean'},
                'approach_gap': {'type': 'integer'},
                'cast_shadow': {'type': 'boolean'},
                'music': {'type': 'string', 'enum': list(MUSIC)},
            },
            'required': ['slots', 'snap', 'approach_gap', 'cast_shadow', 'music'],
            'additionalProperties': False,
        },
    },
    'required': ['title_vi', 'scene1', 'scene2', 'scene3', 'staging', 'description_en', 'cover_offset_s',
                 'loop_note', 'recipe'],
    'additionalProperties': False,
}


def story_props(assets):
    return [a for a in assets if a['kind'] == 'prop' and not a['params'].get('dressing')]


def system_prompt(assets):
    props = '\n'.join(f"{a['id']} | {a['name']} | {', '.join(a.get('aliases') or [a['name']])}"
                      for a in story_props(assets))
    examples = []
    plans = production.plans()
    for key in ('001', '021', '162'):
        header, scenes = plans[key]
        recipe = {k: v for k, v in __import__('engine.lot_a_recipes', fromlist=['RECIPES']).RECIPES[f'OG-{key}'].items()}
        examples.append(json.dumps(dict(
            film=f'OG-{key}', title_vi=header[0], scene1=scenes[0], scene2=scenes[1], scene3=scenes[2],
            staging=[f'OG-PROP-{n:03}' for n in production.STAGING[key]],
            description_en=production.ABBREVIATIONS[key], cover_offset_s=int(header[1]), loop_note=header[2],
            engine_recipe=repr(recipe)), ensure_ascii=False))
    return f"""You are the gag director of "Odd Gym", a wordless 2D stick-figure comedy for YouTube Shorts.
Two performers: A (Copper) and B (Slate). Every film is a gentle, non-instructional, non-graphic visual gag
about an object with a strange will of its own. No exercise advice, no fitness claims, no combat, no injury,
no dialogue and no on-screen text. The gag must read on a phone with the sound off.

For one film you receive its matrix row and its three scene rows (Vietnamese). Write the beat plan:

1. scene1: exactly 3 clauses (hook, 0-2 s): the odd behaviour must be visible in the first clause.
   scene2: exactly 8 clauses (first 4 = try, last 4 = escalate). scene3: exactly 5 clauses (first 3 = turn,
   last 2 = ending). Each clause is one short Vietnamese sentence describing one visible action, written in
   the style of the examples. Name the performer (A, B, or "A và B") and the prop. When a clause involves a
   prop, write that prop's Vietnamese alias exactly as listed below, so the engine can find it.
   Use verbs the engine reads: lăn, trượt, nhấc, nhô, bật lên, nghiêng, lệch, đặt, đáp, đứng yên, cúi, chỉ,
   đẩy, kéo, ngồi, chạy theo, đi qua, nhìn, giật mình, nhíu mày, cười, thở dốc.
   Follow the scene rows' story and ending. Keep it physically simple: the engine animates props with a
   small set of behaviours and the performers with poses and walks; there are no hands holding small objects.
2. staging: 1 to 6 prop IDs from the catalog below, hero first. Prefer the props the matrix names.
   Use a prop at most once.
3. description_en: two plain English sentences like the examples (no numbers, no claims).
4. cover_offset_s: seconds after the start of scene 3 where the payoff frame is (1 to scene3 length - 1).
5. loop_note: one English sentence on how the last frame matches the opening frame.
6. recipe: for each staging slot (1 = first prop) choose one behaviour per stage (hook, mid, turn, end) from:
   {', '.join(BEHAVIOURS)} or "none". roll/slide move sideways, bounce/hop jump, tilt/tip/wobble rotate,
   bow/sway/grow bend, spin turns, press/hit squash, glow pulses, ripple waves (cloth, belts, water),
   fold folds (paper, mats), shrink, float hovers, stretch lengthens like a rope or band, spill tips and
   flattens like a liquid. snap: true when objects appear, copy or swap. approach_gap: 80-130 if A and B
   meet face to face at the end, else 0. cast_shadow: true if the hero's shadow matters to the gag.
   music: one quiet percussion loop ID.

Prop catalog (ID | name | Vietnamese aliases):
{props}

Hand-authored examples from Lot A (engine_recipe is the engine's own format; you answer in the JSON schema):
{chr(10).join(examples)}"""


def ledger():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text())
    return dict(model=MODEL, cap_usd=SPEND_CAP_USD, calls=[], total_usd=0.0,
                note='Owner-approved Claude API use (studio limit $50). Prices: $4/$20 per 1M in/out tokens.')


def cost(u):
    return ((u.input_tokens or 0) * PRICE_IN + (u.output_tokens or 0) * PRICE_OUT
            + (getattr(u, 'cache_read_input_tokens', 0) or 0) * PRICE_CACHE_READ
            + (getattr(u, 'cache_creation_input_tokens', 0) or 0) * PRICE_CACHE_WRITE) / 1e6


def film_brief(film, scenes, matcher):
    hdr = ('id', 'group', 'lot', 'english_title', 'duration_s', 'difficulty', 'setting', 'props', 'mechanic',
           'sound')
    rows = [dict(zip(hdr, film[1:11]))]
    for s in scenes:
        b = matcher.shot(film, s)
        rows.append(dict(scene=s[3], start_s=s[4], end_s=s[5], beat=s[8], action=s[9], camera=s[10],
                         animation=s[11], sound=s[12], suggested_props=b['prop']))
    return json.dumps(rows, ensure_ascii=False, default=str)


def check(plan, film, scenes, assets):
    """Return a list of problems; an empty list means the plan can be built."""
    errs = []
    for n, key in zip(COUNTS, ('scene1', 'scene2', 'scene3')):
        if len(plan[key]) != n:
            errs.append(f'{key} needs exactly {n} clauses, got {len(plan[key])}')
        if any(not c.strip() or '|' in c for c in plan[key]):
            errs.append(f'{key}: empty clause or "|" in a clause')
    ids = {a['id']: a for a in story_props(assets)}
    st = plan['staging']
    if not 1 <= len(st) <= 6 or len(set(st)) != len(st) or any(p not in ids for p in st):
        errs.append(f'staging must be 1-6 distinct story prop IDs from the catalog, got {st}')
    span = scenes[2][5] - scenes[2][4]
    if not 1 <= plan['cover_offset_s'] <= span - 1:
        errs.append(f'cover_offset_s must be 1..{span - 1}')
    slots = [s['slot'] for s in plan['recipe']['slots']]
    if any(not 1 <= s <= len(st) for s in slots) or len(set(slots)) != len(slots):
        errs.append('recipe slots must be distinct numbers within staging')
    if not 0 <= plan['recipe']['approach_gap'] <= 140:
        errs.append('approach_gap must be 0 or 80-130')
    if not errs:
        text = ' ' + norm(' '.join(plan['scene1'] + plan['scene2'] + plan['scene3'])) + ' '
        named = [p for p in st if any(' ' + norm(l) + ' ' in text for l in (*ids[p].get('aliases', []),
                                                                            ids[p]['name']) if norm(l))]
        if st[0] not in named:
            errs.append(f'the hero prop {st[0]} is never named by its Vietnamese alias in the clauses')
    return errs


def author_one(client, system, code, film, scenes, matcher, assets):
    brief = film_brief(film, scenes, matcher)
    messages = [{'role': 'user', 'content': f'Film matrix rows:\n{brief}\n\nWrite the beat plan for {code}.'}]
    for attempt in range(3):
        with LOCK:
            book = ledger()
            if book['total_usd'] + .4 > SPEND_CAP_USD:
                raise SystemExit(f'Spend cap ${SPEND_CAP_USD} reached (${book["total_usd"]:.3f}); stopping at {code}')
        r = client.beta.messages.create(
            model=MODEL, max_tokens=8000, betas=['server-side-fallback-2026-07-01'], fallbacks='default',
            output_config={'effort': 'medium', 'format': {'type': 'json_schema', 'schema': SCHEMA}},
            system=[{'type': 'text', 'text': system, 'cache_control': {'type': 'ephemeral'}}],
            messages=messages)
        usd = cost(r.usage)
        with LOCK:
            book = ledger()
            book['calls'].append(dict(label=f'plan {code} try {attempt + 1}', model=r.model,
                                      stop_reason=r.stop_reason, input_tokens=r.usage.input_tokens,
                                      cache_read=getattr(r.usage, 'cache_read_input_tokens', 0),
                                      output_tokens=r.usage.output_tokens, usd=round(usd, 5),
                                      request_id=r._request_id,
                                      at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
            book['total_usd'] = round(book['total_usd'] + usd, 5)
            LEDGER.parent.mkdir(parents=True, exist_ok=True)
            LEDGER.write_text(json.dumps(book, indent=2) + '\n')
        if r.stop_reason in ('refusal', 'max_tokens'):
            raise RuntimeError(f'{code}: stop_reason {r.stop_reason}')
        text = next(b.text for b in r.content if b.type == 'text')
        plan = json.loads(text)
        errs = check(plan, film, scenes, assets)
        if not errs:
            plan['model'] = r.model
            return plan
        messages += [{'role': 'assistant', 'content': text},
                     {'role': 'user', 'content': 'Fix these problems and answer again in full:\n- '
                      + '\n- '.join(errs)}]
    raise RuntimeError(f'{code}: plan still invalid after 3 tries: {errs}')


def matrix():
    wb = load_workbook(versioned(PRODUCTION), data_only=True)
    films = records(wb['Phim_200'])
    by_scene = defaultdict(list)
    for s in records(wb['Phan_canh_600']):
        by_scene[s[2]].append(s)
    return films, by_scene


def targets(films):
    return [f for f in films if f[3] != 'A - Thử 20']


def author(ids, workers):
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ['CLAUDE_API_KEY'], max_retries=4)
    assets = base_catalog() + v2_catalog()
    matcher = CatalogMatcher(assets)
    films, by_scene = matrix()
    system = system_prompt(assets)
    done = json.loads(PLANS.read_text()) if PLANS.exists() else {}
    todo = [f for f in targets(films) if (not ids or f[1] in ids) and f[1] not in done]
    print(len(todo), 'films to author', flush=True)

    def work(film):
        code = film[1]
        try:
            plan = author_one(client, system, code, film, by_scene[code], matcher, assets)
        except RuntimeError as e:
            print('FAILED', e, flush=True)
            return
        with LOCK:
            cur = json.loads(PLANS.read_text()) if PLANS.exists() else {}
            cur[code] = plan
            PLANS.write_text(json.dumps(dict(sorted(cur.items())), indent=1, ensure_ascii=False) + '\n')
        print(code, 'ok', f"${ledger()['total_usd']:.3f}", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, todo))


def engine_recipe(plan, code):
    out = dict(props={}, music=plan['recipe']['music'], clear_hero=True)
    if code in WIDE_FRAME:
        out['wide_frame'] = True
    stage_purposes = dict(hook=('hook',), mid=('thử', 'leo thang'), turn=('lật',), end=('kết',))
    for s in plan['recipe']['slots']:
        rule = {}
        for stage, purposes in stage_purposes.items():
            if s[stage] != 'none':
                for p in purposes:
                    rule[p] = s[stage]
        if rule:
            out['props'][f"p{s['slot']}"] = rule
    if plan['recipe']['snap']:
        out['snap'] = True
    if plan['recipe']['approach_gap'] >= 80:
        out['approach'] = ['kết', plan['recipe']['approach_gap']]
    if plan['recipe']['cast_shadow'] and len(plan['staging']) > 1:
        out['cast_shadow'] = ['p1', 'p2']
    return out


def build():
    assets = base_catalog() + v2_catalog()
    matcher = CatalogMatcher(assets)
    films, by_scene = matrix()
    plans = json.loads(PLANS.read_text())
    dress = production.film_dressing([a for a in v2_catalog()], films)
    BEATS.mkdir(parents=True, exist_ok=True)
    recipes = {}
    for film in targets(films):
        code = film[1]
        plan = plans.get(code)
        if not plan:
            continue
        errs = check(plan, film, by_scene[code], assets)
        if errs:
            raise ValueError(f'{code}: {errs}')
        key = code[-3:]
        production.STAGING[key] = tuple(int(p.rsplit('-', 1)[1]) for p in plan['staging'])
        production.ABBREVIATIONS[key] = plan['description_en']
        screen = ((plan['title_vi'], plan['cover_offset_s'], plan['loop_note']),
                  [plan['scene1'], plan['scene2'], plan['scene3']])
        ep = production.episode(film, by_scene[code], screen, matcher, dress[code])
        ep['authoring'] = dict(plan_source='scripts/odd_gym_matrix/lot_bc_plans.json', model=plan.get('model'),
                               review='NOT_REVIEWED_BY_HUMAN')
        dump(BEATS / f'{code}.json', ep)
        recipes[code] = engine_recipe(plan, code)
    RECIPES.write_text(json.dumps(recipes, indent=1, ensure_ascii=False) + '\n')
    print(len(recipes), 'timelines built')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['author', 'build'])
    p.add_argument('ids', nargs='*')
    p.add_argument('--workers', type=int, default=6)
    a = p.parse_args()
    if a.command == 'author':
        author(set(a.ids), a.workers)
    else:
        build()


if __name__ == '__main__':
    main()
