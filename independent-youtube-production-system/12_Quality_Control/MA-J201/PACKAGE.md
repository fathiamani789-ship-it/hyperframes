# MA-J201 — "The Death of Dragons" — Final Film Package & QC Record

**Status: FILM COMPLETE.** Rendered, QC-passed, and delivered to Google Drive `13_Final_Exports`
(folder `16wgOYTh9rkg68UTlSGreuEpkuk-HP_QL`) on 2026-12-30, per owner instruction to finish at
full quality with no quality reduction.

## Film file (canonical master)

- **Name:** `MA-J201_TheDeathOfDragons.mp4`
- **Duration:** 673.80 s (11m 14s) — narration 668.71 s + 5 s end-card pad
- **Video:** H.264 High, 1920×1080, 30 fps, CRF 17 (HyperFrames 0.10.82, lossless stream-copy concat of parts 1–3)
- **Audio:** AAC-LC, 48 kHz stereo (voice-00 narration, 11 chunks)
- **Size:** 903,521,707 bytes · **MD5:** `f9a7c54475db473ab6fa38e3df42767b`
- **Captions:** burned-in sentence captions + sidecar `MA-J201_captions.srt` (also `project/captions.srt` in repo)

## Delivery format (important)

The Drive connector cannot send a single file over 100 MB, and the sandbox cannot stream to
Google's resumable-upload endpoint (egress blocked). The master is therefore stored on Drive as a
**byte-for-byte split into 10 parts** (`MA-J201_TheDeathOfDragons.mp4.part01-of-10` …
`part10-of-10`, 99,614,720 B × 9 + 6,989,227 B) — **no re-encode, zero quality loss**.
Joining the parts in order (see `MA-J201_README_REASSEMBLY.txt` on Drive, uploaded beside the parts)
restores the exact original file; MD5 above verifies the join. Reassembly was test-verified locally
before upload, and every part's Drive `md5Checksum` matches the local manifest after upload.
Part renders (local, git-ignored `renders/`): part1 208.30 s, part2 339.98 s, part3 125.42 s.

Drive IDs (folder `13_Final_Exports`): part01 `1qRx9wvm543rTA3-lKUmAKe0xIzlqnWW0`, part02
`1AhUCTeI4-8QObuwkFlyV6V0Ie-FL19xN`, part03 `1BNJ7fXppa492n68gIfgWcST4wYMuvIKM`, part04
`1NzeEE2kEUIEzurXcc-_5cXo4Jo8qpWZa`, part05 `14N9plFWfyHQIDl1fuMi2NhUiwiMHVEen`, part06
`13Jw1znTQvycwb5YbcqVyDgqPI3KyO2Wk`, part07 `12rYXiJG6ZQ2RPlsyvVdwRi5_JJbE80ZO`, part08
`1jsfJP43ThBeBjuKDN0bZa7IDyuww5dGG`, part09 `1unaEi2Ncv4pnCMqfBNl666QBkKT4kLL0`, part10
`1jPFst0rjpe3jXklK7wtz1tv7EKKwDKes`, README `1HDaBwvNIkkQqKIBQJ7hiABJ2E16WAw55`, captions
`1fjolTzFhZAT1eXX5Yitkdpvy48aAfuRv`.

## Preview file (added 2026-12-31)

`MA-J201_TheDeathOfDragons_PREVIEW_720p.mp4` — Drive `1mhjQ70eYNvUHILmcQ7F0uO3MXqkvq8lq` (18,513,021 B,
MD5 `662808f21733ab0dcbd5c5e198ab8ba9`), in the same `13_Final_Exports` folder. A 1280×720 slideshow built
directly from the 120 plates (in true chronological playback order from `timing.json` scene start times)
with the full narration track, so the film can be watched inside Drive. It has **no** burned-in captions,
title/verdict overlays, or ken-burns motion — for review only; the publishable master remains the 10 parts.
(Owner reported Drive's "invalid format" dialog when trying to play `part01` alone — expected: a single
95 MB chunk is not a playable MP4; the parts must be joined first.)

## Chapters (beat boundaries from `project/timing.json`)

- 0:00 Cold open
- 0:32 Title sequence (the five suspects)
- 1:07 Chapter 1 — The Cage
- 3:28 Chapter 2 — The War (20 dragons → 4)
- 5:45 Chapter 3 — Blood
- 7:10 Chapter 4 — The Trial (King: RUMOR, unproven · Maesters: THEORY)
- 9:08 Chapter 5 — 153 AC + end card (next: "The Eggs That Hatched: Daenerys and the Return of Magic")

## QC record (verified 2026-12-30)

- ffprobe: 1920×1080 @ 30/1 fps H.264 + AAC 48 kHz stereo; duration 673.798 s; bitrate ≈10.7 Mb/s.
- Full decode (`ffmpeg -f null`) of the final file: zero errors.
- Loudness: mean −19.6 dB, peak −2.2 dB — no clipping. Join segments at 205–212 s and 545–552 s healthy
  (mean −19.4 / −19.1 dB): no gaps or level jumps at part joins.
- Visual spot-checks (frames in this folder): cold open 5 s, cage 100 s, storming 250 s, skull 400 s,
  UNPROVEN verdict overlay 470 s, eggs 560 s, end card 671 s — plates sharp and correctly ordered,
  captions synced to narration, verdict tags legible. PASS.
- HyperFrames `check` part1: 0 errors (30 `line_unread` warnings on short speech-timed captions, expected).
  Render lint: part2 244 warnings, part3 83 warnings, all non-blocking caption/readability class.
- Render times (2-core sandbox, software GL): part1 24m42s, part2 40m21s, part3 14m22s.
- Honesty: narration is locked script v1 verbatim; King-poison labelled RUMOR/UNPROVEN and
  Grand Maester Conspiracy labelled THEORY on screen. AI-generated visuals — declare via YouTube's
  altered-content disclosure at upload. Title/thumbnail choice remains an owner gate (as with MA-J106).

## Reproducibility

Generator: `10_Animation_Projects/MA-J201/build_project.py` (120 plate scenes S001–S120, sentence-level
caption timing from measured narration durations; compositions + `timing.json` + `captions.srt` committed;
`assets/` image/audio copies are reproducible from `08_Visual_Assets/MA-J201_Dragons/` (approved v2 plates
025/043/062) and `09_Audio_Assets/MA-J201/narration/`).
Render recipe per part: `HYPERFRAMES_BROWSER_PATH=/tmp/chromium npx hyperframes render . -o ../renders/partN.mp4 --crf 17`,
then lossless concat (`ffmpeg -f concat -safe 0 -c copy`).
