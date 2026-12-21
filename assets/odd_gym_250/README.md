# Odd Gym — original 250-asset CPU pack

Separate extension to the 200-film production matrix. Does not change the 269 sports entries, locked pilot engine, publishing workflows or the existing 12 clips.

| Kind | Count |
|---|---:|
| Character rigs (Copper / Slate) | 2 |
| Vertical backgrounds | 10 |
| Props (procedural silhouettes and variants) | 150 |
| Keyframed motions | 25 |
| Animated visual effects | 20 |
| Synthesized audio cues | 43 |
| Total | 250 |

## Export and verify

From the repository root, using Python and Pillow (tested with Python 3.12 / Pillow 13.0.0):

```sh
python -m assets.odd_gym_250.qa
python -m unittest discover -s tests -p test_odd_gym_250.py
```

The exporter creates PNG previews (512px, or 288x512 backgrounds), three extra samples per motion/effect, and 48 kHz mono PCM WAVs. Media stays in out/odd-gym-assets-250/ outside Git; regenerate when needed. The module exposes catalog(), render(asset,t,size), character(asset,channels,size), pose(asset,t) and write_wav(asset,path). t is normalized 0–1; pose channels are pixel-scale rig controls. Backgrounds are 9:16, and props/characters/VFX use transparent RGBA. Scale up for production and composite layers explicitly.

## QA and production hold

See ../../qa/odd-gym-250/ASSET_QA.csv, summary.json, proofs.json and episode_bindings.json. Technical score counts ten automated checks (one point per check); technical gate for this pack is ten passes. SHA hashes identify generated outputs for the tested runtime. Image encodings may differ with Pillow version. Human visual/audio scores remain UNSCORED; technically valid does not mean cinematic 10/10. The sound presets are synthetic, not recordings, and require listening in context. The room layouts and rigs intentionally share a visual language and are reusable rather than 250 unrelated art styles.

film_requirements.tsv extracts 200 film IDs, props and VFX/SFX intents from the production matrix. Suggested episode bindings cover exact aliases and a few approximate VFX; unresolved terms remain for review. Background/motion choice and the precise FX/SFX timing still need shot-level integration. No finished films rendered, no upload, no paid service used. No pilot or production workflow has been changed.

Source art and sounds are newly authored procedural definitions for Odd Gym, not imported third-party clips or characters.

## V2 — material, rig, motion, set and audio polish

All 250 stable IDs retain their semantic recipes. The output path is now rendered
with 3x logical-coordinate drawing, directional material shading, internal edge
highlights, ten distinct layered environments, two-bone IK with fixed limb
lengths, reaction faces, monotone cubic motion, temporal VFX envelopes and
material-specific synthesized cue envelopes. No added third-party media.

```sh
python -m assets.odd_gym_250.qa --out out/odd-gym-assets-250-v2
python -m unittest discover -s tests
python -m pipeline.studio validate
python -m pipeline.odd_gym validate
```

V2 exports 512px previews (288x512 scenes). The QA ledger contains the original
10-point technical gate and a second **10-point measured quality proxy**.
Pass requires 10/10 technical plus at least 7/10 quality proxy. The proxy checks
changed V1 output at the same size, decodability/reproducibility, valid unique
output, and kind-specific measurable criteria: transparency and bounds, 128px
silhouette/detail, resolution, temporal variety and bounds, alternate rig pose;
or audio peak, RMS, DC, onset, tail, sample-step and format. Each check and metric
is retained in proofs.json, and gaps are retained rather than hidden.
V1 preview hashes are pinned in v1_hashes.json for the same-size comparison.
Neither this proxy nor the technical gate is a human aesthetic or audio
listening score. Human review remains UNSCORED and the production hold remains.
