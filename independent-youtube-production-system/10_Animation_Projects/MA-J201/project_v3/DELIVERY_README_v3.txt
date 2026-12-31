MA-J201 "The Death of Dragons" — v3 FINAL MASTER (alignment rebuild)
=====================================================================
v3 fixes the owner-flagged v1/v2 defect: captions/scene cuts were timed by
character-proportional estimates (measured median boundary error 0.36 s,
anchors up to +0.84 s late). v3 force-aligns all 329 sentences / 1,498 words
to the real narration audio pauses (align_narration.py -> aligned.json):
scene cuts snap to true sentence starts, captions light word-by-word at the
aligned spoken instant (karaoke reveal), the 20->4 counter lands on the words
"Twenty."/"four." (291.71 s / 294.03 s), verdict stamps land on "Unproven."
(466.72 s) and "theory." (517.31 s), the 153->300 AC timeline starts on its
sentence (622.53 s). Camera/transition amplitudes increased ~40% over v2.
Same locked script, narration, and plates. SFX: 128 cues on the aligned
anchors, bus peak -3.1 dBFS, mix true-peak -2.65 dBTP.

MASTER FILE (split into <=99,614,720-byte chunks; join in order to restore):
  MA-J201_TheDeathOfDragons_v3_MASTER.mp4   959,568,215 bytes
  MD5 515fee64b3ce744d9bc0dc7c1e2a9868
  h264 1920x1080 @ 30fps, AAC 192k, faststart. Container 673.75 s.
  .00 1mn1ESAc8gE0mkE8WwqBheVcqzEVSAPgG (99,614,720)
  .01 1GUiASZdTIq2Do_uXEh3PEnTmwVoddclX (99,614,720)
  .02 1cqJp4xoF8Oijph7wctRZWy9W0cGuBjcA (99,614,720)
  .03 1BPf_0UbtPujr0wCms1WvTHeKmZjDQ64t (99,614,720)
  .04 14W725aI733ReHsMlAv2NlKZkbm1y5EZb (99,614,720)
  .05 1wh-tQJl2OMVZQV5kqsNEpEvdXUSI2y7T (99,614,720)
  .06 1n_VZJ6bobK3MHGXVDdtdnEsBgcARcqpN (99,614,720)
  .07 1yBxbr879MXU2IBEUQedV1z8au_3mkrNu (99,614,720)
  .08 140SbhK7mjcSbVDc2mFDm93az5jR4nYqD (99,614,720)
  .09 198sAb0AH4aRZM2eG0iNaQJntZCutaVvP (63,035,735)

PART RENDERS (insurance copies, same split):
  renders_part1.mp4  290,194,955 B  MD5 a73bfe07bd7ecab01accc2d8f1f4c211
    .00 1g58PV_Uaa1SOyj293vAcXDwJfn2n_bmM (99,614,720)
    .01 1LQW6RFqG-l64snAjXhlYuB_UTZ1NkIam (99,614,720)
    .02 1eVkBo0XTMzQ5F6xxM0-bIPyTp-UUzNvI (90,965,515)
  renders_part2.mp4  500,188,528 B  MD5 5d2f5c1803f7fec4d9c49d40184285cf
    .00 1FmTQNIyw7aCQ0RyIGVttkJtbgevTWvFE (99,614,720)
    .01 1-zbqmk1k11gCRS7qQzcGehL4pgRN6XwH (99,614,720)
    .02 1Fj_f3kqfsIC-zSi-6uzm6ZY2DctpfhCE (99,614,720)
    .03 1I3h0_7RqSkDICi8V3_7sRmzgg_YA5Jhh (99,614,720)
    .04 144DUrnEltHoOXtd1S5_M-s8Dz-DOIUa- (99,614,720)
    .05 1m-M7zX21zmIuJ4SX4jzDvgnUu6sRIWGt (2,114,928)
  renders_part3.mp4  169,939,254 B  MD5 0522955c08a1bc2d2302f30010311f86
    .00 1kmqCeW74j3ZRsfaMztOVhdGWGHG-W4W_ (99,614,720)
    .01 1_OMfrNe0_V9CfgJ4n4oHZ6pjpcDPiKTI (70,324,534)

PREVIEW (single file, streams directly):
  MA-J201_TheDeathOfDragons_v3_PREVIEW_720p.mp4  39,337,189 B
  MD5 8698e9e84711311175d391be5c651586 (1280x720, CRF30)

CAPTIONS: captions.srt (aligned sentence timings)

QC (v3): 20,212 frames exact (6249+10200+3763); full decode 0 errors;
freezedetect ZERO windows >2 s; join frames at 208.3 s / 548.3 s verified
distinct (no dup/black); loudness integrated -20.1 LUFS, true peak -2.65 dBTP;
counter/stamps/timeline/captions verified against aligned word times in the
final render (frames checked at title, counter, both stamps, timeline).

PENDING OWNER: confirm title/thumbnail; YouTube upload + AI-content disclosure.
NOTE: Drive may show split chunks as "invalid format" — expected; the moov
atom is in the final chunk. Join first, then play. Use the PREVIEW file for
quick review playback.
