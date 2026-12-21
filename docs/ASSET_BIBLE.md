# Asset bible · phase 1

The CPU catalog is an original, deterministic source library. Each asset has
a stable ID, kind, label, tags, provenance, licensing metadata and executable
parameters. No third-party art, motion capture, voices, music or audio clips
are embedded or downloaded. The sound presets are procedural and can be
mixed to WAV in memory. These are configurable definitions, not 269 exported
images, animation clips or WAVs.

| Kind | IDs | Count | Payload |
|---|---|---:|---|
| Characters | CHAR-01–12 | 12 | Distinct character palettes, silhouette markers, rig proportions |
| Basic motion | BASIC-01–40 | 40 | Pose tracks, timing and easing |
| Sports motion | SPORT-01–80 | 80 | Four stylized variants of 20 theatrical pose motifs |
| Combos | COMBO-01–30 | 30 | Three source clip IDs, normalized timing and a compiled track |
| Backgrounds | BG-01–12 | 12 | Screen-safe original stage palettes and patterns |
| Cameras | CAM-01–10 | 10 | Framing, pan, zoom and ease |
| VFX | VFX-01–25 | 25 | Trail, spark, ring, flash or dust parameters |
| Sounds | SFX-01–40 | 40 | Seeded tones or filtered noise, envelopes and gain |
| Props | PROP-01–20 | 20 | Non-contact sporting decor and size/shape presets |
| **Total** |  | **269** |  |

Generate with `python assets/build_catalog.py` (Python standard library).
The generator is the human-editable source; `assets/catalog.json` is checked
into the repo so production does not require regeneration. Existing IDs
should never be reassigned to a different asset. New catalog versions
should preserve the old payloads or use new IDs.

```python
from assets.library import load_catalog, by_kind, sample_motion, synthesize
catalog = load_catalog()
characters = by_kind(catalog, "character")
middle_pose = sample_motion(catalog["SPORT-01"], 0.5)
samples = synthesize(catalog["SFX-01"], sample_rate=48000)
```

Storyboards select a category or a concrete catalog ID. Style takes,
character marker colors, SFX cues, and camera settings remain independent.
Avoid interpreting stylized motion or stage direction as sporting
instruction; the pack intentionally includes no injury or real-world combat
guidance. `LicenseRef-StudioOriginal` identifies original project-generated
definitions suitable for project use without sourcing third-party assets; it
does not grant third parties a separate license or replace human clearance
of any later imported asset. If adding external material, record its exact
license, source URL, revision and required attribution before use.

## V2 art pass and evidence

All IDs retain their V1 names and roles. The V2 generator applies extra face
markers and rim detail, scene-specific background ornaments, camera motion
parameters, editable prop materials, graded effect core/pulse curves, and
short synth attacks with timbre envelopes. Motion profiles add an
anticipation and a settle key while preserving neutral endpoints; combo
tracks are rebuilt from the revised source clips, in the same order and with
their existing weights. The renderer's grounded foot and collision policies
still apply; a keyframe is not a real-world sporting recommendation.

```sh
python -m assets.build_catalog
python -m assets.preview                         # render/check every asset
python -m assets.preview --batch 8                # one numbered batch
```

Default output is `out/asset-review/batch-01` through `batch-11`
(25 proofs per batch except the last with 19). Each asset has one PNG proof
card. Motion and camera cards show three timestamps, visual effects show
three lifetime samples, and sound cards have a waveform and matching
16 kHz mono WAV. Preview cards use the same pose, effect, prop, head, stage,
and synth primitives as production; they are diagnostic samples, not finished
characters, release clips, audio mix masters, or proof all assets appear in
the three pilots. Media is generated locally and excluded from Git.

`qa/ASSET_UPGRADES.csv` tracks each asset's change, proof location and
review state; `qa/asset_proofs.json` records PNG/WAV hashes and applicable
sample counts or peaks. `VERIFIED_ASSET_PROOF` means files rendered and
passed the technical file checks. Human art, movement, sports and mix
quality scores remain **UNSCORED** until a person reviews them.
