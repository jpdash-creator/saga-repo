# /run-canon-audit 2026-12-13 (second run) — instance LP03 (read-only audit log)

- Instance: LP03
- Run: /run-canon-audit (C-10), second run, 2026-12-13
- Lane: ALCA Mode B
- Category: 7 (Ledgers and specs). Protocol section E (spec instances).
- Date: 2026-12-13
- Role: read-only. The only file written is this log.
- File group (each read in full), under `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/`:
  1. `chapter-001-spec.md`
  2. `chapter-007-spec.md`
- Lane reads: guardrails `_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-story-spec-law.md`, `guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`; Part 38 by targeted read (template, Rules 2.4.3 to 2.4.13).

## Progress

READ IN FULL: chapter-001-spec.md (644 lines)
READ IN FULL: chapter-007-spec.md (812 lines)

## Findings

### LP03-F01 — Major — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-007-spec.md:550` (also at :561, :563)
- Evidence: "the span is colder than it looks from the other side, as she said once before"
- Wrong: the plan has Valia call back a remark, and says the reader heard "the queen's remark" in Chapter 003, and :563 quotes Chapter 003 as "colder than it looks from this side". No spec of the Section plans that remark (Grep of `colder` across the Section 1 spec folder hits only this file; `chapter-003-spec.md` has no such line). The words survive only as a place fact in `ledger-worlds-location/azure-sky-palace.md:55` ("it is colder than it looks from the other side"). Clean-slate residue of a written-page line: a drafter would write a callback to something never said. The two quoted wordings also differ (other side / this side).

### LP03-F02 — Minor — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-007-spec.md:43`
- Evidence: "met in use under the Canon Amendment of 2026-10-20, with the ledger text owed."
- Wrong: stale. The same spec (:150, :753) says the ledger text is written; the 2026-10-21 correction (:797) fixed two such lines and missed this one.

### LP03-F03 — Minor — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-007-spec.md:171` (also :161)
- Evidence: "a gate opens only for a pupil whose quest level reaches that landing"
- Wrong: the Area 01 Purpose and anchor 1 omit the author's exception recorded at :709 and in `sapphire-ascent-academy.md:125` ("the first gate is open to all pupils, the Unawakened included"). An Unawakened pupil has no quest level (:763), so the body as written shuts the first gate to them.

### LP03-F04 — Minor — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-001-spec.md:621` (also :620)
- Evidence: "which the Gate 2 of Area 03 replaced with the written wording under Rule 3.6.1 item 2"
- Wrong: clean-slate residue. A note records Gate 2 syncs and "written wording" for Areas that do not exist (all `PLANNED`, story unwritten); `clean-slate.md` Scrub rules remove gate records. The author ruling ("Cut them") stays; only the account of the write is residue. Steers nothing.

### LP03-F05 — Minor — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-001-spec.md:35`
- Evidence: "a small petition heard in full and the hearing begun"
- Wrong: the header Closing beat still ends at "the hearing begun"; Area 04 (:337, :346, :363) has the king give his finding and the clerk read the next name, by the author's direction of 2026-10-06. Note :610 records the mismatch but the header, which governs Gate 1, was never brought to it.

### LP03-F06 — Info — category 7 — STRUCTURAL: no
- File: `.../part-1/chapter-001-spec.md:92`
- Evidence: "Medium (Area 02), Slow (Area 03)"
- Observation: the Scene Map's Scene pacing cell gives two values for scene S2; Part 38 Rule 2.4.12 names one of Fast, Medium or Slow. The per-Area pacing lines are clear, so nothing is misled.

## Checks with no finding
- Header form: both CONFIRMED, v1.1, Last Updated 2026-12-13, Last Sync none, built-against `story start`; every Area status PLANNED (4 and 6); Build mode whole; size targets 3,000 (custom, whole Chapter); word-band arithmetic agrees.
- Registry rows agree (CONFIRMED v1.1, 2026-12-13, 0/4 and 0/6 Areas).
- Parent entries (Novel-Part Spec 1.1.1, Chapter 001 and 007) agree with the headers; departures are recorded as variance notes.
- Calendar: weekdays and Phase Days agree with Part 41 (PD 1 Orvil, PD 48 Sanvil, PD 49 Mavil); calendar ledger holds no row.
- Named items and moves: ledger rows exist for Practised Hand, Midrib Stay, Leafdash, Leafhop, First Grip, Brightwater Wash; Burnished Envelop has no register row yet, as the spec says; Manual Ledger rows agree with the spec.
- Tier D rows exist for all persons named; sampled levels and Behavioral codes exist in the ledgers (spread sample, not every code).
- AL-6: no forbidden realm term in either file. No inline settled/open/asked tags in the bodies.
- Level Table Mention columns and Situation lines: recorded author deferrals (2026-12-12), not findings. Seven unruled Tier D names in Chapter 007: recorded Open item, not a finding.

## Unread
None.

## FOR ANOTHER INSTANCE
- `ledger-character-side/_tier-d.md` holds Active rows (lines 57-63) for Chapter 004 intake names that `chapter-007-spec.md:812` says were withdrawn in Chapter Spec 004 on 2026-12-11 and "bind nothing".
