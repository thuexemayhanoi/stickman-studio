# CP01 • CPU foundation • 2026-12-21

Base was main 18f64a2d6458f15dd3fd36268b562043ec978e20. This work remains on a separate branch and has not published anything. The scheduled/batch hold allows three pilots only. 57 storyboards are planned, not rendered.

- 269 original procedural definitions in the reusable asset catalog; eight unittest cases pass. Not every asset is used in the three samples.
- 60 distinct storyboards and seven-beat timelines, ten per requested category, with original English metadata. Scene descriptions are direction, not a claim that every prop or beat was animated.
- Reference bench (4 logical CPUs pinned by taskset; not a dedicated 15 GB machine): three seconds of the same pilot with local FFmpeg. Before the final audio normalization pass, 540×960 drawing + upscale to 1080×1920 at 30 fps = 0.976 s; direct 1080×1920 at 30 = 1.594 s; direct 60 = 2.183 s. Single runs, no upload or download time. Selected native 30 fps for legible vector edges and lower CPU than native 60. Cumulative maximum FFmpeg child RSS for this series reached 426,828 KiB, not combined machine load.
- Audio QA found the first technical drafts were too quiet (~−33 LUFS in MT01 and KB01). Added normalization and a loudness gate, rendered again, and rechecked the decoded masters.
- Final pilots (1080×1920, H.264 30 fps, AAC): MT01 43 s, −17.8 LUFS, −1.7 dBTP; KB01 44 s, −17.8 LUFS, −1.8 dBTP; MMA01 46 s, −17.4 LUFS, −1.7 dBTP. Encode + QA on this host took 31.42, 31.98 and 27.07 s respectively (two workers, includes audio). Per-file SHA and checks in ../qa/evidence/.
- Technical PASS is not aesthetic PASS. Sampled frames are not a physical phone playback, annotated full-motion review or sports expert approval. The renderer uses a first non-contact exhibition rig: IK and stage spacing, not a general two-body collision or momentum solver. Artistic choreography, sport identity and phone playback remain for review. No score of 7.5 or release approval inferred.
- GitHub workflow is manual and restricted to the same three pilots. It was not dispatched here.

## CP02 • Catalog binding, non-contact overlap check and review form

Resumed checked CP01 remote tree at d4c41991e00972bb64583c15ceb507745fbb8047, with main unchanged. Added asset ID binding for motion, camera, VFX, SFX and props. Timeline uses interpolated keyframe offsets, and visible limb/head/torso geometry has a 2D overlap check and conservative fallback for the non-contact staging. Unit tests include a known collision, clear staging, segment crossings, front/rear anchoring checks and invalid asset type. The 60 storyboards still describe 60 different directions; the three renders share an abstract exhibition rig, not three verified sports simulations.

All 12 tests pass. Rerendered only MT01, KB01 and MMA01 into a fresh checkpoint. 43, 44, 46 seconds; final integrated audio -16.1 LUFS for all, true peaks -1.9, -2.0 and -1.9 dBTP. CPU pinned to four logical CPUs; two workers; per-clip full pipeline wall time 34.34, 34.88 and 26.48 s respectively. See qa/evidence/cp02/ for exact file IDs by digest and asset usage. Image sample review does not substitute for watching/hearing the full MP4 on a physical phone. Human scores remain blank, approval pending. No Actions dispatch or publication; local CLI is the tested runner. The manual workflow is in the development branch only.

### CP02 playback spot-check patch

At 10.6 s in KB01, the counter text used screen coordinates while its halo moved with the shot camera. Both now use the same camera transform; final decoded frame checked. Rebuilt and decoded the three pilots against the patched source. MT01 and MMA01 are byte-identical to their previous CP02 export; KB01 has an updated checksum. The receipts above refer to the patched checkpoint. Human rubric remains pending.
