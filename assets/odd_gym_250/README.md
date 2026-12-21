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

The exporter creates PNG previews (256px, or 144x256 backgrounds), three extra samples per motion/effect, and 48 kHz mono PCM WAVs. Media stays in out/odd-gym-assets-250/ outside Git; regenerate when needed. The module exposes catalog(), render(asset,t,size), character(asset,channels,size), pose(asset,t) and write_wav(asset,path). t is normalized 0–1; pose channels are pixel-scale rig controls. Backgrounds are 9:16, and props/characters/VFX use transparent RGBA. Scale up for production and composite layers explicitly.

## QA and production hold

See ../../qa/odd-gym-250/ASSET_QA.csv, summary.json, proofs.json and episode_bindings.json. Technical score counts ten automated checks (one point per check); release gate for this pack is ten passes. SHA hashes identify generated outputs for the tested runtime. Image encodings may differ with Pillow version. Human visual/audio scores remain UNSCORED; technically valid does not mean cinematic 10/10. The sound presets are synthetic, not recordings, and require listening in context. The room layouts and rigs intentionally share a visual language and are reusable rather than 250 unrelated art styles.

film_requirements.tsv extracts 200 film IDs, props and VFX/SFX intents from the production matrix. Suggested episode bindings cover exact aliases and a few approximate VFX; unresolved terms remain for review. Background/motion choice and the precise FX/SFX timing still need shot-level integration. No finished films rendered, no upload, no paid service used. No pilot or production workflow has been changed.

Source art and sounds are newly authored procedural definitions for Odd Gym, not imported third-party clips or characters.
