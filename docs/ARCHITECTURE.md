# CPU animation pipeline

An episode's planned beats are independent from render state. Numeric time intervals carry the action, camera, graphic and cue. Generate an RGB stream using direct vector drawing on a Pillow canvas, encode H.264 with FFmpeg, and mix original synthesized WAV to AAC. No remote AI request is required by this pipeline. Inputs, reusable definitions and QA are separate packages.

Each ID uses a temporary stage under the output directory. Only an encoded file passing technical QA becomes a checkpoint. A rerun reuses it only when content, settings, encoder version and recorded MP4 digest match. Interrupted pilots can resume by completed episode, not by frame. Review remains separate; malformed input, external assets and unsupported kinds are not a human approval mechanism.

Run at most two local encodes on a 4-vCPU target and start with one if measuring memory. CI is manual and fans out the three allowed pilots. No publish step. Later topics can add vocabularies and adapt beats without modifying timestamps or file QA.
