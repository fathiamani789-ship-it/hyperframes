# Channel Learning Log

## Series ledger (fill one row per finished script, before narration)
| Job | Subject | Form | Opening type | Closing type | Words | Duration | Lesson |
|---|---|---|---|---|---|---|---|
| MA-J001 | Infinity Stones (MCU) | unresolved-questions investigation | ? (script not audited this session) | ? | ? | ~299 s estimated scene pack (unverified) | In flight; see below |
Rule (adopted from reference SERIES_LOG): never reuse the opening or closing type of
either of the two previous films; forms must differ. Rest any type that saturates.

## Lessons — reference system (Nilavan 1, verified from repo)
- Per-episode FACT_SHEET → OUTLINE → SCRIPT → SHOTLIST → STATUS → PUBLISH discipline makes
  multi-day productions resumable without memory loss. **Adopted verbatim as method.**
- Anti-repetition is enforced structurally (ledger + opening/closing taxonomy), not by taste.
  This directly addresses YouTube's inauthentic-content risk: sameness of *process/packaging*.
- Picture batches are logged per line ("picture language per line", likeness notes, crops logged).
- Drive-full failure (EP52): pictures had to live in git. **Mitigation adopted:** check quota
  before each batch; MD5 delivery logs (our MA-J001 already does this).
- Their own policy audit concluded the danger was never "AI images/voice" but interchangeable
  packaging. Our pre-upload gate (templates/source_sheet_and_packaging.md §D) encodes this.

## Lessons — MA-J001 (Drive artifacts, verified this session)
- Batch discipline works: ≤10 images/batch, asset/license/visual-review JSONs, size+MD5
  re-verification (BATCH-V5: 24/24 PASS). Keep exactly this.
- Visual holds are preserved, not overwritten (PLATE-020/032 held; replacements flagged
  preliminary). Keep.
- Numbers discipline: "44 assets ≠ shots"; "~299.1 s estimated, not measured/approved."
  Keep this labeling everywhere — estimates never graduate silently.
- Two folders named `MA-J001_Infinity_Stones` exist under different parents
  (08_Visual_Assets and 09_Audio_Assets). Reconcile to one canonical root before new batches.
- Pending QC is explicit (OCR, rights, SQI, owner approval, narration/render QC). Nothing
  assembled or rendered as of BATCH-V5. Do not let asset counts masquerade as progress to film.

## Lessons — rendering (this session, verified)
- Sandbox renders work: npm ffmpeg/ffprobe + sparticuz Chromium + vendored GSAP → 1080p30 proof.
- CDN-loaded GSAP fails under restricted egress; always vendor JS. Same for fonts (TODO).
- Screenshot-capture path is slower; segment per scene + concat + seam-check for long films.
- `check` 0/0 on the proof before render — run it every time; fix errors, weigh warnings.

## Open regressions to watch
- Brand name variants (Mythic Archives / THE MYTHIC ARCHIVE / Atlas Understory) unresolved.
- Banner promises Arrakis; Dune scope undecided.
- Narrator not yet auditioned; narration language unconfirmed (prior profile).
- Supabase relay unused; SQLite-on-Drive is de facto DB. Decide deliberately (see STATE).
- >2 GB Drive upload untested; Drive quota for this account unverified this session.

## Lessons — style samples + Bible doctrine (2026-12-30, verified)
- All 16 reference styles recreated in HyperFrames from MA-J106 plates; bugs found by frame-QC and fixed: GSAP immediateRender on later fromTo tweens (use .to() for hide tweens), literal `%%` in plain CSS strings silently dropped declarations (gallery wall, HUD radius) — generator now normalizes CSS percents.
- Drive connector cannot decode video (base64), fetch_page rejects Drive thumbnails, sandbox egress blocks Drive hosts: reference-video "watching" must use owner-supplied stills/contact sheets. Never claim unwatched frames were watched.
- Owner doctrine adopted: entertain-first storytelling; cinematic-trailer cold open + end-of-intro title sequence mandatory in every video; style rotation by situation (`playlists_and_viral_niches.md` §2); Bible honesty override retained (§0–1: accuracy > retention tricks).
- Image rule upgraded: 10–20 images/min, batches of 10 to Drive with MD5 manifests; quantity remains an owner-approval gate with honest totals per duration tier.
