# Canon fix verification, instance VF03 (kind VERIFY)

- Run: verification of the canon audit fix pass of 2026-12-12; written 2026-12-13.
- Logs verified: `2026-12-12_run-canon-audit_` LP01, LP02, LP03, LP04, LP05 (47 numbered findings; their "for another instance" items are not counted).
- Rulings read first: `.claude/temp/canon-fix/decisions.md` and `approval.md`.
- Method: Grep and targeted reads of the current files. The specs were not re-read whole. No `_archive` or calibration file was read. No file other than this log was written.

## Counts

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | | | | | 28 |
| BY-RULING | | | | | 13 |
| OPEN | 0 | 0 | 2 | 4 | 6 |
| NEW | 0 | 0 | 1 | 1 | 2 |

CLOSED + BY-RULING + OPEN = 47. The two NEW items are additional.

## OPEN

### LP01-F02 | OPEN | Minor
- Where: `story-memory/phase-section-part-chapter-area-specs/_index.md:110` and `:113`.
- Now: `| phase-1/section-1/part-1/chapter-004-spec.md | 1.1.1.004 | CONFIRMED | v1.0 | 2026-12-13 | 0/6 Areas |` and the 1.1.1.007 row also reads `2026-12-13`; `chapter-004-spec.md:6` and `chapter-007-spec.md:6` read `**Last Updated:** 2026-12-12`.
- Half fixed: the cells are no longer older than the headers, but they still disagree with them.
- To close: make the header dates and the registry cells the same date (the day of the last write).

### LP03-F09 | OPEN | Minor
- Where: `_index.md:113` against `part-1/chapter-007-spec.md:6`.
- Now: registry `2026-12-13`, header `2026-12-12`. Same root as LP01-F02.
- To close: as LP01-F02.

### LP01-F06 | OPEN | Info
- Where: `section-1/section-1-spec.md:7`.
- Now: "the Continuity Checker's light audit of it is not yet run" (v1.6) and "no separate light audit of the written text of this amendment has been run" (v1.10); no audit of the v1.9 text is recorded. No ruling and no Open note on this spec covers it (the Open note of this kind stands only on `part-1-spec.md:740`).
- To close: run the light audit and record the verdict, or add the same kind of dated Open note.

### LP02-F09 | OPEN | Info
- Where: `commands/clean-slate.md:77`.
- Now: "- Spec header: `**Last Sync:** none`; built-against stamp `story start`; `Last Updated` today."
- To close: say the `Last Sync` line applies to Chapter Specs only (Part 38 Rule 11.3.1).

### LP04-F05 | OPEN | Info
- Where: `part-1/chapter-002-spec.md:523`.
- Now: "Hercules holds the viewpoint in Chapter 002, Bison in Chapter 006 and Hercules in Chapter 008 (answered 2026-10-05; carried 2026-10-07)", while the parent now plans three viewpoints in Chapter 006 and five in Chapter 008. The `:610` sentence is fixed; the Variance note at `:706` still counts the force "twice". Both are dated history and steer nothing.
- To close: a dated pointer on `:523`, or an author ruling that dated notes stand as history.

### LP04-F10 | OPEN | Info
- Where: `part-1/chapter-008-spec.md:123`, `:125`, `:155`, `:316`.
- Now: "(Part 29 Rule 29.12.1.3; v0.1, 2026-10-21)" and "appeared on the page in Chapter 006" for Chapters that are not written.
- To close: word the lines as plan ("planned on the page in Chapter 006") and drop "v0.1".

## NEW

### VF03-N01 | NEW | Minor (from the index-date sync)
- Where: `story-memory/phase-section-part-chapter-area-specs/_index.md:94`, `:100`, `:101`, `:107` to `:109`, `:111`, `:112`, `:114` to `:116` (the 11 rows outside LP01-F02 and LP03-F09).
- Now: every registry row reads `Last Updated 2026-12-13`; all 13 spec headers read `**Last Updated:** 2026-12-12`. The registry is meant to carry the file's own state (`guardrail-story-spec-law.md`, Lifecycle 6), and the header governs.
- To close: set header and cell to one date in all 13.

### VF03-N02 | NEW | Info (from the LP03-F03 fix)
- Where: `part-1/chapter-001-spec.md:168`.
- Now: "the palace's location code is registered (one block for the whole palace complex, 2026-10-06)". The fix wrote a dated registration clause into the body (Part 38 Rule 9.10.1); the same clause already stood at `:314` and `:388`.
- To close: drop the date from the three body lines; the note at `:633` keeps it.

