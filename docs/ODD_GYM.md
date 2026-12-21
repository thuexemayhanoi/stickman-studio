# Odd Gym · 12-clip experiment
Base: `b2d659f67b01c5c4f1224ff8c6e5135cc9ef745f` (`studio/animation-upgrade-v2`), branch `studio/odd-gym-pilot`.
Production source: uploaded workbook, only sheet 12 clip thử (SHA-256 d95f2385c5e882a4a9e84ab3cf2723ab820fa6a2fa9807fd4615a162072562b9). 4/4/4 groups, with the 25-second bell shown first as requested. No assets, branding, plot or audio copied from Alan Becker. No altered code in the sports release CLI, no paid API, GPU, YouTube/Facebook upload, or 48-slot batch.

The separate CPU Pillow/FFmpeg pipeline uses the earlier two-segment IK, original procedural art, synthetic sound effects only, no on-video text, no music, and one explicit reaction per beat. Frames sampled from decoded MP4 verified hook, middle and reversal; the first pilot's revised mute check was recorded explicitly in `qa/odd-gym/pilot_review.json` before the next batch was started. File existence, decoded stream, dimensions, duration, peak and SHA-256 were checked for every final file. No continuous human phone playback was claimed. 12/12 passed technical verification, 12/12 inspected in muted decoded-frame samples; 0/12 have a human full-playback release approval. In the prop and magic gags some contact and overlap are authored intentionally; snapshot review cannot certify every frame against slips or penetrations.

See README for the exact pilot + 4/4/3 commands. The delivery ZIP contains the MP4s, 1080×1920 JPG covers, metadata JSONs, short storyboards, QA receipts and decoded-contact sheets. Large JPG/MP4 artifacts are not committed. This repo contains timelines, output paths and hashes.

| ID | Seconds | Peak dBTP | Decoded sample note |
|---|---:|---:|---|
| 01-bell | 25 | -10.9 | Revised portrait crop shows outward gazes with ring, inward gaze with no ring, and the tired bell lying still. Tested 20 decoded beats without audio. |
| 02-sandbag | 24 | -12.6 | Checked push, opposing chase, and final person at rest while bag and chair occupy the center. Brief prop-on-prop overlap is an intentional push. |
| 03-mat | 25 | -13.7 | Checked first slide, three lateral mats, then pair sharing center. Actor B waits offscreen intentionally until the entry beat. |
| 04-shadow | 28 | -12.6 | Checked shadow already animated at opening, asynchronous middle, and intentional rejoin with owner. The shadow reads as a separate cutout before it rejoins. |
| 05-gravity | 26 | -10.4 | Checked chair high with cube grounded, cube raised toward shelf, and both seated below the transformed furniture. |
| 06-rewind | 20 | -12.6 | Checked clap and returned placement, then seat displaced from under the sitter. Prop jumps are intentionally impossible. |
| 07-echo | 30 | -13.7 | Checked the hand above the box, copying, then humans mirroring its gesture. Hand meets lid intentionally during tap beat. |
| 08-tape | 30 | -12.6 | Checked left pull, counter-movement and final floor fold. The fold is readable as an object; whether it reads immediately as a seat is a review risk. |
| 09-umbrella | 25 | -13.8 | Increased gap between outlines at shelter setup. Checked shared drop, individual wet beat and the covered plant in the final frame. |
| 10-chair | 25 | -12.6 | Shifted the moving chair out of the leading leg silhouette. Rechecked departure, parallel stroll and settled chair/towel. |
| 11-wave | 18 | -13.8 | Moved returned props away from actor feet. Rechecked first wave, the visible pile and reciprocal wave with empty hands. |
| 12-pause | 24 | -12.6 | Checked same frozen actor pose while props travel and release into new game. Distinguish magical stillness from a playback failure by the ball and cone. |

Tests: 22 unit checks, plus checked all 12 output packages against the exact timeline and source fingerprints. Prior 60-episode sports slate retained and unopened.
