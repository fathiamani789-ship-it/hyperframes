# Source Documents — Read 2026-12-31 (owner-supplied)

Extracted texts in this folder: `master_prompt.txt` (18 pp), `followup.txt` (2 pp),
`maps_followups.txt` (47 pp, the "SCENEWRIGHT" module).

## Channel ruling (owner instruction, 2026-12-31)
These documents were written for another agent/channel ("Atlas Understory" in Followup §4;
reference creator "Nilavan Works / Nilavan 1"; scene specialist persona "SCENEWRIGHT").
**None of those identities apply. All work is for Mythic Archives only.** The documents are
used for production method/quality standards; channel name, voice, palette, and existing
Mythic Archives workflow (topic bank, duration tiers already in use, Drive tree 01–16) stand.

## Distilled spec gathered from the documents

### From Followup (creative direction + workflow)
- Reference a top creator's *level* (cinematic storytelling, engagement) but never copy their
  execution: fresh visuals/scenes/compositions/transitions every film; no recognizable sequences.
- "Let's move on to the next" → ask exactly two questions first: (1) topic — 4 niche suggestions
  + free-text "Other"; (2) documentary duration. Do not start until both answered; scale depth,
  pacing, and structure to the chosen duration.
  - NOTE/discrepancy: doc lists 5+/15+/35+/65+ min; Mythic Archives has used 10+/20+/30+/50+.
    Keep Mythic Archives tiers unless owner redirects.
- Goal: distinctive, researched, immersive, professionally crafted films; recognizable identity.

### From Master Prompt (production system standard)
- Animation is the core craft — NOT simple fades/static images/text overlays/slideshow:
  sophisticated motion graphics, cinematic transitions, dynamic + kinetic typography, animated
  text/captions, layered animations, motion-driven storytelling, animated diagrams/infographics,
  data visualizations, zooms/pans/tracking, parallax, animated illustrations, background motion,
  VFX, timing/sync, easing curves, scene choreography, visual hierarchy. Understand the chain:
  script → visuals → composition → animation → motion timing → audio sync → transitions → render.
- Full pipeline: research/hooks/script → storyboard/visual planning → assets (image, illustration,
  footage, icons, backgrounds, typography, audio, VO, music, SFX) → audio production (voice quality,
  pronunciation, narration timing, music, SFX, mixing, loudness consistency, A/V sync) → assembly/
  rendering (timelines, fps/resolution, segmented jobs, intermediates, export) → QC (visual
  consistency, animation smoothness, missing assets, render errors, clipping, narration sync,
  subtitle accuracy, text readability, scene timing, resolution/fps, file integrity — never assume
  success from a completed export).
- Drive: robust large-file upload incl. >2 GB via resumable uploads, verified completion (size +
  checksum), duplicate prevention, progress/recovery, links recorded. Never report unverified success.
- Workspace: dedicated independent tree (01_System_Architecture … 16_Backups — matches our tree).
- Quality over functionality: engaging story, professional design, sophisticated animation,
  cinematic composition/transitions, professional typography, consistent identity, excellent
  narration, proper sound design, smooth pacing, retention, high-resolution render. No generic
  AI slideshow, no repetitive templates, no static scene + narration. Every scene has a purpose.
- Autonomy: automate research→script→validation→planning→storyboard→assets→animation→VO→audio→
  assembly→render→QC→export→upload→verify→report, with error handling, logs, preserved
  intermediates, never sacrificing quality for speed.
- Documentation honesty: label findings VERIFIED / OBSERVED / INFERRED / UNVERIFIED; no claimed
  parity without evidence. Reference systems are strictly read-only; never modify/merge.

### From Maps Follow-ups / SCENEWRIGHT (scene doctrine, applies to map/document/object scenes)
- Core split: still plates (maps/books/scrolls/objects/creatures) + ALL text/labels/routes/
  borders/markers/camera/particles/lighting in code; SFX licensed/generated/synthesized by cue
  sheet. No generative video. Text is always live code text; plates generated text-free (OCR clean).
- Laws L1–L20 incl.: need-based scenes only; one channel profile per job, nothing hard-coded;
  **never static — ≥2 independent moving layers at every moment**, living-hold drift 0.5–2%/s,
  no-dead-window test (no 1 s window with mean luminance change <0.5/255); accuracy first
  (real data/citations, reconstructions labeled); verify everything with evidence tags; no silent
  fallbacks; HyperFrames is the engine (prove capabilities T1–T16 by test renders first);
  originality (copy the system, not the pixels); Drive storage tested + linked; never overwrite
  delivered files (v2, v3…); determinism (timeline-driven, seeded randomness); sync to narration
  anchors −0.2 s/+0.1 s; licenses logged; synthetic-content disclosure assessed; **SQI ≥ 90 gate,
  no criterion < 80% of its points**.
