# /run-canon-audit 2026-12-13: instance LH04 log

- **Instance:** LH04
- **Lane:** ALCA Mode B, ledger-facing (read-only)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-13
- **File group (read in full):** `E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\hercules.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\hercules.md (1,223 lines)

Guardrails read: `_index.md`, canon-scorecard, alca, ledger-schema-law, ledger-update-law, prohibited-creative-acts; `commands/clean-slate.md`.
Templates read: Part 37 Areas 2.1 to 2.3; Part 39 Area 41.5 and Area 42.4.

## Checks with no finding

- AL-6: the only forbidden-realm-term hits are the prohibition list at line 265.
- Clean-slate residue: Sections 10 and 12 are empty to their headers; Section 13 is story-start; no line records written prose.
- Section 11.1: 291 of 291 lines (45 ASKED, 215 DERIVED, 31 N-A); layer sums agree; 13 Signatures across 10 Layers; 2 immutable.
- Section 11.3a rules against Rule 39.41.5.2; drift map against Rule 39.42.4.1; setups rows 2, 3, 10, 11, 12 against Part 30.
- `character-kits.csv` PER-HRC-01 to 04, `characters.csv` HRC row and `cultivation/kits.csv` six CMAN rows agree with Section 3.
- Kingdom open items 13 and 14 (`azure-sky-kingdom-state.md`) exist and are still pending, as the ledger says. Greenhollow Cross code "None" agrees with 11.5.

## COUNTS: Critical 0 · Major 0 · Minor 9 · Info 2

## Findings

All are category 7, file `ledger-character-hero/hercules.md`. Where the scorecard wording could support Major, the lower severity was taken and the reason is given.

**LH04-F01 · Minor · AL-5 · line 874 · STRUCTURAL: no**
"mastery is Expert (kit rows in character-kits.csv)". The six CMAN kit rows are in `ledger-manuals/cultivation/kits.csv`. `character-kits.csv` holds only the four PER-HRC rows, at mastery Novice. Minor, not Major: line 284 of the same ledger names the right file.

**LH04-F02 · Minor · AL-1/AL-8 · line 231 · STRUCTURAL: no**
"Additional weapon forms (Spear, Saber, Halberd) reserved for later Phases per formal Canon amendment". Line 286 says he "can use Spear, Saber (blade) and Halberd" with Basic to Advanced Usable (author ruling 2026-10-05), and `characters.csv` lists HTH;SPR;SAB;HAL. Line 231 was not brought into line.

**LH04-F03 · Minor · AL-4 · lines 1110-1116 · STRUCTURAL: no**
Block 11.5 has no `Rank modulation (L19-RANKMOD)` line, which the Part 37 template requires (ledger-schema-law SKILL line 312). The other seven hero ledgers carry it. The value exists in 11.1 (line 801).

**LH04-F04 · Minor · AL-2 · lines 429-437 · STRUCTURAL: no**
The "WHICH CAT CATEGORY APPLIES" table stops at CAT-7. Part 29 has eight categories; CAT-8, Lateral and Intimate Address (dialogue skill lines 695 and 851-875), governs friends, rivals, enemies and commoner equals, so it governs Bison and the villagers. The Bison row (line 445) rests on 11.4a and agrees in result. No hero ledger mentions CAT-8 (one root cause, also at the other seven).

**LH04-F05 · Minor · AL-5 · line 580 · STRUCTURAL: no**
"the E-numbers cited in this ledger are its own numbered evidence points". No list of E1 to E27 exists in this file or any character ledger, so the evidence citations on the DERIVED lines (E-keys on many lines, first at 617) cannot be resolved. Minor: the registered values are complete and usable; only the provenance is unresolvable.

**LH04-F06 · Minor · AL-1 · line 30 · STRUCTURAL: no**
"the permission is live in exactly three places". Section 2 lists four Narrative Conditions (lines 259-262), the fourth allowing realm words in an explicit reveal to an in-system character. Also at lines 179, 424, 478 ("three narrative conditions"; line 424 calls them the only places a self-identity statement is admissible, while line 260 says "always admissible"). `bison.md` lines 34-35 use the same count.

**LH04-F07 · Minor · AL-1 · line 167 · STRUCTURAL: no**
"Author confirmation flagged ... The author may revise or reject". Line 168 records `[KEEP PROFILE]` on 2026-10-07 and "the flag on this element is closed". Also at lines 27 and 153 ("flagged for author confirmation").

**LH04-F08 · Minor · AL-3 · line 532 · STRUCTURAL: no**
"toward a first practised named move in the second half of the Section". Canon Amendment 2026-10-19 allows named moves from Chapter 006 (Part 30 line 457; ledger lines 276 and 874 say it supersedes the old placement). The Motive Seed line carries no dated pointer.

**LH04-F09 · Minor · AL-4 · line 1201 · STRUCTURAL: no**
"Append-only: an entry is never edited or deleted". The template (ledger-schema-law SKILL line 373, Canon Amendment 2026-12-12) adds the exception that Gate 2 completes in place the Area Ref of an entry registered before its Area is written. Entries 1 to 12 all read "not yet shown", so the exception applies to them. Also at the Section 14 headers of the other seven hero ledgers (one root cause).

**LH04-I01 · Info · line 874 · STRUCTURAL: no**
"Double Heave, Overbearing Force and Shoulder Ram are held back in Chapter 006". Double Heave (CMAN-INT-STR-008) and Shoulder Ram (CMAN-INT-STR-006) are not in any manual of Hercules's kit (line 284). The hold-back is the author's ruling, carried in the Chapter 006 spec line 88; nothing to fix unless the kit was meant to hold them.

**LH04-I02 · Info · lines 439 and 448 · STRUCTURAL: no**
The ceremonial style is described as used at "a formal court opening or a petition". The kingdom block's open item 16 (`azure-sky-kingdom-state.md` line 709) records the author's 2026-10-06 direction that the full style is not for petitions, still pending; that wording stands until ruled, but a drafter is told to stop and ask. The ledger does not say so.

## FOR ANOTHER INSTANCE

- LH01: `ledger-character-hero/_index.md` lines 31-38 give Last Updated 2026-12-11 for every hero; `hercules.md` line 8 says 2026-12-12.

## NOT READ

None in the file group.