## CLOSED

- LP01-F01: CLOSED. C-44 is in Part 38 (Rules 1.2.3(f), 7.1.1, the rollback and completion rules), in `guardrail-story-spec-law.md` items 6 and Specs-survive, and in the registry text.
- LP01-F03: CLOSED (Dalsen and Max Pryce entries stated as held).
- LP01-F04: CLOSED (One Sky row reads 001, 003, 004, 006).
- LP01-F05: CLOSED (Aeries is no longer under "on the page" in the Chapter 001 entry).
- LP01-F07: CLOSED (line pointer corrected, provenance note added at `section-1-spec.md:576`).
- LP01-F08: CLOSED (heading reworded).
- LP02-F02: CLOSED (the old labels survive only as quotations in the correction note).
- LP02-F03: CLOSED.
- LP02-F05: CLOSED (item (6) of the correction note at `part-1-spec.md:733` closes what Chapter Spec 005 settles).
- LP02-F08: CLOSED (digest now stands before the carried line).
- LP03-F01: CLOSED (no Backfill tags in the body).
- LP03-F02: CLOSED (Area 01 reads "flame").
- LP03-F03: CLOSED (see VF03-N02 for the dated clause).
- LP03-F04: CLOSED (note corrected at `:628`).
- LP03-F05: CLOSED (owed Tier D rows and ledger lines corrected in chapter-001 and chapter-007).
- LP03-F10: CLOSED (says the calendar ledger holds no row yet).
- LP03-F11: CLOSED (no temp-draft path left).
- LP03-F12: CLOSED (exception recorded at `chapter-001-spec.md:634` on the author's answers).
- LP04-F01: CLOSED (chapter-002 and chapter-008 now say Gate 2 fills the Area reference and appends no entry).
- LP04-F02: CLOSED (`pending redraft`, Deferred row numbers, Aegon row and rollback clause corrected).
- LP04-F04: CLOSED (list relabelled "(planned)", trees read "up to three of the author's fifteen"; D77).
- LP04-F07: CLOSED (no `(Audit)` tag or pointer left in the body).
- LP04-F08: CLOSED.
- LP04-F09: CLOSED (does not hold: the codes are registered for the pair in `aeries.md` and `aalia.md` as `L14-DELTA-99` and `L14-WITNESS-02`).
- LP05-F04: CLOSED.
- LP05-F05: CLOSED.
- LP05-F06: CLOSED.
- LP05-F08: CLOSED (the guardrail now applies to Chapters 001 to 005, author 2026-12-11; Situation lines deferred under D21).

## BY-RULING

- LP02-F01: BY-RULING (D40, question FP02-H1; carry-in note restated as plan; Open note at `chapter-003-spec.md:876`).
- LP02-F04: BY-RULING (D40, FP02-Q1; Open note at `part-1-spec.md:739`).
- LP02-F06: BY-RULING (D40, FP02-Q3; Open note at `part-1-spec.md:740`).
- LP02-F07: BY-RULING (the author's answer of 2026-10-18, recorded at `part-1-spec.md:512` and `:552`).
- LP03-F06: BY-RULING (D20; Deferred notes stand in all nine Part 1 Chapter Specs).
- LP03-F07: BY-RULING (D40, FP03-Q1 and FP07-Q2; the standing Open note at `chapter-001-spec.md:592`). For the next `/chapter-spec` run: `chapter-005-spec.md:98` and `:379` still say the Chapter 001 notice made the joke.
- LP03-F08: BY-RULING (D3; the status stays CONFIRMED and the spec records why).
- LP04-F03: BY-RULING (D20; Deferred note at `chapter-002-spec.md:714`).
- LP04-F06: BY-RULING (the log itself found no defect; the notes record the author's ruling of 2026-12-11).
- LP05-F01: BY-RULING (D20; the body line `chapter-003-spec.md:95` is left, and the note at `:869` reads it under the Level-Once Rule).
- LP05-F02: BY-RULING (D25; Deferred note at `part-2/chapter-001-spec.md:712`).
- LP05-F03: BY-RULING (D40, FP05-Q3; Open note at `part-2/chapter-001-spec.md:778`; the accounts of the removed draft and the staged-text quotations are gone).
- LP05-F07: BY-RULING (D45; Open note at `chapter-003-spec.md:879`; the older notes are explained at `:869` item (5)).
