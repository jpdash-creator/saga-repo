# /run-canon-audit 2026-12-13, instance LP04 log

- Instance: LP04
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only; this log is the only file written.
- File group (under `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/`):
  - `chapter-002-spec.md`
  - `chapter-008-spec.md`
- Parent: `part-1-spec.md` (same folder), targeted reads.

## Log

READ IN FULL: .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-002-spec.md (721 lines)
READ IN FULL: .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-008-spec.md (826 lines)

## Findings (all category 7)

### Major

**LP04-F01 [Major] chapter-008-spec.md:163** (also at 153). STRUCTURAL: no.
Quote (line 811, the author's ruling): "condensed and goes in this order: the dead first (the walk over the ground), then the far ford; Hercules's telling follows".
The plan body was never changed. Anchor (3) still reads "Bison tells the far ford, flat and in full sentences: before the grey ... a file ... crossed ... and the dead lay together", far ford first and the dead last, with no walk over the ground. Scene anchors are a core Check #18 item, so a draft that follows the body breaks the ruling.

**LP04-F02 [Major] chapter-008-spec.md:24** (also at 793). STRUCTURAL: no.
Quote: "the calendar ledger's Current Position reads 1247.2.21 / PD 49".
False. `ledger-worlds-calendar/_index.md:64-65` has a Current Position table with no row (story unwritten; line 62: with no row the clock stands at Phase Day 1). Clean-slate residue that would steer the dating check.

**LP04-F03 [Major] chapter-002-spec.md:325** (also at 318, 390, 397, 465, 472, 630, 682). STRUCTURAL: no.
Quote: "the Area Maker picks the Tier D codes at Gate 1; the registry rows are written at the one Gate 2".
The nine people named for Areas 03 to 05 already hold rows with full codes (`ledger-character-side/_tier-d.md:31-39`), two of them with author-set tokens (line 144, Canon Amendment 2026-10-17). The kept-row notes of the spec (line 655) cover only the four speakers of scene S4. Following the spec would derive second codes over Baseline cells only the author may alter.

### Minor

**LP04-F04 [Minor] chapter-002-spec.md:369** (also at 32, 376, 527, 624). STRUCTURAL: no.
Quote: "Chapter 006 (the village again, a different flat question)".
The author ruled on 2026-10-19 that the flat question is planted in Chapter 002 only (`part-1-spec.md:641`; `chapter-006-spec.md:30`: "this Chapter plants none"). Chapter 002 carries no variance or pointer note. Minor: the setup registers are guides and Spec 006 governs its own Chapter.

**LP04-F05 [Minor] chapter-008-spec.md:303** (also at 222, 227, 308). STRUCTURAL: no.
Quote: "the author's rulings of 2026-10-21 that open it are asked at Gate 1 with the Area text printed as `[EVOLVE]`".
Already ruled: the Settled note of 2026-10-22 (line 813) gives `[EVOLVE]` for the hour, and line 820 says Section 14 holds the entries, with the reversion answer. Lines 227 and 308 still say the answer "is written to the ledger at the Gate 2". Risk of a repeated question or a second Evolution Entry.

**LP04-F06 [Minor] chapter-008-spec.md:458**. STRUCTURAL: no.
Quote: "`B39-L18-WEIGHT-99` (THE PAUSE BEFORE THE PROMISE, immutable) | anchor 3: no pause is planned".
The row sits under "Signatures expected to fire", while line 809 says the Signature "does not fire" and the "Signatures row of the plan [is] superseded".

**LP04-F07 [Minor] chapter-002-spec.md:176** (also at 166, 252, 326, 398, 473; chapter-008-spec.md:95, 96, 145, 207, 287). STRUCTURAL: no.
Quote: "by the author's ruling of 2026-10-06 on Part 39 Rule 39.23.1.5".
Dated ruling provenance in the plan body; Part 38 Rule 38.14 puts it only in Audit and Settlement Notes.

**LP04-F08 [Minor] chapter-002-spec.md:29** (also at 21, 26, 134, 145, 150, 154, 210, 222, 226, 230, 237, 305, 368, 377, 447, and notes). STRUCTURAL: no.
Quote: "The Olympus Suppression Seal (Part 30 setups row 2)".
The *Seal* is a registered named item (author ruling, chapter-008-spec.md:736) and is italic at every mention in every spec file (Part 28 Rule 20.8.2); Chapter 002 sets it in roman throughout.

**LP04-F09 [Minor] chapter-002-spec.md:168** (also at 8, 244). STRUCTURAL: no.
Quote: "the side-character index (the row of Lowen Wray keeps her name, kind, parent file and picked code".
The Tier D rows are in `ledger-character-side/_tier-d.md`; none of the four is in `_index.md`. The correction note (6) at line 713 says the pointers now name `_tier-d.md`; these three do not.

**LP04-F10 [Minor] chapter-008-spec.md:141** (also at 139, 476, 558). STRUCTURAL: no.
Quote: "(last shown on the page in Chapter 003, Area 06)".
The story is unwritten. The wording fix of 2026-12-13 (line 826) replaced "shown" with "planned" for Chapters 005 and 006 only.

### Info

**LP04-F11 [Info] chapter-002-spec.md:101-121.** Section 5.0a says it covers each person who appears; the optional speaker Talan Yeo (line 241) has no row.

**LP04-F12 [Info] chapter-008-spec.md:212.** `B39-L04-CHRONIC-99` "fires again (first in Chapter 006)", but Chapter Spec 002 Area 02 plans it first (chapter-002-spec.md:260). The repetition cell is information only.

## Checks that passed
- Header: both CONFIRMED, `**Last Sync:** none`, stamp `story start`, Build mode whole. All 11 Area status lines PLANNED; size targets 3,000; band arithmetic agrees.
- Registry rows (`_index.md:108` and `:114`) agree with the headers (version, status, date, 0/5 and 0/6).
- Parent chain: name, window, closing beat, pacing and word budget of both Chapter entries in Novel-Part Spec 1.1.1 agree with the specs.
- Scene IDs S4 to S7 and S22 to S24 run without gap or duplicate across Chapters 001 to 009.
- Signature codes of Chapter 002 exist in `hercules` and `bison`; arc cells stand as quoted. Chapter 008 codes checked by sample and by Signature name, not one by one.
- AL-6: no forbidden realm term in either file.
- Level Table and Mention column absent: a recorded author deferral (2026-12-12), not a finding. No fight Area in either Chapter, so no Engagement Ledger or Situation line is owed.
- `skill-index.json` is outside this instance's check.

## Not read
None in the file group.

## For another instance
- LS01: `ledger-character-side/_tier-d.md:27-39`, several descriptor cells read as records of a written scene (for example line 34, the miller "says a nail in place of its split pin 'will do for a day'"; line 37, the child "holds a pebble up to the sun").
