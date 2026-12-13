# /run-canon-audit LP06 log, 2026-12-13 (second run)

- Instance: LP06
- Lane: ALCA Mode B, spec instances (protocol section E)
- Category: 7 (Ledgers and specs)
- File group (read in full): `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md`
- Only file written by this instance: this log.
- Disclosure: while reading the header of the first run's LP06 log, the Grep returned 30 lines and so showed text below the first `## ` heading (the first run's F01 and part of F02). This was against protocol rule 1. The checks below are made from disk, from the start, against the current files; any finding that matches one of those two is stated on present evidence only.

## Findings

Counts: Critical 0, Major 1, Minor 3, Info 1. Lines below are in `chapter-004-spec.md` unless another file is named. No finding rests on an item the spec records as deferred or Open by the author.

### LP06-F01 | Major | category 7 | STRUCTURAL: no
- Line 920 (also 929): "The 13 working names of 2026-10-17 ... are withdrawn with the file and bind nothing", and the drafting agent picks names at the writing.
- Against: `ledger-character-side/_tier-d.md:57-64` holds Active rows for these persons (Petroc Curnow ... Loveday Rowse), and `chapter-007-spec.md:8` and `:52` (CONFIRMED) plan them as returning names: "Tier D rows of the Chapter 004 intake (Petroc Curnow, Brea Lawry, ...". Also line 913 of this spec settles three of them by name.
- Wrong: a Chapter 004 rewrite that follows this spec may coin new names for persons the ledger and Chapter Spec 007 already hold under the old ones. The withdrawal ruling itself is not the finding; the ledger rows and Spec 007 not agreeing with it is.
- Fix is the author's: keep the ledger names for Chapter 004, or release the rows and Spec 007's names.

### LP06-F02 | Minor | category 7 | STRUCTURAL: no
- Line 8: "This spec holds no Tier D person's name except the Signet Court runner and the two healers of Area 01". Also lines 830 and 920 ("no working name of a Tier D person").
- Wrong: lines 776, 913 and 916 name Hobb Marlow, Emmet Wicker, Jessa Lowe, Gareth Sefton, Perrin Lisle, Tamar Hendra, Petroc Curnow, Silas Uren, Colan Rundle and Loveday Rowse.

### LP06-F03 | Minor | category 7 | STRUCTURAL: no
- Line 166 (anchors 1, 2): "an unnamed runner of the Signet Court brings it", "the unnamed primary healer". Also lines 104, 141, 197.
- Wrong: the Settled note of 2026-10-18 (line 900) and the header (line 49) name them Rafe Ingram and Berta Thaxter (with Ida Norcott). The body was not brought up to the ruling.

### LP06-F04 | Minor | category 7 | STRUCTURAL: no
- Line 106: "The Nine Halls amendment (pending ...)"; also 281, 289. Line 907 says "The author-directed ledger step of the amendment is done".
- Same root (ledger work planned as still to come, but done): line 200 "a new row for ***Watchful Restoration***" and lines 374, 466, 561 (rows exist, `ledger-named-moves/_index.md:96-116`); new Tier D rows "at the one Gate 2" (200, 281, 374; rows exist, `_tier-d.md:54-64`); Aegon's arc cells "written ... at the one Gate 2" (784; already at `aegon.md:528`); line 207 Varya's Check #21 enquiry still to rise (CAT-5 part closed, line 756).
- Wrong: an agent reading the plan body could write duplicate rows or treat the amended Nine Halls text as not yet amended.

### LP06-F05 | Info | category 7 | STRUCTURAL: no
- Lines 106, 800, 847 cite `kellan-rothe` line 390 for the class-of-elders ruling; the ruling paragraph now reads at line 392 (line 390 is the Narrative Function line).

## Checked, no finding
- Header form: CONFIRMED v1.0, Last Updated 2026-12-13, Last Sync none, stamp `story start`, Build mode whole; registry row (`_index.md:110`) agrees (CONFIRMED, v1.0, 2026-12-13, 0/6 Areas).
- All six Areas PLANNED; size 3,000 each, sum 18,000, cap 12,960 and floor 9,900 agree with header, the 2026-12-12 ruling (line 928) and the parent entry; older 17,100 notes are superseded and say so.
- Parent `part-1-spec.md` Chapter 004 entry: name, window, hook, closing beat, pacing, budget agree.
- Clean body, one final Audit and Settlement Notes section; no written-prose residue; Signature "Fired" cells empty.
- Calendar: Day 2 Nuvil, Day 8 Orvil (Part 41); scene numbers S11, S12 follow Chapter 003.
- Engagement Ledgers: minor-step gaps (4 sub-levels, Part 3), affinity reach 6 and 2, TT-2, TT-5, VC-4, VC-6; all 20 sword move IDs, names, types agree with `ledger-manuals/moves/*/STS.csv`; both HEA moves with `advanced/HEA.csv`; 21 new names count.
- Level table "last shown" references agree with Chapter Specs 001 and 003 (sampled Aegon, Varya, Valia, Yun).
- Signature codes spot-checked by Grep in the hero, Yun, Kellan, Max and side-index entries; files for Aster House, the yard (code Registered), Max Pryce exist; Valia kit row on CAZ-ADV-HEA-006 exists.
- Forbidden realm vocabulary: no hit.
- Not findings (author deferrals or Open notes): Level Table and Situation lines (line 924), Varya forecast (932), Chapter 007 lapsed payoffs (933), Area 04 reach line (934), lines 935, 936.

## Read
- READ IN FULL: `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` (936 lines)
- NOT READ: none.

## FOR ANOTHER INSTANCE
- `chapter-007-spec.md:8, :52` and `_tier-d.md` hold the Tier D names that Chapter Spec 004 says are withdrawn (F01).
