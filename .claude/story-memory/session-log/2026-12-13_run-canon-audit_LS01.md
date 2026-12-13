# /run-canon-audit 2026-12-13 (second run): instance LS01 log

- Instance: LS01
- Lane: ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only. The only file written is this log.
- File group (each read in full), under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`:
  - `_index.md`
  - `_tier-d.md` (new since the first run; assigned to LS01 by the second-run protocol)
  - `gunnar-stavik.md`
  - `magnus-dalsen.md`
  - `max-pryce.md`
  - `wulfric-rask.md`: NO LONGER EXISTS in this folder (Glob: 19 files, none of that name). The record is
    `ledger-character-villain\wulfric-rask.md`; `_index.md` holds a pointer row that says so. Nothing to read; not a finding.
- Extra duty: side index checked against the 17 entity files both ways (other instances' files by header and identity
  lines only). Tier D rows checked against template 2.11.

## Read record

- READ IN FULL: `ledger-character-side\_index.md` (354 lines)
- READ IN FULL: `ledger-character-side\_tier-d.md` (144 lines)
- READ IN FULL: `ledger-character-side\gunnar-stavik.md` (530 lines)
- READ IN FULL: `ledger-character-side\magnus-dalsen.md` (507 lines)
- READ IN FULL: `ledger-character-side\max-pryce.md` (491 lines)

## Checks that passed (summary)

- AL-5: all 17 entity files have a registry row; tier, status, date, realm and level, Signature counts and Layer counts in
  the index agree with the files (Grep of identity lines).
- Tier counts 9 + 6 + 9 + 104 = 128 agree with the rows. `_tier-d.md` holds 104 rows of 10 cells each; the ordinal
  annotations (rows 1 to 104) match the row order.
- Gunnar, Magnus, Max: fourteen sections present; 291-dimension tallies, age bands, L34 distributions, Manual Ledger
  `char_id`s (GNS, MGD, MXP) and kit move names match.
- AL-6: no forbidden realm term in the five files. Clean-slate: no line in the five files records written prose.

## Findings

### LS01-F01 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/max-pryce.md:53`
Evidence: "**Nothing further is inferred from them:** no affinity type, soul, technology, CA/TA or CS%/TS% figure is estimated" and "Only the realm and the affinity level are supplied."
Wrong: stale note. Line 46 of the same section supplies the affinity type, "Swords (affinity), code SWD (author ruling, 2026-10-18)".

### LS01-F02 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/max-pryce.md:67`
Evidence: "**Latent: known and never shown** ... The Chapter Spec shows the Intermediate-type ***Quillon Barrier*** only with the Basic-type moves of its own manual"
Wrong: two errors in one bullet. At Senior (access group AG2) an Intermediate move is Usable, not Latent (Part 42 Rule
42.3.2.2 matrix); no move of his kit is Latent. The "only with Basic-type moves and a step move beside it" pairing is the
move-ordering rule that Canon Amendment 2026-10-19 removed (`guardrails/_index.md`, Situational combat). Minor, not Major:
the confirmed spec plans the move as executed, so a drafter following the spec still shows it.

### LS01-F03 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/_index.md:154`
Evidence: "no age band, stratum, realm, F-register or one-line appearance is recorded for any of them" then "The realm of each of the three is recorded".
Wrong: the paragraph contradicts itself; the rows at lines 143 to 145 record a realm for all three and a "Description" for Halric Mear.

### LS01-F04 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/_index.md:166`
Evidence: "The Skysworn patrol's code is being registered on its own entry by a separate pre-draft pass"
Wrong: stale. It is registered (`ledger-people-society-faction/azure-sky-military.md:787`, note of 2026-10-08).

### LS01-F05 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/_index.md:194` (Pending author confirmations table)
Evidence: "Ledger items marked \"flagged for author confirmation\" that the author has not yet ruled." The table has no Yun Ashvale row.
Wrong: `yun-ashvale.md` still carries unruled flags (line 26 voice category paragraph; line 81 placement; lines 771/819
off-register allowance; line 811 contradiction pair CP-2). Only the immutable (line 38) and menu item 4 (line 62) are
closed. Every other Tier A file with flags has a row; `/status` lists this table, so these items are not surfaced.

### LS01-F06 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/_index.md:296`
Evidence: "+ Termination Plan (how and when this arc is expected to close, per Part 19 Rule 19.9.3.2)."
Wrong: the index states a Tier A required field that Rule 19.9.3.2, the Part 19 profile Section 8 and Part 37 Area 2.1 do
not define, and none of the nine Tier A files carries (Grep "Termination": the only hit in the folder is this line).

### LS01-F07 | Minor | category 7 | STRUCTURAL: no
`ledger-character-side/magnus-dalsen.md:310`
Evidence: "**Twelve lines carry `[SIGNATURE]`**, on eleven dimensions (`L15-ORDER` and `L15-RECV` are two dimensions"
Wrong: the twelve Signatures sit on twelve distinct dimensions; "eleven" is wrong.

## FOR ANOTHER INSTANCE

- Chapter Spec 1.1.1.004, `chapter-004-spec.md:514`: same "shown only with the Basic-type moves" pairing condition as
  LS01-F02, for Quillon Barrier and for Viselike Pommel (LP).
- Tier D persons still cross-referred to `ledger-character-side/_index.md` although their rows moved to `_tier-d.md`
  (resolves only via the index pointer): `ledger-worlds-location/aerie-palace.md:49`, `aerie-plateau.md:49`,
  `bluecleft-mine.md:50` and `:75` (guard levels "held in" the index), `whistledeep-mine.md:50`;
  `ledger-people-society-faction/gale-kingdom-state.md:43`.
- Skills still placing Tier D rows in `_index.md`: `cultivation-battle-plausibility-law/SKILL.md:177`,
  `spec-story-specification-law/SKILL.md:323`.

## Totals

Critical 0 · Major 0 · Minor 7 · Info 0. Files read in full 5 of 5 existing files of the group. NOT READ: none.
