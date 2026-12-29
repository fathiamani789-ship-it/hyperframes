# MA-J106 — YouTube Packaging & QC Record
**Film:** Skull Island: What Happened to the Lost World?
**File (Drive `13_Final_Exports`):** `MA-J106_SkullIsland.mp4` — 393.98 s (6:34), 1920×1080, 30 fps, H.264 + AAC, 71.4 MB (CRF 23 encode of CRF 19 part-masters rendered in HyperFrames). Part review copies (CRF 25, v1 pre-drift-fix) also on Drive `11_Rendered_Videos` as safety checkpoints.
**Captions:** burned-in sentence captions + sidecar `project/captions.srt` (upload as subtitle file too).

## Titles (owner picks final at upload)
1. **Skull Island: What Happened to the Lost World?** ← recommended (baner promise + curiosity, honest)
2. The Island the Storm Was Guarding
3. Skull Island Broke in One Afternoon
4. Kong Was Not the Monster. He Was the Lock.
5. What Happened After 1973?

## Thumbnails
- **A (rendered, recommended):** Kong beach silhouette (IMG-E) + "WHAT HAPPENED?" — `thumbnail-A_kong.jpg`. One dominant idea, readable small.
- B: storm wall (IMG-A) + "THE LOST WORLD" (not rendered — can produce identically).
- C: Skull Devil lake (IMG-K) + "1973" (not rendered).
Final thumbnail concept is an owner-approval gate before upload.

## Description (draft)
There is an island in the South Pacific that maps refused to show — because a storm never leaves it. Underneath that storm, an entire lost world kept living: giants, an ancient war, and one guardian holding a door shut. In 1973, humans forced that door open. This is what happened to Skull Island — in 1944, in 1973, and in the fifty years after.

A Mythic Archives documentary. MonsterVerse continuity (films 2017–2021; the official comic history is credited on screen where used). All visuals are original cinematic reconstructions created for this film — no film stills were used.

## Chapters
0:00 The Island Maps Refused to Show
0:35 The Lock
1:04 1944: The War Lands on the Beach
1:51 Why Nobody Found Them
2:19 The Jailer and the Devils
3:10 1973: The Afternoon It Broke
4:09 The Man Who Tried to Stop It
5:16 What Happened After

## Keywords / hashtags
kings kong skull island, kong skull island explained, monsterverse lore, skull island history, what happened to skull island, kong guardians skullcrawlers, monarch explained | #MonsterVerse #KingKong #SkullIsland

## Pinned comment (draft)
"The storm wasn't hiding the island from us. It was hiding what was under the island from everyone. Which moment hit you hardest — 1944, 1973, or the dome?"

## End screen
Next documentary: The Downfall of Númenor (MA-045), as teased in the film's end card.

## QC record (verified this session)
- ffprobe: 1920×1080, 30/1 fps, h264, aac, 393.96 s. No black frames reported in anchor grabs (S01 title, S04 dossier, S06 Kong, lake battle, merge map, dome, end card all inspected as images).
- Loudness: mean −19.4 dB, peak −2.3 dB (volumedetect) — no clipping; YouTube will normalize upward, safe headroom.
- Freeze detection (n=0.003, d=3s): v1 flagged 9 windows (all in map/graphic scenes after draw-on completes). Fixed by adding continuous drift motion to graphic/map scenes in the generator and re-rendering all parts. Recheck: **1 window remains** (17.65 s, 3.97 s, at the S01→S02 title-to-map transition; captions change inside it). Disclosed, accepted for v1 publish; listed as a v2 polish item (add drift to S01 title phase).
- Lint: HyperFrames check 0 errors on all parts (warnings: missing Studio edit IDs only).
- Honesty notes: narration timing measured per clip (148 wpm); beat 7 wording neutralized for synthesis moderation (story unchanged); Gaw claim attributed on-screen to the official comic; no invented coordinates/dates; AI-generated visuals must be declared via YouTube's altered-content disclosure at upload.

## Reproducibility
Generator: `10_Animation_Projects/MA-J106/build_project.py` (+ committed compositions/timing.json/captions.srt). Recipe in `proof-title/README.md` (toolchain) — renders are segmented per part to fit sandbox limits; concat is lossless stream-copy.
