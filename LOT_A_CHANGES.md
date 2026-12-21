# Lot A — changes made to render the 20 shorts

Scope: the 20 Lot A films only (OG-001, 002, 021, 022, 041, 042, 061, 062, 081, 082, 101, 102, 121, 122,
141, 142, 161, 162, 181, 182). The owner authorised final-length renders of these 20 and one compilation.
The 12-clip pilot runner (`engine/odd_gym.py`, `pipeline/odd_gym.py`), the sports slate and the
existing asset packs are unchanged. Beat files in `beats/` are read, never rewritten: every change
below is applied at render time by `engine/lot_a.py` and `engine/lot_a_recipes.py`.

## 1. Engine features added (only those Lot A uses)

Counts are scenes in `Phan_canh_600` (column ENGINE_FEATURE) that belong to Lot A.

| Feature | Lot A scenes | Where | What it does |
|---|---|---|---|
| PARALLAX | 60 | `frame()`, `bg_layers()` | 4 layers (back .18, mid .44, floor .75, foreground 1.0) move against the camera at their own rate |
| PROP_RIG | 35 | `behaviour()`, `placed_sprite()` | props rotate about their floor contact point and play a behaviour (hide, roll, bounce, hop, tilt, tip, bow, sway, spin, press, glow, grow, ripple, fold, shrink, slide, hit, float, wobble) |
| SPAWN_SNAP | 18 | `prop_state()` | props that appear pop in with overshoot; snap films ease with overshoot between poses |
| MESH_MORPH | 10 | `warp()` | 6×6 mesh warp for wave, bend and fold |
| OCCLUSION_HIDE | 8 | `frame()` | depth sort of props and performers, contact shadows under every object, hide-behind behaviour |
| SQUASH_STRETCH | 6 | `behaviour('bounce')` | area-preserving squash on landing |
| FOOT_LOCK | 5 + every walk | `plan_gaits()`, `gait_state()` | planted feet do not move; steps alternate; destination stance is exact |
| REFLECTION | 3 | `reflect()` | mirror shows a flipped, tinted copy of the target prop clipped to the glass |
| Faces | all | `draw_actor()` | the 8 v2 expressions and the side view while walking |
| Walk / run cycles | all with travel | `plan_gaits()` | OG-MOT-026/027/038 drive the legs; running in place jogs |

Not implemented because no Lot A scene uses them: ROPE_SPLINE, LIQUID_MASK.

## 2. Staging changes applied at render time

* **Stage squeeze** (`STAGE_SQUEEZE = .8`): actor, prop and FX x positions move 20% toward centre so the
  pair reads at phone size.
* **Prop size** (`PROP_GROW = 1.5`, set dressing ×1.15): props were drawn for a wider shot.
* **Camera zoom**: medium wide 1.34, medium 3/4 1.56, close reveal 1.85 pulling back to 1.45, match cut 1.34.
  The camera keeps both performers in frame and, when it costs at most 15% of the zoom, the focus props too.
* **Props moved back**: a non-hero prop standing where a performer stands moves up 46 px and to 86% scale
  (it reads as further back). Counted per film in `QA.json` → `engine_metrics.moved_back_props`.
* **Recipes** (`engine/lot_a_recipes.py`): most authored beats keep props static and describe the action in
  the summary. Each film has a recipe that maps the summary to a prop behaviour per beat purpose
  (hook / thử / leo thang / lật / kết). These are editorial readings of the summaries.
* **Approach blocking**: OG-061 (92 px apart), OG-062 (120) and OG-081 (110) bring the pair face to face for
  the ending; OG-061 also meets the hands.
* **Last beat**: props hold their final pose (fixed after the trial render: they faded out).
* **Contact point**: sprites sit on the real bottom of their drawing, so small props no longer float above
  their shadow (fixed after the trial render).
* **Depth scale**: props placed further back than the floor line are drawn smaller (×0.62–1.0), so a
  back-row prop no longer reads as floating at waist height (fixed after the automatic visual pass).
