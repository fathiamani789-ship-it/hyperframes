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

---

# v2 Director's Cut — delivered 2026-12-31 (supersedes v1 edit; v1 files untouched)

Rebuilt per `02_Reference_Research/source_docs_2026-12-31/` method standard after owner rejected the
v1 slideshow feel. Script, voice-00 narration, timings, and all 120 plates unchanged; only the
edit/animation/audio layer rebuilt.

## v2 master (publish-ready)

- File: `MA-J201_TheDeathOfDragons_v2_MASTER.mp4` — 963,275,111 B, **MD5 `67063ab9d191721445619283d8c05b43`**,
  673.73 s, H.264 High 1920×1080@30 CRF17 (lossless concat, 20,212 frames = exact sum of parts) +
  AAC-LC 48 kHz mono 192 kbps (voice-00 narration −0.8 dB + synthesized SFX bus, −3.0 dBFS sample-peak ceiling).
- Drive `13_Final_Exports` (`16wgOYTh9rkg68UTlSGreuEpkuk-HP_QL`): 10 byte-chunks `.00`–`.09`
  (9×99,614,720 B + 66,742,631 B):
  .00 `1pCwp_INGHfio65-hPbUOpvbZkxYxMHtH` · .01 `1Y--5iN-YpFwzZFO-LDxqCUmFTmtqQP0p` ·
  .02 `1_P6y6baXvE2tUHHuICjtA6Zce7y6_HLg` · .03 `1JZRKyVNK-5okHtmFBPgSTmYRSTFtAP0l` ·
  .04 `1x4aTCKo-iug6TnvAwUE3DJ4uGAMuvyzz` · .05 `1yjBkjLaf9s1T9XFBLP_HJMANODDMzASA` ·
  .06 `1Cn4HjFMtdlcckUHNrncC8dv-K3b6lPIJ` · .07 `1Pu2_H1b__nrrLglH35FpnZdv-QtSqHCx` ·
  .08 `19Qq34bBF2PDDwJEzlFNj5E_07PYObK_2` · .09 `1VXkPgH9BSQ9aBxmU6YNuDif0S5BEfHNN`.
  Rebuild: `cat …mp4.0*` then MD5-verify. README `1XqomODO2UZiTDOKAIUcz9LGahf8NqQRg`,
  captions `1rUnpXzdQNftpB5NgX-mm7v8K9-s3hmtv`. Render-part insurance chunks also uploaded
  (part1 ×3 MD5 `7c3107ea…`, part2 ×6 MD5 `f465bf99…`, part3 ×2 MD5 `9f293f0f…`).

## v2 techniques (VERIFIED by frame proof)

12 camera-move templates + 18 transition variants (ledger, no-repeat window 6; chapters forced veil-dip,
first scene long fade); two-layer motion on every scene (camera + seeded particles/grain/glow);
kinetic word-by-word captions (gold highlight + pulse, char-proportional per sentence);
letter-stagger title/chapter/end cards; verdict stamps as physical drop+squash+shockwave anchored to
narration words (466.881 s, 516.918 s); animated 20→4 counter (292.511→293.966 s) and 153→300 AC
timeline scrubber (623.233→627.933 s). 128 synthesized SFX cues (peaks ≤ −3.1 dBFS bus); cue sheet
`sfx/cue_sheet.md`. All animation deterministic-seeded.

## v2 QC record (2026-12-31)

- `hyperframes check` all parts: 0 errors. Engine proof (2 s test) + visual proof (title, chapter,
  counter 20/11/4, both stamps, timeline 213 AC, end card) PASS before full render.
- Renders CRF17: part1 292,416,052 B (23m21s), part2 502,354,210 B (40m29s), part3 169,189,238 B (13m34s).
- Master: full decode 0 errors; freeze scan **zero windows >2 s** (v1 had 9 static windows);
  concat joins frame-exact and visually clean at 208 s / 548 s.
- Audio: integrated −20.18 LUFS, true peak −2.68 dBTP, sample peak exactly −3.0 dBFS (limiter ceiling);
  stamp window at 466.88 s measures −3.0 dBFS max (stamp present on the word).
- Drive: 23 v2 files listed and size-verified in `13_Final_Exports` after upload.
- Owner review preview: `MA-J201_TheDeathOfDragons_v2_PREVIEW_720p.mp4` (35,931,301 B,
  MD5 `6ee188e9042c73b4349a52e8b581f56f`, Drive `1CD_Gek03jMMiZ9Rm9sMe0Mokz5GLnVUr`) —
  playback-only downscale of the master; publish from the CRF17 master chunks.

## v3 QC record (2026-12-31) — alignment rebuild

- Owner rejected v2: captions/visuals not aligning with narration. Root cause MEASURED:
  v1/v2 timings were char-proportional estimates (v2 captions.srt vs real audio pauses:
  median boundary error 0.36 s, p90 0.86 s, max 1.36 s; anchors up to +0.84 s late).
- Fix: `align_narration.py` force-aligns 318 sentence boundaries to measured audio pauses
  (silencedetect −42 dB/50 ms, DP monotonic match; 296 snapped to real pauses, 22 interpolated;
  1,498 word times warped around internal pauses ≥0.15 s). Output `project_v3_time/aligned.json`.
  Scene cuts snap to aligned sentence starts; captions are karaoke word-reveal at aligned word
  starts; counter (start 291.706 s landed 294.315 s), stamps (466.771 s / 517.310 s), timeline
  (622.53 s) anchor to aligned word times; overlay labels anchor to their spoken sentences;
  camera/transition amplitudes +~40% vs v2. `hyperframes check` part1: 0 errors.
- Proof renders (/tmp/v3test) + final-render frame checks PASS: counter mid-count (17) on spoken
  "Twenty.", karaoke gold word mid-sentence ("dragon", "theory.", "stop"), both stamps landed,
  timeline running at 625.3 s.
- Renders CRF17: part1 290,194,955 B MD5 `a73bfe07bd7ecab01accc2d8f1f4c211` (27m33s);
  part2 500,188,528 B MD5 `5d2f5c1803f7fec4d9c49d40184285cf` (48m13s);
  part3 169,939,254 B MD5 `0522955c08a1bc2d2302f30010311f86` (15m12s).
- Master `MA-J201_TheDeathOfDragons_v3_MASTER.mp4`: 959,568,215 B,
  MD5 `515fee64b3ce744d9bc0dc7c1e2a9868`; 20,212 frames exact (6249+10200+3763);
  full decode 0 errors; freezedetect ZERO windows >2 s; joins at 208.3 s / 548.3 s
  verified distinct frames; loudness integrated −20.1 LUFS, true peak −2.65 dBTP;
  SFX bus peak −3.1 dBFS (128 cues, `sfx/cue_sheet_v3.md`).
- Drive `13_Final_Exports`: 24 v3 files listed and size-verified — master chunks .00–.09,
  part1 .00–.02, part2 .00–.05, part3 .00–.01, captions `1FrE8GTkfs1R2Ibz3eiCDei31Axg9VRR-`,
  README `1ZBGjiN0Mquh9V_ycERkIBUm7b0WAbw_h`. Preview `MA-J201_TheDeathOfDragons_v3_PREVIEW_720p.mp4`
  (39,337,189 B, MD5 `8698e9e84711311175d391be5c651586`, Drive `1YikqFmAd2aTlMwQeYpfd_qenzMlW_G2h`) —
  playback-only 720p; publish from the CRF17 master chunks. v1/v2 masters retained on Drive.
- PENDING OWNER: approve v3; title/thumbnail; YouTube upload + AI-content disclosure.
