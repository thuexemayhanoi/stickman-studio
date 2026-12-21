# CPU animation pipeline

An episode's planned beats are independent from render state. Numeric time intervals carry the action, camera, graphic and cue. Generate an RGB stream using direct vector drawing on a Pillow canvas, encode H.264 with FFmpeg, and mix original synthesized WAV to AAC. No remote AI request is required by this pipeline. Inputs, reusable definitions and QA are separate packages.

Each ID uses a temporary stage under the output directory. Only an encoded file passing technical QA becomes a checkpoint. A rerun reuses it only when content, settings, encoder version and recorded MP4 digest match. Interrupted pilots can resume by completed episode, not by frame. Review remains separate; malformed input, external assets and unsupported kinds are not a human approval mechanism.

Run at most two local encodes on a 4-vCPU target and start with one if measuring memory. CI is manual and fans out the three allowed pilots. No publish step. Later topics can add vocabularies and adapt beats without modifying timestamps or file QA.

## CP02 scene binding

Shots accept optional explicit `motion_id`, `camera_id`, `effect_id`, `sound_id`, and `prop_id`; omitted IDs resolve deterministically from the shot intent and episode ID. Wrong explicit asset kinds fail instead of falling back. Motion tracks contribute joint and root offsets to a constrained animation rig. Scene collision uses a broad-phase separation check followed by 2D capsule distances for limbs and torso and a head disk; if projected silhouettes overlap in these non-contact pilots the stage substitutes a neutral pose without moving the anchor. This is not a rigid-body/contact solver or a simulation of real-life combat.

Each technical receipt records resolved IDs so edits can be reproduced. SFX is synthesized locally from the catalog and timed against the rig's nominal action beat. Camera, effects and prop support consume selected catalog parameters; some metadata remains descriptive. Human review accepts ten scored categories, rejects a different video SHA, and never grants permission to render the slate.
