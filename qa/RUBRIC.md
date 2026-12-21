# Pilot visual review (human only)
Score each from 0 to 10, one timestamp and a reason per concern. Do not promote from TECHNICAL_PASS until a reviewer records an average ≥7.5 and every category ≥6. The repo does not dispatch publication.
- Character design; natural motion; credible sporting presentation (stylized, not tutorial);
- Physics/contact/foot plants; camera/composition; effects;
- Sound and cue placement on phone speakers; pacing and opening hook;
- Phone legibility at 1×; originality versus the two other pilots.
Save reviewer, file SHA-256, device, date, individual scores, and approval/rejection. Machine QA checks the encoded structure, decode integrity, duration, FPS, audio presence and peak. Automated checks are not taste scores.

Use REVIEW_TEMPLATE.json and run `python -m qa.review REVIEW.json TECHNICAL.qa.json`.
A completed review must match the export hash. Meeting the numerical rubric is not the owner's approval to start production.

## V2 gates
Score the 11 V2 criteria in REVIEW_TEMPLATE.json. Physics/balance and visual effects require 7.5; each of the other nine requires 8. A low criterion is not rescued by the mean. Record a genuine viewing note per score, and verify the exact MP4 SHA. A contact sheet or probe does not satisfy human playback. Review approval is separate from the automatic file gate and from the batch-render lock.
