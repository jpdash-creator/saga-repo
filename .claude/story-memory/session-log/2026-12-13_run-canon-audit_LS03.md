# /run-canon-audit LS03 log, 2026-12-13 (second run)

- **Instance:** LS03
- **Run:** /run-canon-audit, second run, 2026-12-13 (read-only audit instance)
- **Lane:** ALCA Mode B, ledger-facing (section D of the protocol)
- **Category:** 7 (Ledgers and specs)
- **File group** (under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`): brannic-ost.md, corin-vale.md
- **Write rule:** this log is the only file written.

## Read record

READ IN FULL: `.claude/story-memory/ledger-character-side/brannic-ost.md` (962 lines)
READ IN FULL: `.claude/story-memory/ledger-character-side/corin-vale.md` (986 lines)

Checked: Part 37 Area 2.1 sections and fields (all present, in order); Section 11 register tallies (291/291; ASKED, DERIVED, N-A counts; Signature spread 12 across 9 Layers, both files); table shapes in Sections 12 to 14; `_index.md` rows for both (tier, first appearance, date agree); Gale, Azure Sky and Wing code membership counts; Manual Kit line against `character-kits.csv`; forbidden realm vocabulary (0 hits); clean-slate residue grep (all hits are rules, labels or plan references). Some Greps timed out on long-line files and were re-run on single files.

## Findings

### LS03-F01 | Major | category 7 | STRUCTURAL: no
`corin-vale.md:742` (also 744-745; against 15 and 898)
Quote: "`B39-L30-BAND-01` — author-gated N-A pending: the age band is supplied at Section 1"
Wrong: the age band is ruled (mid-to-late thirties), line 15 says L30 anchors are live and line 898 says "`L30-BAND` is no longer N-A", yet 11.1 still registers BAND as N-A (with option 01, the young-child code) and PRECOC and BEHIND "registers when the band is ruled". `gunnar-stavik.md` and `magnus-dalsen.md` register BAND-05 and BAND-06 once the age was ruled. Ledger schema drift.

### LS03-F02 | Minor | 7 | STRUCTURAL: no
`brannic-ost.md:14` (also 319)
Quote: "The Wing's unit rung, strength and rank ladder remain OPEN and before the author"
Wrong: the author has ruled the rung and strength (`northern-accord-expeditionary-wing.md:160-161`: company; 112 current, 144 establishment). Only the ladder and the kingdom split stay open. Minor rather than Major: it can cause a needless stop or question, not wrong canon.

### LS03-F03 | Minor | 7 | STRUCTURAL: no
`corin-vale.md:429` (also 627, 771, 798-799; `brannic-ost.md:201` cites a source that disagrees)
Quote: "a month on cold stone taught him that the pass kills through neglected small things"
Wrong: the same files give the Windward posting length as OPEN-AREA (`corin-vale.md:290`, `:798`; `brannic-ost.md:201`; `azure-sky-military.md:327`; wing file `:201`), while these lines and `gale-kingdom-state.md:120` (inside the §7.4 that Brannic cites) say about a month.

### LS03-F04 | Minor | 7 | STRUCTURAL: no
`corin-vale.md:19` (also 148, 238)
Quote: "Habits on record: ... he keeps his sabre at an edge no duty of his post asks of it."
Wrong: the same cell says no description is established, "Nothing is binding" and no weapon is implied; line 148 says no weapon systems and line 238 "Known Weapon Systems: Not yet established", while line 979 and the Manual Kit rest on a sabre the author accepted on 2026-10-22.

### LS03-F05 | Minor | 7 | STRUCTURAL: no
`brannic-ost.md:204` (also `corin-vale.md:293`)
Quote: "allied-kingdom soldier (`_index.md` row)" / "references Varys/Valia solely as distant constitutional figures (`_index.md` row)"
Wrong: neither wording is in either registry row of `_index.md` (lines 61, 146), nor is "proximity only" (Grep of `_index.md`; the nearest text is the Tier rationale paragraph at line 73, "allied-kingdom liaison soldier").

### LS03-F06 | Minor | 7 | STRUCTURAL: no
`brannic-ost.md:88` (also 25; `corin-vale.md:25`)
Quote: "Three checks, any of which fails a line"
Wrong: a speaker's departure from their recorded voice is reported for the author and does not fail the draft by itself, and Check #19 counts are information (guardrails `_index.md`, tier0 row). The fields say a line "fails". Corin's 2026-10-08 note (line 113) softens only element 4.

### LS03-F07 | Minor | 7 | STRUCTURAL: no
`brannic-ost.md:34`
Quote: "none is owed — per the author rulings and, characters are registered separately"
Wrong: cut sentence (scrub damage).

### LS03-F08 | Minor | 7 | STRUCTURAL: no
`brannic-ost.md:38`
Quote: "and §4 carries *Not set* on every line."
Wrong: §4 (lines 158-167) reads "Not set" on two lines only; the others read OPEN-AREA or "Not yet established".

### LS03-F09 | Info | 7 | STRUCTURAL: no
`brannic-ost.md:893`
Quote: "run for a household two days' descent away"
Note: the household is on the Long Coast; the distance ledger's sketch legs from Windward Pass (DIST-003, DIST-014, DIST-012: about 40 + 260 + 320 km road) do not fit two days. His normal station is not fixed, so this is an observation.

### LS03-F10 | Info | 7 | STRUCTURAL: no
`brannic-ost.md:854`
Quote: "Still pending: the Long Coast as a cultural collective (`gale-kingdom.md` §5.1 — **block ABSENT**)"
Note: `ledger-worlds-location/long-coast.md:73-75` now carries the block, "Not yet registered".

### LS03-F11 | Info | 7 | STRUCTURAL: no
`corin-vale.md:216`
Quote: "Tier 3 active (any Tier 4 peak domains are named in the Phase 1 technology profile)"
Note: the owner (`ledger-worlds-kingdom-state/azure-sky-kingdom.md:35`) now says no domain is above Level 3 and any Tier 4 peak would be added by author ruling. The restatement is older wording.

## FOR ANOTHER INSTANCE
- `ledger-named-moves/_index.md:146-148`: full rows for three of Corin's manual moves although the story is unwritten; each says his §3 holds no move block.
- `ledger-character-side/vaneth.md:14, 424`: same stale "rung and strength open" wording as F02.
- `ledger-people-society-faction/gale-kingdom-state.md:120`: "postings of about a month" against OPEN-AREA elsewhere (F03).

## Totals
Critical 0 · Major 1 · Minor 7 · Info 3. NOT READ: none.
