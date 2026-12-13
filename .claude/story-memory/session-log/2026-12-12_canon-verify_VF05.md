# Canon fix verification 2026-12-12: instance VF05

- Instance: VF05 (VERIFY), run 2026-12-13. Read-only; this file is the only file written.
- Logs verified: 2026-12-12_run-canon-audit_LH01 to LH05 (54 numbered findings). "For another instance" notes are not counted.
- Basis: the files as they stand now; `temp/canon-fix/decisions.md`, `approval.md`, `review/03-questions.md` (defaults accepted under D40), the PH proposals.
- Method: Grep and Read of the current text. `_archive` and `calibration/` not read.

## Counts

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | 0 | 7 | 32 | 6 | 45 |
| BY-RULING | 0 | 0 | 1 | 4 | 5 |
| OPEN | 0 | 0 | 1 | 3 | 4 |
| NEW | 0 | 0 | 2 | 0 | 2 |

## OPEN

### LH04-F02 | OPEN (half fixed) | Minor
- The hero-only fields, Trust Capital words, Reset note and cascade landings are in. The Section 9 part is done only for bison, hercules, valia and varys.
- `ledger-character-hero/aalia.md:445`, `aegon.md:519`, `aeries.md:434`, `varya.md:504` still read `## Section 9 — Arc Status (B/L)`, and none of the four files holds a `Narrative Function` or `Arc Trajectory` line (Grep: only bison 623-624, hercules 521-522, valia 552-553, varys 549-550).
- `review/03-questions.md:131` (accepted default) says the missing Section 9 fields and template labels are added; PH01 and PH02 drafted neither.
- To close: rename the four headings to `Narrative Role and Arc Status (B/L)` and add the two lines as `OPEN-AREA` (hero files: shown to the author first).

### LH01-F08 | OPEN (half fixed) | Info
- Fields are added. The finding's Section 9 heading remains in `aalia.md:445`, `aegon.md:519`, `aeries.md:434`, `varya.md:504`. Same root as LH04-F02.
- To close: the LH04-F02 fix.

### LH04-F10 | OPEN | Info
- `hercules.md:229` still reads "Combat Level Advantage (Part 3/5)" (Part 37 Area 2.1 cites Part 16 Rule 16.16.4.2), and the 11.4 table has no ceremony, subordinate, foreign-ground or observed row. PH04 recorded "no change"; no D number or Open note covers it.
- To close: change the citation, or the author records that the observation is left.

### LH05-F09 | OPEN | Info
- Part 30 setups row 13 is listed in `varys.md:584` only, not in `valia.md:587-589`, `aalia.md:482-484` or `aeries.md:471-473`. PH01, PH02 and PH05 recorded "no change"; no D number or Open note covers it.
- To close: add the row to the three adult rulers' blocks, or the author records that the lists need not be exhaustive.

## NEW

### VF05-N1 | NEW | Minor (from the fix of LH02-F10)
- `ledger-character-hero/varya.md` 11.6 now holds 11 rows (lines 1035-1045) after the Second Awakening and relationship-loss rows were added. Line 1031 still reads "Six usual entries (Part 39 Rule 39.42.4.1) plus three arc-specific", and `ledger-character-hero/_index.md:104` still shows the Drift Map as **9 / 6**.
- To close: restate line 1031 and set the index cell to 11 / 6.

### VF05-N2 | NEW | Minor (from the fix of LH01-F01 and its copies)
- `phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-008-spec.md:798` still tells the Maker's launch brief that "the hero files carry a note of 2026-10-08 that contractions are lawful in dialogue". The notes are now gone from the hero files (no hit).
- To close: drop that clause from the spec's Audit note with a dated line.

## CLOSED and BY-RULING

