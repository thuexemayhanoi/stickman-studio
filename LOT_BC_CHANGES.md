# Lots B and C (180 Shorts) — changes and decisions

Owner request: render the other 180 Odd Gym films like the 20 Lot A shorts, with the Claude API, and save each
short with its sound captions (SRT), thumbnail (JPG) and SEO metadata (JSON) to Google Drive. No long
compilation for these 180: the owner will assemble it later. No upload to YouTube/Facebook, no GPU.

## 1. Authoring with the Claude API

Lot A beat plans were written by hand (`scripts/odd_gym_matrix/lot_a.txt`, `STAGING`, `ABBREVIATIONS`,
`engine/lot_a_recipes.py`). The 180 others had only their matrix rows (one film row, three scene rows).
`scripts/odd_gym_matrix/lot_bc.py author` sends those rows, the story-prop catalog and three Lot A examples
to the Claude API (structured JSON output) and asks for the same four pieces per film:

| Piece | Format | Checked in code |
|---|---|---|
| Beat clauses | 3 / 8 / 5 Vietnamese clauses for scenes 1-3 | exact counts; the hero prop must be named by its catalog alias |
| Staging | 1-6 story prop IDs, hero first | IDs exist in the catalog, no set dressing, no duplicates |
| Description | 2 English sentences | — (the SEO step rewrites descriptions from the SEO matrix) |
| Recipe | one behaviour per prop slot per stage | behaviours limited to those implemented in `engine/lot_a.py` |

A plan that fails a check is sent back once or twice with the problems listed. All 180 passed
(`scripts/odd_gym_matrix/lot_bc_plans.json`). `lot_bc.py build` then runs the unchanged Lot A generator
(`production.episode`) on each plan, so the timelines keep the Lot A rhythm: 16 beats, hook in the first two
seconds, try/escalate/turn/end, no on-screen text. Timelines: `beats/lot-bc/OG-xxx.json`; recipes:
`engine/lot_bc_recipes.json`. Each timeline records `authoring.review = NOT_REVIEWED_BY_HUMAN`.

`beats/` itself still holds only the 20 Lot A timelines, so the Lot A runner, tests and matrix sheets are
unchanged.

## 2. Engine additions (Lots B+C only)

* **ROPE_SPLINE** (34 scenes) and **LIQUID_MASK** (20 scenes) were not needed by Lot A. They are covered
  by two simplified prop behaviours instead of a spline or mask renderer: `stretch` (the prop pulls long and
  waves like a band, then springs back) and `spill` (the prop tips, then settles flat and wide like a puddle).
* **Hero clearance** (`clear_hero`, set for every Lot B/C recipe): the automatic visual pass on the first
  renders flagged performers' legs passing through a large hero prop (exercise ball, box). A performer who
  stands inside the hero's footprint, plus its sideways travel, now steps out to the near side; if both end
  up on one side, the second takes the free side. Endings where A and B walk to meet keep their meeting point.
* **Hero framing**: the camera keeps the hero prop in frame when that costs up to 40 % of the zoom
  (Lot A: focus props, 15 %).
* **Wide frame** (`wide_frame`, 65 films): after the first full render the engine metric showed performers
  cut by the frame edge in 65 films (1,746 frames in all; worst OG-012, 253 frames), because hero clearance
  had pushed a performer close to the stage edge. For exactly those films (`WIDE_FRAME` in `lot_bc.py`) the
  performers are kept within x 80-460 and at most 370 apart, and the camera keeps a wider margin around
  them. The 65 films were re-rendered (each `QA.json` keeps the previous SHA under `rerender`); out-of-frame
  is now 0 in all 180. The other 115 films do not use the option: their staging was checked identical and
  they were not re-rendered (`fingerprint_refreshed` in their `QA.json`).

Lot A recipes and timelines are untouched (`tests/test_lot_bc.py` checks this).

## 3. MISSING items

The matrix lists 196 scenes with an unresolved asset intent. For Lots B+C no new asset was made: missing
VFX/SFX bindings stay empty (the generator only places cues that are bound), and the beat clauses carry the
action through prop behaviours and poses. This is a simplification of the matrix intent and the main reason
for a human review.

## 4. Output

`out/lot-bc/OG-xxx/`: `OG-xxx.mp4` (1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz), `cover.jpg`,
`contact.jpg`, `captions.srt` (English sound captions; there is no dialogue), `metadata.json` (title, tags and
hashtags from the SEO matrix, description polished by the Claude API, automatic visual notes) and `QA.json`.
Media are not in Git.

## 5. Claude API spend

Ledger: `qa/lot-bc/claude_api_usage.json` (cap $30 for this step; studio limit $50 including Lot A's $1.02).
448 calls, $12.16 in all: 181 beat-plan calls (one plan needed a second try) and 267 SEO/visual-check calls
(the 65 re-rendered films were checked again on their new contact sheets). Studio total with Lot A: $13.18.

## 6. Results

| Check | Result |
|---|---|
| Technical QA (ffprobe, 1080×1920, 30 fps, H.264/AAC 48 kHz, duration) | 180/180 `TECHNICAL_PASS` |
| Loudness / true peak (measured on the encoded MP4) | −15.3 to −14.9 LUFS, peak ≤ −1.0 dBTP |
| Engine metrics | 0 out-of-frame frames, 0 foot slide, 0 overlap frames |
| Durations | 19-30 s each, 73.5 min in all |
| Render time | 371 CPU-minutes of wall time at 4 jobs (mean 124 s per film) |
| Automatic visual pass (Claude API, advisory) | gag judged readable with sound off in 49/180; 922 notes, 309 marked major |
| Human review | not done: QA_200 Mobile/mute and Hình và âm stay "Chưa", score `UNSCORED` |

The automatic pass is a first reading of a contact sheet, not a verdict. It says most of these gags do not
yet read clearly on mute: the procedural actions are small and many matrix VFX/SFX intents are missing.
Treat the 180 as drafts that need a person to watch them before any of them is posted.
