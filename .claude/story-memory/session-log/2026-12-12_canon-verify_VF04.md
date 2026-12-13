# Canon fix verification, instance VF04 (2026-12-13)

Logs checked: LP06, LP07, LP08, LP09, LV01, LW01, LW02, LX01, LF01, LF02, LF03 (125 findings). Read-only. No audited file was edited.

Method: each finding was read against the current files by Grep and targeted Read. Rulings were taken from `decisions.md`, `approval.md` and, for D40 defaults, `review/03-questions.md` (Parts 5 and 6).

## Counts

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | | | | | 73 |
| BY-RULING | | | | | 32 |
| OPEN | 0 | 0 | 7 | 13 | 20 |
| NEW | 0 | 0 | 0 | 0 | 0 |

The half-made date sync and the stale open-item tally (LF02-F05) are counted under their original ids, not as NEW.

## OPEN, Minor

**LP06-F04 | Minor.** The registry row and the spec header still disagree, now the other way round. `phase-section-part-chapter-area-specs/_index.md:110` reads `| ... chapter-004-spec.md | 1.1.1.004 | CONFIRMED | v1.0 | 2026-12-13 |`, while `chapter-004-spec.md:6` reads `**Last Updated:** 2026-12-12`. The same holds for all 13 specs (index rows 94, 100, 101, 107 to 116 read 2026-12-13, every header reads 2026-12-12); six of those specs carry notes dated 2026-12-13. To close: make each row equal its header (or move the headers to 2026-12-13).

**LP09-F02 | Minor.** `chapter-009-spec.md:7` reads `**Light Continuity Audit:** none recorded; no date and no verdict of a light audit or a final sweep is held in this file or in the registry`. The wording is now true, but the Part 38 template (line 148) allows only `PASS YYYY-MM-DD` or `pending`. To close: run the light audit and record it, or write `pending`.

**LW01-F01 | Minor.** Location index `Last Updated` cells still do not equal the files. Example: `ledger-worlds-location/_index.md:44` Millbrook reads `2026-12-13`; `millbrook.md` reads `**Last Updated:** 2026-12-12`. 47 of the 52 entity files read 2026-12-12 against rows of 2026-12-13 (only aerie-palace, aerie-plateau, azorion, azure-sky-palace and gale-kingdom read 2026-12-13). Row 95 (Brackenhold) reads 2026-12-11. To close: set each cell from its file header.

**LW02-F10 | Minor.** `ledger-worlds-kingdom-state/_index.md:37` still reads `Azure Sky Kingdom ... | Active | 2026-09-29 |` against `azure-sky-kingdom.md:6` `2026-12-11`. Rows 39 to 41 (Saltmere, Ironshore, Cindervast) read 2026-12-13 against files of 2026-12-12. To close: set each cell from its file header.

**LF01-F02 | Minor.** `ledger-people-society-faction/_index.md:36` Concord row reads `2026-12-13` against `azure-crafters-concord.md:6` `2026-12-12`. The Moon Sect rows 44 to 46, Aster House (38) and the Wing (42) show the same mismatch, and the index header (line 6) still reads 2026-12-11, older than its own rows. To close: set each cell from its file and move the header date.

**LF02-F05 | Minor.** `gale-kingdom-military.md:872` reads `Its fourteen open items are untouched, its nine closed items (1, 2, 7, 13, 14, 15, 21, 22 and 23) stay closed`. `gale-kingdom-state.md:606` reads `20 items are listed and 9 remain open; items 1, 2, 5, 7, 13, 14, 15, 16, 21, 22 and 23 are closed` (rows 5 and 16 now read CLOSED AS MOOT, lines 614 and 625). To close: copy the state file's tally into line 872, or replace it with a pointer to §G16.9.

**LF03-F02 | Minor.** `ledger-people-society-affiliation/_index.md:52` Lyraen River Compact still reads `2026-09-29` against the file's `2026-12-11`. `ledger-people-society-civilization/_index.md` lines 31, 32 read `2026-09-29` and line 34 `2026-10-04` against files of 2026-12-11. Affiliation row 51 (Northern Accord) reads 2026-12-13 against the file's 2026-12-12; Registry B row 66 reads 2026-09-29. To close: set each cell from its file.

## OPEN, Info

**LP06-I01 | Info.** `chapter-004-spec.md:915-916` still records the scene-anchor changes under the light exception of Part 38 Rule 3.5.2 with the status CONFIRMED; no note puts the reading to the author. To close: the author's reading, or one Open note.

**LV01-I03 | Info.** `ledger-schema-law/SKILL.md:1175` still gives two overlapping cell rules (six-trait line for a Tier C Kind; `see the Kind file` for any Kind with a file). To close: say which wins.

**LV01-I05 | Info.** The six Kind files keep the short Kind-level Section 13 (for example `bone-fox-kind.md:155`, now with a Debts and limits clause) without the template's state fields, wounds table or footers. To close: a Kind form in Part 37 Area 3.10, or add the fields.

