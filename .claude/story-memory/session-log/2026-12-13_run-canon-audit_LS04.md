# /run-canon-audit 2026-12-13, instance LS04 log (second run)

- Instance: LS04
- Lane: ALCA Mode B, ledger-facing (section D of the base protocol, with the 2026-12-13 overrides)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only audit. This log is the only file written.
- File group (each read in full), under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`:
  - `doran-fell.md`
  - `edran-voss.md`
- Template: 2.1 Side Character (`skills/ledger-schema-law/SKILL.md`). The folder `_index.md` is another instance's; targeted reads only.

## Files

READ IN FULL: ledger-character-side\doran-fell.md (937 lines)
READ IN FULL: ledger-character-side\edran-voss.md (958 lines)

## Findings

### LS04-F01 | Major | category 7 | STRUCTURAL: no
- Where: `ledger-character-side/doran-fell.md:279`; also at 275-276 and 288; `edran-voss.md:290` and 293.
- Quote: "speaks all four spoken elements (1, 3, 4 and 5) of the sovereign's full style, once, at the opening of the petition"
- Against: `ledger-people-society-faction/azure-sky-kingdom-state.md:542` (A16.3.4): "the sovereign's full style is for royal ceremonies and is not spoken at a petition." Also noted at line 512.
- Wrong: both character ledgers still tell a drafting agent that a petition is a Layer 2 occasion, and Doran's says the petitioner speaks the full style there. Doran's working floor is petitions, so the wrong line would be written. The owning kingdom block also still states "at a petition" (lines 420, 425, 427, 473, 512), so the 2026-10-06 direction was never carried through. One root cause.
- Note: whether element 1 alone (MODERATE depth) may still be spoken at a petition is not said by A16.3.4; the author may need to say.

### LS04-F02 | Minor | category 7 | STRUCTURAL: no
- Where: `edran-voss.md:402`; also at 867.
- Quote: "`azure-sky-kingdom-state.md` §7 scene records and `signet-court.md` quotation-laden passages are excluded as character evidence"
- Wrong: neither file holds such material now (kingdom-state line 175: "no scene is recorded"; no scene-record text in any ledger). A pointer to removed text (scrub damage); it steers nothing.

### LS04-F03 | Minor | category 7 | STRUCTURAL: no
- Where: `edran-voss.md:884`; also at 190.
- Quote: "any author classification of his realm, any establishment of family, dependents or a bond ... are deliberately NOT pre-mapped"
- Wrong: the author has already classified his realm (Ruler Level 1 Low, §2 line 198; row at 880 says so). Line 190 also flags "superseded realm-unclassified language still standing in §11", and §11 holds no such language now (lines 403, 655 are updated).

### LS04-F04 | Minor | category 7 | STRUCTURAL: no
- Where: `edran-voss.md:152`.
- Quote: "The author-locked set is exactly elements 1, 2's value and meaning, 3(a) through 3(d), and 4(a) through 4(d)'s pending status"
- Wrong: element 4(d) is not pending; lines 141-143 record it ruled at zero.

### LS04-F05 | Minor | category 7 | STRUCTURAL: no
- Where: `_index.md:296` requirement; `doran-fell.md` and `edran-voss.md` (whole file).
- Quote: "Additional: Narrative Function (...) + Termination Plan (how and when this arc is expected to close, per Part 19 Rule 19.9.3.2)."
- Wrong: the index's Tier A lore requirement asks for a Termination Plan. Neither file has one, not even as OPEN-AUTHOR (AL-10). A Grep of the folder finds the words only in the index line, so the gap is folder-wide: dedupe with the `_index.md` instance.

### LS04-F06 | Info | category 7
- `doran-fell.md:911` and `edran-voss.md:932` read "Debts and limits: OPEN-AREA" under a block note (lines 903 / 924) saying every field reads "none recorded at story start". Lawful backfill token under `guardrail-ledger-schema-law.md`; the block note and the template were not updated to say so.

## Checks that passed
- AL-4: all fourteen sections present and in order in both files; the Deferred table is absent, which is lawful ("created by the first deferral"). Manual Kit, Innate Moves subsections present.
- AL-4 (Section 11): layer register counts add to 291; ASKED/DERIVED/N-A tallies (Doran 5/232/54, Voss 5/241/45) check; 12 Signatures each; spreads 11 and 10 Layers match the index rows.
- AL-5: index rows 45/46 and compliance rows 249/250 agree (tier, date 2026-12-13, spread, registration); `characters.csv` rows DRF and EDV agree; cross-ref files exist; `valia.md` Signet-seconds class entry, palace Collective Code block (registered 2026-10-06), MA.10/MA.13 and the Part 29 Area 16 rules cited exist. Voss Technology ceiling matches the kingdom-state file.
- AL-6: no forbidden realm term in either file.
- AL-8: Voss Ruler Level 1 Low, table figure 30, Grade 4 Silver Peak, CC Stratum 2, CS%/TS% reference ranges match Parts 3, 25 and 31.
- Clean-slate residue: every hit on the residue Grep is a rule, schema label or plan wording; Sections 10, 12, 14 empty to their headers; Section 13 at story start.

## Sampling note
- Part 29, 39 and A16 citations were spot-checked, not every one. The Part 39 dimension codes cited in §1 were read against §11 of the same file.

## FOR ANOTHER INSTANCE
- `ledger-people-society-faction/azure-sky-kingdom-state.md:420,425,427,473,512`: still say the full style is spoken at petitions, against its own A16.3.4 (line 542).
- `ledger-character-side/_index.md:296`: Tier A "Termination Plan" requirement with no Tier A file carrying one.

## Totals
Critical 0 · Major 1 · Minor 4 · Info 1
