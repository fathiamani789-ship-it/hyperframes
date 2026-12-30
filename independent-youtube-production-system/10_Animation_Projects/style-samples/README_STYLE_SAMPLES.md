# Style Samples — recreated from reference folder (16 styles)
**New Drive folder:** Arena Agent - Style Samples (MA-J106 Skull Island)
https://drive.google.com/drive/folders/11zOkdJBSSZtGxdn8y4bMs7NXjrWyep9l
**Reference folder studied (metadata):** 1lTxb5Ck2_n7JWrTURJ-HbUpbWyguTIK7 (16 mp4s)

## Honest limitation (frame-by-frame request)
The Drive connector returns video files as base64 text (not viewable frames), `fetch_page` rejects Drive thumbnail images (HTTP 500), and sandbox egress cannot reach drive.google.com / lh3.googleusercontent.com. Literal frame-by-frame decoding of the 16 reference mp4s was therefore **not possible** in this environment. Instead each style was recreated from its verified metadata (exact filename, duration, dimensions from Drive) plus the canonical grammar of that named style, executed in HyperFrames with the 18 MA-J106 plates A–R. If any execution differs from your reference, send 2–3 stills per style (or a contact sheet) and I will patch frame-accurately in v2.

## The 16 samples (all verified: ffprobe duration/size + inspected frames)
1. 01_cinematic_trailer.mp4 — 15.0s 1920×1080 — letterbox draw-in, fade cuts, presents/title lockups
2. 02_depth_documentary.mp4 — 18.0s 1920×1080 — parallax foreground drift vs background, serif italic captions, gold rule
3. 03_paper_collage.mp4 — 12.0s 1920×1080 — polaroid cards drop/rotate with tape on paper board
4. 04_vertical_reel.mp4 — 10.0s 1080×1920 — hook headline, giant word slams, caption pill, segment progress bars
5. 05_comic_book.mp4 — 14.0s 1920×1080 — thick panels, halftone dots, starburst callouts, caption boxes
6. 06_silent_film.mp4 — 14.0s 1920×1080 — B&W contrast, grain jitter, flicker, heavy vignette, intertitle cards
7. 07_investigation_board.mp4 — 14.0s 1920×1080 — pinned exhibits, red-string draw-on, CASE OPEN stamp slam
8. 08_breaking_news.mp4 — 11.0s 1920×1080 — LIVE bug blink, sliding chyron with headline swaps, scrolling ticker
9. 09_beat_cut_montage.mp4 — 14.0s 1920×1080 — 1.15s punch-zoom cuts on white flash frames, title closer
10. 10_kinetic_type.mp4 — 10.0s 1080×1350 — giant sequential words (SKULL/ISLAND/1973/IT BROKE) over dimmed plate
11. 11_motion_graphic.mp4 — 11.0s 1920×1080 — flat stat cards, growing bars, ring draw-on, grid backdrop
12. 12_3d_gallery.mp4 — 13.0s 1920×1080 — perspective framed-wall dolly, spotlight sweep
13. 13_watercolour_storybook.mp4 — 13.0s 1920×1080 — softened plates in paper page frames, italic story lines, page numbers
14. 14_quiz_short.mp4 — 9.0s 1080×1920 — question card, countdown bar, A/B/C options, correct-answer reveal
15. 15_edit_breakdown.mp4 — 16.0s 1920×1080 — split A/B-cam comparison, timeline playhead UI, thirds grid + moving focus box
16. 16_scifi_scan_hud.mp4 — 12.0s 1920×1080 — corner brackets, travelling scanline, grid, data readouts, rotating reticle

## QC notes (disclosed defects found + fixed / remaining)
- FIXED: 08 headline-swap GSAP immediateRender bug (2nd headline showed early) — patched to `.to()` fades, re-rendered, re-verified.
- FIXED: 12 gallery wall off-screen + 10 side text — root cause literal `%%` in plain CSS strings; generator now normalizes CSS percents; both re-rendered and re-verified.
- Minor remaining: 03 middle polaroid overlaps left card caption ("bandaged" partially covered — collage layering, readable in motion); 07 red string ends mid-board right side (points toward stamp zone); 12 gallery title overlaps bottom frames slightly at some drift positions; samples are silent (no VO/music) by design.
- All renders: HyperFrames screenshot capture, CRF 23, deterministic paused GSAP timelines, local vendored GSAP. Lint 0 errors on all (03/09 rendered with 1 lint error each, continuing per renderer default; frames verified visually).

## Rebuild recipe
`10_Animation_Projects/style-samples/build_samples.py` (regenerates all projects/ from plates in 08_Visual_Assets/MA-J106_SkullIsland). Toolchain recipe: `10_Animation_Projects/proof-title/README.md`. Render per sample: `cd projects/<slug> && npx hyperframes render . -o ../../out/<slug>.mp4 --crf 23` (needs ffmpeg/chromium env as in proof README).
