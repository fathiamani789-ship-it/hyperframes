# FIRST REPORT v2 — Mythic Archives production foundation (2026-12-29)

**Supersedes locally:** the prior session's `Mythic_Archives_First_Report.md` (Drive,
2026-12-29 07:34Z). That report remains valid for Drive-side structures; this v2 adds
this session's verified increments (reference-repo study, render proof, brand audit,
seeded research skeletons, MA-J001 reconciliation) and corrects the record where the
prior report said "rendering unavailable" — as of today, **rendering is proven**.

## 1. Workspace and integration status
- **This workspace:** HyperFrames framework clone, branch `arena/d5a37b80-hyperframes`.
  New system folder `independent-youtube-production-system/` (16-folder mirror of Drive).
- **Prior session branch** `arena/22d408ce-hyperframes` is **not on the origin remote**
  (verified: remote has only `main`). Its local files are inaccessible here; its Drive
  artifacts are adopted as prior verified work (below). Nothing was duplicated blindly.
- **Google Drive (connected, verified):** root "Independent YouTube Production System"
  (`1zQAPPj4mr5e6kN91Tye5WsLcxYa9BA7_`, private) with all 16 folders present (IDs in
  `STATE.json`). Contains: prior first report, channel profile JSON, `mythic_archives.db`,
  and job MA-J001 through BATCH-V5.
- **Supabase (connected, verified):** project `drive-upload-relay` ACTIVE_HEALTHY;
  `public` schema queried — **0 tables**. Exists, unused, untouched.
- **Source PDFs** (your 5 documents) + channel screenshot archived in `sources/` with
  extracted text reviewed in full (Master Prompt, Followup, Script Writing Bible,
  Maps Follow-ups, YT Monetise Policy note).

## 2. HyperFrames availability and capabilities
Real and working locally. CLI v0.10.81 via npm. HTML→MP4 deterministic rendering with
GSAP timelines, clip timing, sub-compositions, captions track, audio elements, `check`
linter (0 errors/0 warnings on proof), registry blocks for charts/maps/captions.
Full audit: `capability_report.md`.

## 3. Video editing and rendering status
**PROVEN this session:** title proof rendered 1920×1080/30 fps/H.264, 4.0 s, frame
visually inspected (`12_Quality_Control/proof-title.mp4`). Required three workarounds,
all verified and documented in `10_Animation_Projects/proof-title/README.md`:
npm-static ffmpeg/ffprobe on PATH; Chromium from npm + extracted libs via
`HYPERFRAMES_BROWSER_PATH`; GSAP vendored locally (CDN blocked by egress).
Limits: screenshot-capture path (no BeginFrame headless-shell), 2 cores/3.8 GB RAM →
segment renders per scene for long films. **Proof Pack (map/doc/object/hybrid scenes) is
the next milestone — not yet built.** No documentary has been rendered by this system yet.

## 4. Image generation capabilities
Platform image generation + editing available; prior sessions already produced the
44-asset MA-J001 library on Drive (42 candidates excl. 2 preserved holds), batches ≤10,
with asset/license/visual-review JSONs and MD5 verification (BATCH-V5: 24/24 PASS).
This session generated **zero** images (pre-approval rule honored).

## 5. Voice-generation options
Platform two-candidate audition + consistent `voice_id` narration clips exist and are
the inspection path. Local Kokoro/whisper fallbacks are absent (doctor: optional).
**No audition run yet** — by design, immediately after your first topic+duration approval.

## 6. Recommended narrator
To be selected by you from an audition run back-to-back (identical channel text,
~40 words, drawn from our title register), scored on: naturalness, pronunciation of
Westeros/Tolkien names, calm authority, emotional range (quiet history → tragedy →
revelation), long-form stamina. Requested profile: masculine, narration/educational,
en (region-neutral unless you specify). Your pick becomes the permanent voice; sample
clips generated identically so the comparison is honest. Narration *language* still
needs your confirmation (prior profile left it pending).

## 7. Sound-design capabilities
HyperFrames mixes `<audio>` (VO, music, SFX as separate tracks); ffmpeg verified for
loudness/peak work. No music-generation tool here: music/SFX from licensed libraries
(YouTube Audio Library etc.) or CC0/synthesized, every cue license-logged. Silence used
deliberately. A cue-sheet template is in the scene-spec template.

## 8. Map and animation capabilities
Animation: **proven** (GSAP timelines, layered clips, blur/scale/letter-spacing moves in
the title proof). Maps: method defined (vector skeleton → styled plate → ≥6-point
registration → animated code overlays; Maps doc §13) and buildable in HyperFrames SVG —
**but no map scene has been proof-rendered yet**. Honest gap; first Proof Pack task.

## 9. Research architecture
Drive SQLite (13 universes, 214 subjects, 200 topics; claims/sources/tables empty at
prior-report time) + this workspace's Markdown skeletons + claim schema/labels in
`05_Content_Research/universes/00_overview.md` and `continuity_ledger.md`. Supabase
reserved (empty) pending your go-ahead to migrate. Single-canonical rule: DB stays on
Drive until you approve a migration — no silent divergence.

