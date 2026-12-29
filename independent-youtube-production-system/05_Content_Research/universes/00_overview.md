# Research Architecture — universes, continuites, claims

## Structure (per universe, never merged)
One record per **universe × continuity**. Each holds: timeline · characters/dynasties ·
factions/polities · religions/philosophies · geography · creatures/ecosystems ·
technology/artifacts · military orders · wars/events · mysteries/prophecies · canon notes ·
adaptation differences · sources · documentary opportunities · visual references.

## Canonical stores today
- **Drive SQLite** `mythic_archives.db` (prior session): 13 universe records, 214 pending
  research subjects, 200 topics; sources/claims/timelines tables intentionally empty
  (0 rows) at first-report time. Row contents not re-verified in this session.
- **These Markdown skeletons** (this workspace): era-level timelines seeded 2026-12-29
  from well-established published canon, every row labeled. They are *starting points for
  Stage 4 research*, not verified claim databases — each event must earn a source-sheet
  row before narration.
- **Supabase** `drive-upload-relay`: empty `public` schema; candidate future home for the
  claim database if owner approves. Migration path: SQLite → Postgres with tables
  mirroring the claim schema below. No silent repurposing.

## Claim schema (every major claim)
`claim_id · claim_text · source_title · source_detail (chapter/episode/scene/page) ·
continuity_label · confidence (Established/Supported/Contested/Unknown) ·
direct_or_inferred · contradictions · verified_by · verified_date`
Labels: PRIMARY CANON · OFFICIAL SUPPLEMENTARY · ADAPTATION CONTINUITY · ALTERNATE
CONTINUITY · AUTHOR STATEMENT · SECONDARY RESEARCH · REASONABLE INFERENCE · FAN THEORY ·
SPECULATION · CREATIVE RECONSTRUCTION.

## Universe roster
**Tier 1 pillars:** ASOIAF/Game of Thrones · Tolkien Legendarium · MCU · MonsterVerse.
**Banner-implied:** Dune (Arrakis) — `dune.md`, scope decision pending.
**Tier 2:** Mistborn · The Poppy War · Legendborn · Grishaverse · The Raven Scholar ·
The Silmarillion (treated inside Tolkien + its own pillar lens) · Empire of Silence/Sun Eater ·
Paradise Lost · Blood Meridian. See `secondary_worlds.md`.

## Continuity boundaries (hard rules)
- ASOIAF novels ≠ Game of Thrones TV ≠ House of the Dragon/Fire & Blood TV. Separate rows.
- Tolkien: First/Second/Third/Fourth Age never conflated; published Legendarium ≠ Jackson
  films ≠ Rings of Power (compressed adaptation timeline).
- MCU films/series canon ≠ Marvel Comics. Comics cited only as separate continuity.
- MonsterVerse (Legendary) ≠ Toho eras (Shōwa/Heisei/Millennium/Shin…).
- Dune novels ≠ Villeneuve films; Paradise Lost (Milton) ≠ scripture ≠ theology;
  Blood Meridian fiction ≠ frontier record — historical inspiration kept in separate rows.