- Defaults: 1920×1080/30 BT.709 H.264 ~12–20 Mbps; audio AAC 48 kHz, SFX peaks ≤ −3 dBFS (typical
  hits −18…−12 dB) with stems; critical text in central 90%×90%; map labels ≥26 px, document body
  ≥36 px at 1080p; hairlines ≥2 px; contrast ≥4.5:1 body / ≥3:1 large; reading time
  max(1.5 s, words÷3+0.5 s); scene durations map 6–20 s / document 5–15 s / object 3–10 s;
  density ≤30% runtime, ≤2 consecutive, ≥40 s gaps; ≥4 plate candidates, max 6 rounds.
- Need Test: map when location/distance/movement/territory/scale is essential; document when a
  letter/law/quote is evidence/core; object when an artifact/creature carries weight or a visual
  reset is needed. Opportunity Scan scores beats 0–10 (comprehension, emotion, evidence,
  retention, fit); build ≥7, log 5–6 as optional.
- Scene arc: Orient (0–1.5 s) → Reveal on narration words → Payoff + clean hand-off.
  Motion: eased curves per element role, stagger 40–120 ms, overshoot only where physical (never
  text), camera on a path with speed profile + micro-drift, avoid sub-pixel shimmer. Every scene:
  light rig + shadow logic + depth/parallax + grain/vignette; code layers integrated (no sticker look).
- Anti-slop: ≥3 story-specific details per scene; Template Ledger — no layout/reveal/transition/
  camera move repeated >2× in 3 min; Freshness Rule — ≥1 new technique per film.
- Maps: real geographic skeleton → registered styled plate (≥6 control points, ≤0.4% width error)
  → code overlays; 15-technique vocabulary (route draw with head/trail, pin-drop+ring, territory
  morph, fog reveal, then/now crossfade, timeline scrubber, split compare…); labels on anchors,
  hierarchy region>city>feature, collision-free.
- Documents: blank surface plate → homography/mesh text surface → ink integration (multiply blend,
  bleed 0.3–0.6 px, luminance over text); techniques incl. quill reveal, typewriter, word-sync,
  highlight sweep, focus pull, lift-out, redaction, signature draw, wax-seal press, page turn.
- Objects: matte/decompose/pivots/depth/contact shadow; Puppet-Rig Ladder R0 rigid → R1 cut-out
  pivots → R2 mesh warp → R3 multi-pose flipbook → R4 silhouette; foreground element for depth.
- Hybrid chains: declared IN/OUT states, true visual hand-offs (match cuts), transitions logged.
- Timing: word timestamps preferred (forced alignment); else reading-pace estimates ±0.3 s tolerance;
  hold ≥0.5 s after label reveal, ≥1.0 s after last quote word; anchor-frame sync QC.
- Sound: cue sheet per scene (time/sound/layer/level/license/purpose); sparse + motivated sounds
  tied to visible events; families per type (paper/pen/pin/whoosh; quill/wax/paper; wings/metal/
  flame/wind…); vary repeats; verify loudness/peaks and ±2-frame placement.
- Render/QC: segmented + lossless concat with seam checks; grain/dither anti-banding; platform
  compression test (~8 Mbps re-encode inspection); deliverables per scene (MP4, poster frame, spec
  JSON, project source, plates, cue sheet/stems, QC report, asset/license logs); naming conventions;
  SQI scoring (purpose 12, accuracy 15, craft 15, motion 15, text 10, sync 10, distinctiveness 10,
  technical 8, sound 5) + Mars Loop ≤5 + Ceiling Push; 14 automated QC checks (ffprobe, anchor
  frames, motion/dead-window, freeze/black, OCR, registration, collisions, contrast, safe area,
  determinism, seams, compression, loudness, sync) + human-eye review + acceptance tests.
- Authenticity tiers A archival / B reconstruction / C illustration, logged; source ledger with
  citations/licenses/confidence; revision protocol (parse feedback → spec change → v2/v3 → re-QC →
  channel memory → report what changed/re-verified).

## Application ruling for MA-J201 v2 (Mythic Archives)
Locked script, narration (voice-00), and 120 plates stay. The v2 rebuild upgrades the edit layer:
two-layer motion everywhere (camera path + seeded particles/flicker), varied cinematic transitions
per ledger, kinetic word-synced captions, animated title/verdict cards, code motion-graphics/data
moments where the Need Test passes (e.g. 20→4 count, 129→153 AC timeline), a full synthesized SFX
cue sheet mixed under narration (peaks ≤ −3 dBFS), then SQI/dead-window/loudness QC, segmented
CRF render, lossless concat, verified Drive delivery as new v2 files (v1 parts untouched).
