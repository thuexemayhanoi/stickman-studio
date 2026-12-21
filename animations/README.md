# Animations

Executable animation definitions are in `../assets/catalog.json` with kinds
`basic_motion`, `sport_motion` and `combo`. They are owned by the catalog so
the same ID and timing metadata can be reused across storyboards and renderers.

Motion tracks use normalized time `t=0..1`, normalized body-unit root
translations (screen coordinates), and pose angle offsets in degrees. The
original sequence loops or lands back at a neutral key at `t=1` to support
cuts and orchestration. `assets.library.sample_motion(asset, phase)` samples
a pose independently of render FPS. A consumer may mirror poses, change
travel distance, or blend with its rig's neutral pose. The sport motion packs
are theatrical silhouettes, not martial arts instruction.

Combos include named, reloadable source clip IDs and normalized weights.
They also provide a flattened key track so playback needs no nested lookup.
