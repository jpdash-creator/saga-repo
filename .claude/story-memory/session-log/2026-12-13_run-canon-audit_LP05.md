# /run-canon-audit 2026-12-13, instance LP05

- Instance: LP05
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only. The only file written is this log.
- File group (each read in full), under `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/`:
  1. `part-1/chapter-003-spec.md` (ref 1.1.1.003)
  2. `part-2/chapter-001-spec.md` (ref 1.1.2.001)
- Special care: check part-2 Chapter 001 for any trace of an abandoned draft or partial write.

## Progress

Both files read in full. Cross-reference checks were targeted (registry rows, parent entries, ledger codes, levels,
move IDs, registers, location files). Some Grep calls timed out and were re-run narrower.

### File 1: part-1/chapter-003-spec.md

LP05-F01 | Major | cat 7 | STRUCTURAL: no
- `...\part-1\chapter-003-spec.md:212` "breath clouds hanging, the hedge bare; the season is the last month of winter"
- also at :193 ("the guards and the narrow; the hedge"), :230 ("the road watched before the hedge breaks"), :324
  ("the wait in the hedge")
- Against :96 and :160 ("there is no village, no hedge, no thorn and no village-edge detail anywhere in the scene")
  and the Settled note at :812 ("Every hedge reference of v1.0 is replaced by the forest edge"). The Area blocks plan
  a thing the standing exclusion forbids; a drafter following Area 01 or 02 would write it and Gate 1 would flag it.

LP05-F02 | Minor | cat 7 | STRUCTURAL: no
- `...\part-1\chapter-003-spec.md:316` "its code is Not yet registered, so Rule 39.23.1.5 makes the registration a
  blocking item" (the same line ends by saying the code was amended; `redhaft-vanguard.md:87` reads Registered
  2026-10-08).
- also at :212 ("no ledger file exists for it yet"; `ledger-worlds-location/lower-road.md` exists), :844 (says the
  Behavioral Plans of Areas 01 and 02 still read three persons as not registered; :223 and :315 read registered),
  :863 (calls the Nine Halls change pending; `nine-halls.md:252` has made it).
- The 2026-12-12 correction note says the ledger stands on any such difference, so Minor.

READ IN FULL: .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md (879 lines)

### File 2: part-2/chapter-001-spec.md

LP05-F03 | Minor | cat 7 | STRUCTURAL: no
- `...\part-2\chapter-001-spec.md:65` "On the page in Areas 03 to 06" (Aalia); also :64 (Aeries "Areas 01 to 06"), :66
  (Aegon "Areas 04 to 06").
- Against Area 06, :629 and :640 ("Aegon, Varys, Aeries and Aalia are off the page"). The thread map and the Area block
  disagree on who is on the page.

LP05-F04 | Minor | cat 7 | STRUCTURAL: no
- `...\part-2\chapter-001-spec.md:85` "a Senior of the middle Levels (the page's own words; no Level number written)"
- also at :86
- Clean-slate residue: a claim that written prose states these levels; no page exists.

LP05-F05 | Info | cat 7 | STRUCTURAL: no
- `...\part-2\chapter-001-spec.md:87` "the drafting agent names him", while `ledger-character-side/_tier-d.md:113`
  already holds the Captain as Bjarne Strand (Baseline name). The correction note at :775 (5) records that the ledger
  stands, so this is an observation only: a drafter must use the ledger name and not coin one.

Checked clean: header form, Spec Status, Last Sync none, built-against stamp, Area statuses PLANNED (6 of 6 in each),
registry rows (status, version, Last Updated, Coverage 0/6), parent entries (departures are recorded as variances),
dates, weekdays and Phase Days, Engagement Ledger gap arithmetic (spot-checked), cited Signature codes (spot-checked in
the ledgers), levels, move IDs and names, named-item and Named-Move rows, no inline tags, no forbidden realm
vocabulary. The missing Level Table and Situation lines of Chapter 003 are the author's recorded deferral.
Abandoned draft: no staged chapter file in `.claude/temp/` for it and nothing under `projects/` but icons; no ledger
cites ref 1.1.2.001 or 1.1.1.003. Draft traces that remain are in ledger files (below).

READ IN FULL: .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-2/chapter-001-spec.md (783 lines)

## FOR ANOTHER INSTANCE

- `ledger-character-side/_tier-d.md:114-118`: the unnamed-person rows dated 2026-11-03 carry beats and quoted speech
  that are not in Chapter Spec 1.1.2.001 (the keeper's rag on the latch; the carter's quoted line; the boy's "Is that
  the king?"; the messenger's report); likely residue of the abandoned draft.
- `ledger-character-side/_index.md:170` and `ledger-character-villain/_index.md:67`: derived behavioral lines for Ansel
  Roke and Hadric Stoll still name a hedge that the author removed (see LP05-F01).

## COUNTS

Critical 0, Major 1, Minor 3, Info 1. NOT READ: none.

