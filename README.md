# Stickman Studio

CPU-only 2D stick-figure animation. The first slate is 60 original dialogue-free sports exhibitions; production is limited to three review pilots. No video is uploaded automatically.

Requirements: Python 3.12+, Pillow (see requirements) and FFmpeg/ffprobe with libx264 and AAC. Run at the repository root:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m pipeline.studio validate
python -m pipeline.studio bench MT01
python -m pipeline.studio render MT01
python -m pipeline.studio batch MT01 KB01 MMA01 --jobs 2
python -m pipeline.studio qa MT01 KB01 MMA01
```

`out/<ID>.mp4` and its JSON receipt are local, not checked into Git. `batch` also resumes from verified completed files. The Python CLI enforces the pilot hold. The [rubric](qa/RUBRIC.md) is the separate human gate. See [architecture](docs/ARCHITECTURE.md), [asset bible](docs/ASSET_BIBLE.md), and [checkpoint](docs/PROGRESS.md).

For a fresh review cut without replacing a previous local preview:
`python -m pipeline.studio batch MT01 KB01 MMA01 --out out/cp02 --jobs 2`.
Use the [review form](qa/REVIEW_TEMPLATE.json) and `python -m qa.review REVIEW.json TECHNICAL.qa.json` for the separate human rubric.

## Animation Upgrade V2
Refresh the V2 storyboard metadata with `python scripts/upgrade_storyboards.py`.
Regenerate asset QA proofs with `python -m assets.preview`. This renders preview
cards and synthesizes cue WAVs only, not any of the 57 held episodes. See the
[asset upgrade log](qa/ASSET_UPGRADES.csv) and [measured pilots](docs/PROGRESS.md#cp03--animation-upgrade-v2--2026-12-21).

## Odd Gym: 12 original wordless comedy trials

Separate experiment in `studio/odd-gym-pilot`, preserving the sports slate and
the V2 animation CLI. This branch adds original vector performers, separately
composited props, per-beat direction and locally synthesized sound accents.
No text, narration, music, scraping or paid API is needed for an export.

```sh
python -m pipeline.odd_gym validate
python -m unittest discover -s tests
taskset -c 0-3 python -m pipeline.odd_gym render 01-bell
# After reviewing that exact muted MP4 to verify the rule and reversal:
# create out/odd-gym/pilot_review.json (see qa/odd-gym/pilot_review.json).
# Do not copy approval to an export with a different hash.
taskset -c 0-3 python -m pipeline.odd_gym render 02-sandbag 03-mat 04-shadow 05-gravity --jobs 2
taskset -c 0-3 python -m pipeline.odd_gym render 06-rewind 07-echo 08-tape 09-umbrella --jobs 2
taskset -c 0-3 python -m pipeline.odd_gym render 10-chair 11-wave 12-pause --jobs 2
```

The 12 approved slate slots are immutable by the CLI; batches cannot exceed
four. Output folder `out/odd-gym/<id>/` contains MP4, cover JPG, metadata JSON,
short storyboard, silent contact sheet decoded from the MP4, and QA receipt.
Release status and remaining caveats are in [Odd Gym checkpoint](docs/ODD_GYM.md).

## Odd Gym — 200-film planning and asset pack V2

The [production matrix](matrix/odd-gym/ODDSTICK_GYM_200_FILM_PRODUCTION_MATRIX.xlsx)
and [250-asset pack](assets/odd_gym_250/README.md) are independent of the pilot
renderer. Rebuild 512px asset previews and WAVs with
`python -m assets.odd_gym_250.qa --out out/odd-gym-assets-250-v2`.
Review the [per-asset QA ledger](qa/odd-gym-250/ASSET_QA.csv).
Machine quality proxies are not aesthetic or human scores; new scripts are
not authorized to render or publish from the pack.