## 10. Primary universe research progress
Seeded era skeletons with labeled claims for all four pillars this session:
`asoiaf.md` (Pact→Dance→rebellions, AC framework, disputed pre-Conquest dating flagged),
`tolkien.md` (Ainulindalë→Fourth Age with SA/TA Appendix years), `mcu.md` (cosmic deep
time→Multiverse Saga; MA-J001 open questions framed honestly), `monsterverse.md`
(Titan deep time→2024 film era + Monarch series care). These are Stage-4 *starting
points*: every row must earn a source-sheet citation before narration.

## 11. Secondary universe research progress
`secondary_worlds.md`: Mistborn eras/systems, Poppy War (fiction vs inspiration split),
Legendborn, Grishaverse, Raven Scholar (status-verify first), Silmarillion pillar lens,
Sun Eater (ongoing-series caution), Paradise Lost (Milton vs scripture split),
Blood Meridian (record vs novel split). Plus `dune.md` prepared for the banner decision.

## 12. Canon management system
10-label taxonomy + independent confidence field + per-claim schema (claim/source/
detail/continuity/confidence/direct-or-inferred/contradictions). Hard boundaries:
novels≠TV≠films≠comics; Ages never conflated; MonsterVerse≠Toho; Dune/Milton/McCarthy
literary-vs-record splits. Ledger seeded with rules + MA-J001 contested-rules rows.

## 13. Visual bible progress
Adopted from prior profile (pending your approval): palette `#0B0D12/#C59A45/#F2D28A`
+ oxblood accent, dark-archival textures, deliberate motion personality, 6 map presets,
4 document-surface presets, 3 object-lighting presets. The title proof already renders
in this palette. Font finalization (licensed serif/sans vendored locally) still pending —
system fallback was used for the proof.

## 14. Topic bank progress
200 topics in Drive DB (verified structure via prior report; row-level re-verification
owed). Human index + refreshed slate in `topic_bank.md`: MA-064/045/009/106 confirmed
IDs, plus this session's first-10 with rationale, scoring method, and the candid
MA-009 caution (a Doom video is already published).

## 15. YouTube research findings
Format neighbors: Loreology runs multi-universe illustrated documentaries including Dune,
GoT and LOTR [1](https://www.youtube.com/channel/UCiGpIZHf24emU5MuUDUlqtg); Tolkien
discovery still routes through Men of the West, GeekZone, In Deep Geek and CivilizationEX
[2](https://www.reddit.com/r/tolkienfans/comments/f4xzig/can_anyone_recommend_any_good_youtube_channels/);
ASOIAF/HOTD coverage clusters around In Deep Geek, CivilizationEX, GrayArea and David
Lightbringer [3](https://screenrant.com/youtubers-for-house-of-the-dragon-fans/); and
THE WESTEROS ARCHIVES already occupies "cinematic long-form Westeros documentary" [5](https://www.youtube.com/@THEWESTEROSARCHIVES).
**Gaps we can own:** MonsterVerse *ancient* history, MCU cosmic-history register,
Appendix-faithful Númenor, map-led original compositions, and (if you approve) Dune
deep-history — none is served at our intended cinematic standard today.

## 16. Monetization protection strategy
Structural, per owner policy note + reference self-audit: original research/scripts/forms
every film; opening/closing-type rotation ledger; no slideshow/template sameness; licensed
audio only; no actor likeness/voice cloning; GenAI disclosure answered truthfully; current
YouTube inauthentic-content policy re-read before *every* upload (checklist built in
templates). Reference lesson encoded: risk = interchangeable packaging, not AI tools per se.

## 17. Missing integrations
Narration audition (ready to run); Proof Pack scenes; >2 GB Drive upload test (connector
supports resumable initiation; end-to-end unverified); word-alignment (whisper absent —
measured-duration anchoring substituted); Supabase role decision; licensed font vendoring;
Drive quota verification for this account; MA-J001 Drive audit (script approval state,
duplicate root folders, license log contents).

## 18. Production limitations (this sandbox)
Egress: npm/PyPI/GitHub only (CDN + Chrome-host blocked → vendoring required).
2 CPU / 3.8 GB RAM / 17.7 GB disk. Screenshot-capture rendering (slower path).
No local TTS/transcription/music-gen. /tmp tooling does not persist across sessions
(recipe archived). None of these block a segmented scene-level pipeline; all are priced in.

## 19. Recommended first 10 documentaries
See `topic_bank.md` slate: (1) MA-064 Infinity Stones — finish MA-J001; (2) MA-045
Downfall of Númenor; (3) MA-106 Skull Island; (4) Hollow Earth civilization; (5) The Wall
as logistics; (6) Dance as information war; (7) Butlerian Jihad *(Dune decision)*;
(8) Celestials archaeology; (9) Fall of Gondolin; (10) MA-009 Doom sequel *(caution)*.

## 20. Strongest recommendation for the first documentary
**MA-064 Infinity Stones (MCU), finishing job MA-J001 at 15+ minutes** — conditional on
a quick Drive audit confirming an approved script exists. 44 plates already generated
and integrity-verified makes this the only slate item where Stages 1–15 are substantially
behind us; it proves the full pipeline (narration audition → Proof Pack scenes →
assembly → segmented render → QC → packaging) fastest. If the audit finds no approved
script, switch the first build to **MA-045 Downfall of Númenor at 35+ minutes**.
Either way: Proof Pack first, narrator audition immediately after your approval,
no bulk images until quantity sign-off.

---
**Reference protection:** Nilavan 1 studied read-only (public repo clone to scratch;
42-episode library method extracted in `02_Reference_Research/`). Untouched. ∎