* **Cast shadow**: the actors' cast shadow is flattened onto the floor (height ×0.32, opacity 0.30); it
  used to read as a grey shape in the air.
* **OG-VFX-016**: drawn squashed flat on the floor (height ×0.26); upright it read as a ghost figure.
* **Focus props in frame**: on close shots the camera keeps the focus prop (mirror, board) in frame when
  that costs at most 15 % of the zoom.

## 3. MISSING items in Lot A (from `matrix/odd-gym/MISSING_v2.csv`)

| Scene | Missing | Resolution |
|---|---|---|
| OG-061-S01..S03 | VFX: high five read wrongly; hand contact at the end | Simplified: no new VFX. The pair walks face to face (approach) and the hands meet on the final beat; the existing pop VFX marks contact |
| OG-122-S02 | SFX: turning | Covered by the `spin` prop behaviour with existing cues; no new asset |

No new external asset was used. The supporting cast (section 5) is new, original and procedural.

## 4. Sound

Mix: room tone per beat, the film's rhythm loop under it, cues at the beat's sound frame, footsteps at
each step, behaviour cues (bounce, hop, press, hit). Loudness: gain to −15 LUFS, then a true-peak limiter
(4× oversampled, −2 dBFS), repeated until −15 ±0.3 LUFS and ≤ −1.2 dBTP. The first trial used ffmpeg
`loudnorm` in linear mode, which could not reach −15 LUFS under the peak limit (−18 LUFS); it was replaced.

AAC encoding can move the result: in the first full batch OG-102 measured −16.6 LUFS and OG-121 −0.5 dBTP
after encoding. `settle_audio` now measures the encoded MP4 itself and, when it is outside −15 ±0.7 LUFS or
above −1.0 dBTP, lowers the limiter ceiling or shifts the target and remuxes (up to 4 tries). The `remix`
command rebuilds the audio of existing renders without re-rendering video. All 20 pass after encoding.

Captions: `captions.srt` is an English sound-caption track (there is no dialogue).

## 5. Supporting cast (compilation only)

`assets/odd_gym_cast`: Coach Juniper (tall, trapezoid torso, cap, whistle, clipboard), Pip (small, big
round head) and Bolt-114 (robot derived from OG-PROP-114). Each has 8 expressions, front/side/back views
and 6 motion loops, license `LicenseRef-StudioOriginal`. Automatic QA: `qa/odd-gym-cast/summary.json`;
contact sheet: `out/odd-gym-cast/contact-sheet.png`. None of them appears in the 20 shorts; they appear
only by the door in the compilation transitions.

## 6. Claude API (owner-approved)

`pipeline/lot_a_seo.py` uses the Claude API (owner limit $50; this run is capped at $5) to polish the
English description of each short from the SEO matrix, and to give an automatic first-pass reading of each
contact sheet. Titles stay the matrix titles. Tags and hashtags are filtered to the matrix keyword pool.
Search volumes come from the matrix only. The model's visual notes are stored as `auto_visual_qa` and
are not a human score: `human_score` stays `UNSCORED`. Spend is in `qa/lot-a/claude_api_usage.json`.

## 7. Workbook and existing tests

`pipeline/lot_a_workbook.py` patches only the QA_200 cells it owns, directly in the sheet XML, and copies
every other part of the XLSX unchanged. Saving through openpyxl dropped the cached formula results that the
matrix generator stores (the matrix tests read them with `data_only=True`). Two assertions in
`tests/test_odd_gym_matrix_v2.py` required every QA_200 row to stay at "Chưa": they now allow exactly the
Render, Kỹ thuật MP4, evidence, SHA, master path and render-time cells of the rendered Lot A films, and still
require Mobile/mute, Hình và âm, the reviewer columns (`UNSCORED`) and the verdict (`CHƯA NGHIỆM THU`) to be
unchanged. All other cells must still equal the original workbook.