| Id | Status | Note |
|---|---|---|
| LH01-F01 | CLOSED | No "contractions are now lawful" text left in any ledger |
| LH01-F02 | CLOSED | All eight 11.3a headers read "Shown in Area"; open cells read OPEN |
| LH01-F03 | CLOSED | aalia.md:100 sentence is whole; dangling "until" gone |
| LH01-F04 | CLOSED | aalia.md:1037-1042 has the Superseded table |
| LH01-F05 | CLOSED | aalia and aeries Section 7 rewritten to the ruling; index rows 126-134 agree |
| LH01-F06 | CLOSED | Hero, side and villain indexes read 24 checks |
| LH01-F07 | CLOSED | Court-person lines agree in aalia.md (273, 960) and aeries.md (290-293, 973) |
| LH01-F09 | CLOSED | aalia and aeries pointers name the folder, and the location file holds the 5.x headings. Outside the finding: aegon.md keeps 16 bare `gale-kingdom.md` pointers |
| LH02-F01 | CLOSED | No MAIN, primary or central-spine label left in the hero files |
| LH02-F02 | CLOSED | Contraction notes corrected in aegon.md and varya.md |
| LH02-F03 | CLOSED | aegon.md Section 7 and error list written to the 2026-10-18 ruling |
| LH02-F04 | CLOSED | The "defect to be amended" sentence is gone (aegon.md:595, 908 say the table agrees) |
| LH02-F05 | CLOSED | The dead quoted evidence passages are gone |
| LH02-F06 | CLOSED | aegon.md:1061 reads seven bound members |
| LH02-F07 | CLOSED | Headers and cells fixed |
| LH02-F08 | CLOSED | The three Aegon flags are index rows 69-71 |
| LH02-F09 | CLOSED | varya.md:920 reads seven of twelve |
| LH02-F10 | CLOSED | Both rows added with OPEN-AUTHOR cells (PH02-Q2 A); see VF05-N1 |
| LH02-F11 | CLOSED | varya.md:325 gives "Your Majesty", slot filled |
| LH02-F12 | CLOSED | No "Area 13" mis-cite left in varya.md |
| LH02-F13 | CLOSED | Peg Room lines now cite the Chapter Spec as a plan (varya.md:495, 1025) |
| LH02-F14 | CLOSED | varya.md:131 states the Part 16 band crosses at age 12; L30-CROSS-07 is conduct only |
| LH02-F15 | CLOSED | Fields, Trust Capital words and Reset note added |
| LH02-F16 | BY-RULING | Author rulings kept under the clean-slate Keep rule (PH02, not applicable) |
| LH02-F17 | CLOSED | Extra header line, emphasis, run-together line, stray bullet and tier label fixed |
| LH03-F01 | CLOSED | No false contraction licence left |
| LH03-F02 | CLOSED | Hero-only fields, Trust Capital, cascade landings and Reset note added |
| LH03-F03 | CLOSED | bison.md:1111 header and cells fixed |
| LH03-F04 | CLOSED | Placeholder bullet removed; each block names its move in its own lines (PH03 entry 6, approved) |
| LH03-F05 | CLOSED | No "PLANNED rows" footer left in any ledger |
| LH03-F06 | CLOSED | bison.md:691 reads six Layers |
| LH03-F07 | CLOSED | Named Weapons fields (bison.md:606, hercules.md:504) carry the lost-at-exile ruling |
| LH03-F08 | CLOSED | bison.md:663-664 add setups rows 11 and 12 |
| LH04-F01 | CLOSED | hercules.md:191 states the current contraction rule |
| LH04-F03 | CLOSED | Header fixed |
| LH04-F04 | CLOSED | Footer clause gone |
| LH04-F05 | CLOSED | hercules.md:231 reads Spear, Saber, Halberd; the "reserved for later Phases" wording is left by PH04-Q3 (D40) |
| LH04-F06 | BY-RULING | No E-number list; "No change", review/03-questions.md:119 (PH04-Q2, PH05-Q1; D40). The note at hercules.md:580 and valia.md:605 now says the numbers are file-local |
| LH04-F07 | CLOSED | hercules.md:560-561 add rows 11 and 12 |
| LH04-F08 | BY-RULING | Entry 4 wording stands; an Evolution Entry is not edited (D76) |
| LH04-F09 | BY-RULING | The two dates stand in an entry that is not edited (D76); the audit said both may be true |
| LH05-F01 | CLOSED | valia.md and varys.md notes corrected |
| LH05-F02 | CLOSED | 11.3a headers and cells fixed |
| LH05-F03 | CLOSED | valia.md:1109, 1123 say the Signet Court inherits the palace block; no "unregistered" wording left |
| LH05-F04 | CLOSED | Footer clause gone |
| LH05-F05 | CLOSED | Fields added; the split Section 4 labels are left by PH02-Q3 (D40) |
| LH05-F06 | CLOSED | varys.md:1190 reads Entry 4 (D114) |
| LH05-F07 | CLOSED | varys.md:980 tally 31 / 238 / 22 agrees with the register |
| LH05-F08 | BY-RULING | "Eleven years" stays the author's wording (PH05-Q2, review/03-questions.md:121; D40) |
| LH05-F10 | CLOSED | The written "Captain" form is gone (D89) |