**LW01-F10 | Info.** `ledger-worlds-location/_index.md:34` still marks no `Area Tier`, `CS%`, `TS%`, `Controlling Faction` or `Ledger Ver.` column B or L. To close: add the marks or record that template 2.11 assigns none.

**LW02-I02 | Info.** `stirrup-ford.md` Section 5 still runs 5.1, 5.3, 5.4, 5.5 (lines 69 to 81). Nothing points at 5.2. To close: renumber, or leave as harmless.

**LW02-I03 | Info.** `Index Version` still reads `v1.0` in the location, travel and distance indexes and `10.0` in the calendar and kingdom-state indexes. To close: one version form.

**LF01-I05 | Info.** `aster-house.md:49` still lists `Ansel Roke ... Hobb Marlow, Emmet Wicker and Perrin Lisle` as patients, while the Chapter 004 Spec plans an empty bed for Perrin Lisle and the location file no longer names him. To close: drop him from the ledger line or leave it with a note.

**LF02-I02 | Info.** `gale-kingdom-military.md:532` (and 376) still reads that item 11a is `settled in practice`, from a plan ruling. To close: say "planned".

**LF02-I04 | Info.** `gale-kingdom-military.md:831` still reads `the acknowledgment rows and every holding rule are unchanged` under the head note that sets the acknowledgment aside. The supersession sentence resolves it. To close: a pointer on line 831.

**LF03-F05 | Info.** `northern-accord-expeditionary-wing.md:102` still reads that the dead are kept on `this file's casualty roll`, which the file does not yet hold. To close: say the roll opens at the first recorded death.

**LF03-F10 | Info.** `dark-moon-sect.md:21` (and the two sister files) still carry no pointer to the Northern Frozen Marches valleys or the Accord observer role; the location side is now fixed. Optional back-pointer.

**LF03-F11 | Info.** `northern-accord.md:51` still reads `Both command posts are recorded there as named-but-not-yet-established` with no pointer to the ruling of 2026-10-22. To close: add the dated pointer.

**LF03-F12 | Info.** `northern-accord-expeditionary-wing.md:203` still heads §6.6 `NAMED, NOT EDITED` over one generic sentence that names nothing. The Northern Accord footer half is fixed. To close: retitle §6.6.

## CLOSED (73)

- LP06: F01, F05, F06, F07 CLOSED.
- LP07: F02, F03, F05, F07 CLOSED; I02 CLOSED (historical provenance, no defect).
- LP08: F02, F03, F04 CLOSED.
- LP09: F03, F05 CLOSED.
- LV01: F01, F02, F03, F04, F05, F06, F07, F08 CLOSED; I01, I02, I07 CLOSED.
- LW01: F02, F03, F04, F05, F06, F07, F09 CLOSED.
- LW02: F01, F02, F03, F04, F05, F06, F07, F08, F09, F11 CLOSED; I01, I04 CLOSED.
- LX01: F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11 CLOSED.
- LF01: F01, F03, F04, F06, F07, F08 CLOSED; I01, I03, I04 CLOSED.
- LF02: F01, F02, F08 CLOSED; I03 CLOSED (prohibition notes only, no defect).
- LF03: F01, F06, F07 CLOSED; F08, F09 CLOSED (no defect).

## BY-RULING (32)

- LP06-F02 BY-RULING (D21). LP06-F03 (D20). LP06-F08 (Open note, `chapter-004-spec.md:935`). LP06-I02 (Open note, :934).
- LP07-F01 (D20). LP07-F04 (D77, D45; Open note `chapter-005-spec.md:880`). LP07-F06 (Open note, :878). LP07-I01 (D21). LP07-I03 (D90a, Part 38 Rule 2.3.9). LP07-I04 (Open note, `chapter-003-spec.md:877`).
- LP08-F01 (D20).
- LP09-F01 (D20). LP09-F04 (Open note `chapter-009-spec.md:1138`). LP09-F06 (:1139). LP09-F07 (:1144). LP09-F08 (:1140, :1141).
- LV01-I04 (D40; FV01-Q1). LV01-I06 (author's ruling of 2026-10-08, lighter file).
- LW01-F08 (dated scan records kept under the clean-slate rule). LW01-F11 (Part 37 Area 2.4; D72).
- LX01-F12 (guide post). LX01-F13 (OPEN-AUTHOR, `ledger-manuals/_index.md` ruling 12). LX01-F14 (recorded deferral in `the-man.md`).
- LF01-F05 (`date OPEN-AUTHOR` recorded). LF01-I02 (D19d).
- LF02-F03 (D40; FF02-Q3). LF02-F04 (the line quotes the author's ruling of 2026-10-18). LF02-F06 (D40; FF02-Q1). LF02-F07 (D19d). LF02-I01 (D19d).
- LF03-F03 (D19d; D40, FF03-Q1 and Q2; the Moon Sect half is fixed). LF03-F04 (`date OPEN-AUTHOR` recorded).
