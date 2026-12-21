# CP01 • CPU foundation • 2026-12-21

Base was main 18f64a2d6458f15dd3fd36268b562043ec978e20. This work remains on a separate branch and has not published anything. The scheduled/batch hold allows three pilots only. 57 storyboards are planned, not rendered.

- 269 original procedural definitions in the reusable asset catalog; eight unittest cases pass. Not every asset is used in the three samples.
- 60 distinct storyboards and seven-beat timelines, ten per requested category, with original English metadata. Scene descriptions are direction, not a claim that every prop or beat was animated.
- Reference bench (4 logical CPUs pinned by taskset; not a dedicated 15 GB machine): three seconds of the same pilot with local FFmpeg. Before the final audio normalization pass, 540×960 drawing + upscale to 1080×1920 at 30 fps = 0.976 s; direct 1080×1920 at 30 = 1.594 s; direct 60 = 2.183 s. Single runs, no upload or download time. Selected native 30 fps for legible vector edges and lower CPU than native 60. Cumulative maximum FFmpeg child RSS for this series reached 426,828 KiB, not combined machine load.
- Audio QA found the first technical drafts were too quiet (~−33 LUFS in MT01 and KB01). Added normalization and a loudness gate, rendered again, and rechecked the decoded masters.
- Final pilots (1080×1920, H.264 30 fps, AAC): MT01 43 s, −17.8 LUFS, −1.7 dBTP; KB01 44 s, −17.8 LUFS, −1.8 dBTP; MMA01 46 s, −17.4 LUFS, −1.7 dBTP. Encode + QA on this host took 31.42, 31.98 and 27.07 s respectively (two workers, includes audio). Per-file SHA and checks in ../qa/evidence/.
- Technical PASS is not aesthetic PASS. Sampled frames are not a physical phone playback, annotated full-motion review or sports expert approval. The renderer uses a first non-contact exhibition rig: IK and stage spacing, not a general two-body collision or momentum solver. Artistic choreography, sport identity and phone playback remain for review. No score of 7.5 or release approval inferred.
- GitHub workflow is manual and restricted to the same three pilots. It was not dispatched here.
