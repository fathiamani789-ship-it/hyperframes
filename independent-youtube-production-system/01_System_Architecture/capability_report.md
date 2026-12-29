# Capability Report — verified in this sandbox (2026-12-29)

Every row below was executed and observed. "PASS" means a real artifact was produced
and inspected; anything estimated or blocked says so.

## HyperFrames (the render engine)

| Check | Result | Evidence |
|---|---|---|
| CLI available | PASS | `npx hyperframes` v0.10.81 (npm registry egress works) |
| `doctor` — FFmpeg/FFprobe | PASS after fix | Initially missing; installed npm static builds (`@ffmpeg-installer/ffmpeg`, `@ffprobe-installer/ffprobe`) and put them on PATH; doctor then reports OK |
| `doctor` — Chrome | Workaround PASS | Built-in download of chrome-headless-shell 158 is blocked by sandbox egress (TLS failure). Workaround verified: install `@sparticuz/chromium` from npm, brotli-decompress `al2023.tar.br` to get shared libs, extract Chromium, set `HYPERFRAMES_BROWSER_PATH=/tmp/chromium` + `LD_LIBRARY_PATH`. Full Chromium 158.0.8127.0 launches headless. |
| `check` on proof project | PASS | 0 errors, 0 warnings |
| **Render to MP4** | **PASS** | `proof-title` project → `12_Quality_Control/proof-title.mp4`: H.264, 1920×1080, 30 fps, 4.000 s, 516.8 KB, rendered in 11.4 s. Frame extracted at 2.5 s and visually inspected (`proof-frame.jpg`). |
| GSAP dependency | Local vendoring required | Template loads GSAP from jsDelivr CDN, which egress blocks. Fix verified: `npm i gsap`, copy `dist/gsap.min.js` to `assets/`, reference locally. |
| Capture path | Screenshot capture (software GL) | BeginFrame fast path needs the real chrome-headless-shell; not available here. Screenshot path is slower — segment long videos per scene and concatenate losslessly (Maps doc §21), verify seams. |
| Resources | Constrained | 2 CPU cores, 3.8 GB RAM, ~17.7 GB free disk. Fine for scene-level renders; a 35–65 min film must be rendered scene-by-scene, never as one job. |

Reproduce the proof: see `10_Animation_Projects/proof-title/README.md`.

## What HyperFrames gives production

- Deterministic HTML/CSS/JS → MP4 (seekable GSAP timelines, frame-identical re-renders — contract in `skills/hyperframes/SKILL.md` of the framework repo).
- Clips with `data-start`/`data-duration`, sub-compositions per scene, layered media, SVG/canvas, captions track, `<audio>` mixing, `check` linter with fix hints, `snapshot` frame review.
- Registry blocks exist for charts/maps/captions/transitions (framework `registry/` + catalog). Animated maps are buildable as SVG overlays registered to a generated plate (Maps doc §13) — **not yet proof-rendered in this system** (gap, see below).
- `media-use` skill paths (HeyGen voice/music) are **not** used; narration comes from this platform's voice tools (below).

## Images

- Platform image generation exists (single-image calls; before/after editing via reference images). Prior sessions already generated the 44-asset MA-J001 library on Drive with asset/license logs and MD5 verification (BATCH-V5 delivery JSON, 2026-12-29T10:22Z).
- This session generated **no** images (owner rule: no bulk generation before script/storyboard/quantity approval).
- Web image search also exists but stock/web imagery requires license logging per asset; generated originals are preferred.

## Voice / narration

- Platform audition tool exists: two candidate voices speak an identical ~15 s script; the owner picks; the winner's `voice_id` is then used for all narration clips (consistent identity, per-section generation ≤1500 chars/call).
- **No audition has been run yet** — deliberately deferred until first topic+duration approval, then run immediately with channel-approved text (script proposed in FIRST_REPORT_v2).
- Local fallbacks (Kokoro TTS, whisper-cpp alignment) are optional per `doctor` and not installed; captions will be authored as timed text from the script + measured clip durations.

## Audio / sound design

- No music-generation tool in this environment. Music/SFX must be licensed library audio (e.g. YouTube Audio Library), CC0, or synthesized; every cue logged with license (Maps doc §20).
- Mixing/loudness can be done with the verified ffmpeg (loudnorm, peak control). Narration intelligibility is the priority; SFX peaks ≤ −3 dBFS target.

## Storage & uploads

- Drive root (own system, not the reference's): verified 16 folders, IDs in `STATE.json`. Small-file upload path used by prior session with size+MD5 verification per batch.
- **>2 GB resumable upload: untested.** The connector exposes resumable-upload initiation; a >2 GB end-to-end test (upload + integrity verify) is still owed before any long-form master is delivered this way.
- Supabase project `drive-upload-relay` exists (ACTIVE_HEALTHY) but its `public` schema is empty; it is not currently part of the pipeline. Do not repurpose silently.

## Known limitations (honest list)

1. No chrome-headless-shell → no BeginFrame capture; heavy compositions render slower on software GL.
2. Egress blocks CDNs and the Chrome download host; all JS deps must be vendored from npm.
3. Fonts: limited system set (DejaVu present). Channel serif/sans must be vendored as licensed files in `assets/fonts/` before brand typography is final.
4. No local transcription (whisper-cpp absent) → word-level sync is by measured clip duration + anchor-word design, verified by frame extraction QC.
5. Proof Pack (one working map + document + object + hybrid scene, Maps doc §23) is **not yet built** — the title proof covers only typography/motion. This is the next technical milestone before Stage 19/20 production.
6. The HyperFrames usage-note beacon was **not** sent in this session.
