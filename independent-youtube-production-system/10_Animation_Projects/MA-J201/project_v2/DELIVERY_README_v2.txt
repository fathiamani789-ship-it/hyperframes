MA-J201 v2 — "The Death of Dragons" (Director's Cut) — DELIVERY README
Mythic Archives · Publish-ready master · 2026-12-31

WHAT THIS IS
------------
v2 of MA-J201 rebuilt from the v1 slideshow edit per the production-method
standard: motion graphics, cinematic transitions, kinetic typography/captions,
designed title cards, layered purposeful motion, full sound design.
Script, voice-00 narration, timings, and the 120 plates are UNCHANGED from v1.
Only the edit/animation/audio layer was rebuilt. v1 files are untouched.

THE MASTER FILE
---------------
MA-J201_TheDeathOfDragons_v2_MASTER.mp4
  Size: 963,275,111 bytes (918.6 MiB)   MD5: 67063ab9d191721445619283d8c05b43
  Video: H.264 High, 1920x1080 @ 30 fps, CRF 17 (rendered, losslessly concatenated)
  Audio: AAC-LC 48 kHz mono 192 kbps = voice-00 narration + synthesized SFX mix
  Duration: 673.73 s (11:14) including 5 s end pad. Narration ends 668.71 s.
  Loudness: integrated -20.2 LUFS, true peak -2.7 dBTP (YouTube will normalize).

It is stored here as 10 byte-chunks (.00-.09, 99,614,720 B each except the last
66,742,631 B) because of the 100 MB upload limit. Rebuild:
  cat MA-J201_TheDeathOfDragons_v2_MASTER.mp4.0* > MA-J201_TheDeathOfDragons_v2_MASTER.mp4
then verify with md5sum (must equal the MD5 above). Chunks individually show as
"invalid format" in Drive preview — that is expected; only the joined file plays.

WHAT'S NEW IN v2 (vs the v1 slideshow)
-------------------------------------
- 12 camera-move templates + 18 transition variants (ledgered, no repeat >2x),
  chapters enter through a veil-dip; no two adjacent scenes share a move family.
- Every scene: two-layer motion (camera move + seeded particles/grain/glow) —
  nothing is ever static. QC: zero freeze windows >2 s in the whole film.
- Kinetic word-by-word captions: active word turns gold + pulses in sync with
  the narration (char-proportional per sentence).
- Animated title cards: letter-stagger main title, chapter cards, end card.
- Data graphics anchored to narration words: 20->4 counter (lands on "Then
  four."), verdict stamps slam in as physical stamps (UNPROVEN / A THEORY —
  NOT A PROOF) with shockwave rings on the exact words, 153->300 AC timeline
  scrubber across "For almost 150 years...".
- Sound design: 128 synthesized cues (whooshes per transition, veil dips,
  stamp hits + rubble, counter ticks, shimmers, end bloom). All synthesized
  in-repo, no external audio. SFX bus peak -3.1 dBFS; final mix ceiling -3.0.
  Cue sheet: sfx/cue_sheet.md in the project repo.

CHAPTERS
--------
0:00 Cold open · 0:32 Title sequence · 1:07 Ch.1 The Cage · 3:28 Ch.2 The War
(20 -> 4) · 5:45 Ch.3 The Blood · 7:10 Ch.4 The Trial · 9:08 Ch.5 153 AC

ALSO IN THIS UPLOAD SET
-----------------------
- MA-J201_v2_captions.srt — sentence-timed caption file (same timings as v1).
- Render-part insurance chunks (silent CRF17 part renders, rebuildable):
  MA-J201_v2_part1.mp4.00-.02 (MD5 7c3107eaf8610462a63a012a13542c69)
  MA-J201_v2_part2.mp4.00-.05 (MD5 f465bf99dedeb027daf79531b2105259)
  MA-J201_v2_part3.mp4.00-.01 (MD5 9f293f0f251305e7e7ecfcde5d6dd5d5)

QC (v2 master)
--------------
Decode: clean, 0 errors. Streams/duration verified. Concat joins frame-exact
(20,212 frames = sum of parts). Freeze scan: no static window >2 s.
Key frames proofed: title, chapter cards, counter landing, both stamps,
timeline sweep, end card. Audio: peaks/loudness measured (above).

RENDER SOURCE OF TRUTH (repo)
-----------------------------
independent-youtube-production-system/10_Animation_Projects/MA-J201/
  build_project_v2.py · project_v2/ (timing.json, cue_anchors.json, captions.srt)
  sfx/ (make_sfx.py, mix_sfx.py, cue_sheet.md, elements/) · assemble_v2.sh

NEXT (owner)
------------
Title/thumbnail + YouTube upload (with AI-disclosure setting). This v2 master
is the publish file; v1 and its 720p preview remain as historical/review copies.
