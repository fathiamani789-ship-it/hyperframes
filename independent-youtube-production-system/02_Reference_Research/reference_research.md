# Reference Research — Nilavan 1 (read-only study)

**Protection:** Nilavan 1 is strictly read-only. This study was performed by cloning its
public GitHub repository to a scratch directory and reading files. Nothing was modified,
merged, pushed, or uploaded anywhere. Its Arena agent workspace and Google Drive were
**not** accessed (not available to this session); anything about them below is inference
from repository artifacts and is labeled as such.

Reference: `github.com/ebhmohammed-max/hyperframes`, branch `arena/d486087a-hyperframes`,
HEAD at study time `aee117e` ("EP52 (Antikythera): film finished…").

## Verified implementation details (seen in repo)

### Library, not just episodes
The reference repo is the HyperFrames framework fork **plus** a production library under
`projects/`: episodes `nk-ep11` … `nk-ep52` (42 episode folders; EP01–EP10 predate the repo
library). Each episode folder follows the same disciplined shape (EP52 inspected in full):

- `FACT_SHEET.md` — sourced facts before scripting; `OUTLINE.md`; `SCRIPT_TA.md` (script in the channel's language — Tamil); `SHOTLIST.md` (scene-by-scene plan).
- `STATUS.md` — resumable state (what is done, what is next, Drive IDs of renders).
- `PUBLISH.md` — title/description/packaging sheet.
- `script/` — build modules (`script.mjs`, chapter modules, `lines.json`, word alignment `align.py`/`align.json`), `narration/` (text + alignment report), `film/` (look/maps/title/end generators), `kit/` (shared build kit), `shots/` (picture prompts + expanded stills archive), `tools/` (batch, crops, clipframes, chapters, finish scripts), `shared/` (brand, fonts, sfx, textures, vendored JS).

### Anti-repetition system (`projects/SERIES_LOG.md`)
One row per film: subject, form, sections, word count, **opening type**, **closing type**.
Rules: a new film may not reuse the opening or closing type of either preceding film, and
its form must differ from both. Opening taxonomy: PD (place/date fragments), EV (plain
event statement), LIFE (daily-life moment), CHAR (invented character), NUM (a number),
YOU (direct address), CLAIM (argument first), OBJ (object by measures). Closing taxonomy:
Q+C, Q, REF, FACT, OPEN (unsolved question of the record), RET (return to opening object).
**Lesson adopted:** Mythic Archives keeps the same ledger (`15_Production_Logs/learning_log.md`
+ per-job status) — this is the single most transferable anti-template mechanism. Owner rule
(Followup PDF) independently requires the same: vary visuals/structure, never copy execution.

### Picture discipline
Commit history shows: batch picture generation with per-picture prompt language
("picture language per line"), likeness notes recorded in the window, crops/mends logged,
"deep plates over diagrams." EP52 kept pictures 011–020 **in git because the Drive account
was full** — a real-world quota failure that cost them a storage workaround. **Lesson:**
verify Drive quota headroom before batch generation; keep MD5 delivery logs (our MA-J001
already does this correctly).

### Monetization self-audit (`projects/YOUTUBE_POLICY.md`)
A full internal brief (read/written 3 Dec 2026) distinguishing YouTube rulebooks
(monetization policies vs Spam policy vs GenAI disclosure vs advertiser-friendly),
with evidence labels [YT]/[YT-said]/[Reported]/[Ours], enforcement history, and a
pre-upload checklist. Its core finding, directly relevant to us: the risk is not AI
imagery or a synthetic voice per se — it is **packaging/process sameness** (one voice,
one skeleton, interchangeable films). Section 13 of that brief changes their process from
EP27 onward (varied forms/openings/closings). We adopt the same posture; verify current
policy text again before our first upload (policies change).

### Per-episode tooling
`clipframes.sh` (frame extraction for QC), `batch.py`, `chapters.py` (chapter markers),
`finish.sh` (final assembly), alignment pipeline producing `align.json` for word-synced
captions/animation anchors. **Lesson:** anchor-locked visuals (Maps doc §19) require the
alignment step; our platform voice clips must be duration-measured and anchored the same way.

## Reasonable inferences (labeled as such)

- Narration is likely a commercial TTS pipeline withforced alignment (repo shows alignment artifacts, not the TTS itself).
- Finishing renders are segmented and concatenated (clip-level renders "all 16 pieces rendered" in EP51 log), consistent with our segmented-render strategy.
- Drive is the delivery store, with IDs recorded in STATUS/PUBLISH sheets; >2 GB handling not visible in inspected files.

## Could not be accessed / verified

- The reference Arena agent's instructions, memory, and live workspace (not exposed).
- Its Google Drive contents, quota, and large-upload implementation.
- Its voice service, music licensing, and exact loudness targets.
- Full development history before the shallow clone window (60 commits inspected; earliest EP11-era commits exist but were not exhaustively audited this session).

## Implementation mapping (reference capability → our independent equivalent)

| Reference capability | Our equivalent | Status |
|---|---|---|
| Per-episode FACT_SHEET/SHOTLIST/STATUS/PUBLISH | Templates in `03_Agent_Instructions/templates/` + per-job folders | Built (templates) |
| SERIES_LOG anti-repetition ledger | `15_Production_Logs/learning_log.md` job table | Built, empty until Job 1 |
| Picture batches w/ prompts + logs | MA-J001 batch system on Drive (asset/license/visual_review JSON, MD5) | **Already operating** (prior session) |
| Alignment-anchored scenes | Measured-clip anchors + frame-extraction QC (whisper absent) | Method defined; Proof Pack pending |
| Segmented renders + finish | HyperFrames per-scene render + ffmpeg concat | **Proof-verified** (title scene) |
| Drive delivery + ID recording | Drive root + delivery JSONs | Operating; >2 GB untested |
| Policy self-audit | `templates/source_sheet_and_packaging.md` QC section | Built; re-verify policy at upload time |

**Parity is not claimed.** The gaps (Proof Pack scenes, narrator audition, >2 GB test,
Supabase role, full-history audit) are listed in `STATE.json` pending decisions.
