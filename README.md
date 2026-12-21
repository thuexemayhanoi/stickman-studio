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
