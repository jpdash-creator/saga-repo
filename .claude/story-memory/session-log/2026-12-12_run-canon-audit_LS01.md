# /run-canon-audit 2026-12-12: instance LS01 log

- Instance: LS01
- Lane: ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only. The only file written is this log.
- File group (each read in full), under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`:
  - `_index.md` (195 KB, 490 lines, very long rows)
  - `gunnar-stavik.md`
  - `magnus-dalsen.md`
  - `max-pryce.md`
  - `wulfric-rask.md` (a 5-line file; a full file of the same name sits in `ledger-character-villain\`, read by LV01)
- Extra duty: own the side index. Check every row of `_index.md` against the 18 entity files in the folder both ways
  (the other 14 files are read by LS02 to LS08; for those, Grep each file's header and identity lines only). Check the Tier D and
  abbreviated rows against template 2.11. Templates: 2.1 Side Character and 2.11 Registry entry.

## Progress

(entries are added below as each file is finished)

Pre-read done: `guardrails/_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-ledger-schema-law.md`,
`guardrail-ledger-update-law.md`, `guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`; templates read from
`skills/ledger-schema-law/SKILL.md` (Area 1 lines 32-111; 2.1 lines 114-383; 2.11 lines 1120-1201; Area 4 lines 2220-2271;
Area 5 lines 2272-2299) and `skills/character-behavioral-synthesis-law/SKILL.md` lines 5801-6028 (Area 41, Sections 11 and 12).
Folder facts (Glob, 2026-12-12): `ledger-character-side/` holds `_index.md` plus 18 entity `.md` files: wulfric-rask (5 lines),
doran-fell, edran-voss, maren-cole, selene-marrow, yun-ashvale, bramwell-cog, isolde-farrow, brannic-ost, vaneth, tamsin-holt,
bastion-crowe, ossian-kade, corin-vale, gunnar-stavik, kellan-rothe, max-pryce, magnus-dalsen. Forbidden realm vocabulary (AL-6):
Grep of the whole folder for all ten terms, case-insensitive, returned 0 hits.

### File 1: gunnar-stavik.md

Checked: header (5 fields) and Sections 1 to 14 against template 2.1 (all present, in order; Section 3 Innate Moves REQUIRED
subsection present; Manual Kit line present; Section 11 blocks 11.1 to 11.7 incl. 11.3a and 11.4a; Section 12 with Drift Count,
Immutable Core, log table, Superseded table; Section 13 all `none recorded at story start`; Section 14 header, table, `none recorded`).
Section 11.1 tally re-added (19 ASKED + 47 DERIVED + 13 N-A + 212 OPEN-AREA = 291; the 36 Layer sums add to 291; 12 Signature rows
= 12 across 10 Layers as stated). Clean-slate residue Grep (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`,
`DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`): every hit read in context; all are rules,
schema labels (`L34-STATUS` catalog wording "established in another entity's ledger"), or plan references to Chapter Spec 1.1.1.009
(`(Ref: 1.1.1.009)` at line 9 is a spec cited as a plan, lawful). Section 12 row 0 is a lawful registration baseline (2026-10-22).
Section 13 and Section 9 are the story-start state (no wound, `not yet on the page`). Pointers verified to exist: Chapter Spec
`chapter-009-spec.md` (title "The Pass Holds"), `gale-kingdom-state.md`, `gale-kingdom-military.md`,
`northern-accord-expeditionary-wing.md` (the Wing file names Stavik, Commander post, `L19-CONFORM-01`/`L19-SEAM-03`, agrees),
`highgale.md`, `twinpost.md`, `windward-pass.md`, `aerie-palace.md`; Manual Ledger `characters.csv` line 24 `GNS` (Tier B, Gale,
Warrior L9 High, Wind:Whisper, SAB: agrees with Section 2/3) and two `GNS` rows in `character-kits.csv` (lines 50 and 51).
AL-6: no forbidden term.

Findings for this file:

- LS01-F01 | Minor | cat 7 | `ledger-character-side/gunnar-stavik.md:371` | "The confirmed Chapter Spec 1.1.1.009 names no code for him
  ("to be fixed by his Route 1 registration")" | The file says the Chapter Spec carries no code for him, and line 366 says the Behavioral
  Plan rows "say the codes are 'to be fixed by his Route 1 registration'". The spec on disk no longer says that: `chapter-009-spec.md`
  line 382 now reads "(filled from his registration)" and carries `B39-L25-TARGET-05`, line 608 and 934 carry `B39-L20-SEAL-08`;
  Grep of the spec for "to be fixed" returns no match. A stale provenance note about a spec; it steers nothing (the codes in the file
  govern). Also at: `gunnar-stavik.md:366`; `magnus-dalsen.md:337` and `:338` (same stale quote, "to be fixed by his Route 1
  registration (R2)"; `chapter-009-spec.md` lines 940 to 947 now carry his eight codes marked "filled from his registration");
  `max-pryce.md:324` and `:325` (the same pattern about Chapter Spec 1.1.1.004; see File 3). Root cause: three registrations
  were written before their Chapter Spec's Behavioral Plan was filled from them, and the "the spec still reads" notes were never
  retired. | STRUCTURAL: no
- LS01-F02 | Minor | cat 7 | `ledger-character-side/gunnar-stavik.md:203` | "**Tier Requirement (Part 39 Area 4.1):** Side Character Tier B"
  | Template 2.1 Section 11 header field is `**Tier Guide (Part 39 Area 4):**`. 10 of the 17 side entity files carry the label "Tier
  Requirement" (bastion-crowe, brannic-ost, corin-vale, doran-fell, edran-voss, gunnar-stavik, kellan-rothe, magnus-dalsen, max-pryce,
  vaneth) and 7 carry "Tier Guide" (bramwell-cog, isolde-farrow, maren-cole, ossian-kade, selene-marrow, tamsin-holt, yun-ashvale).
  Field renamed, the value is a guide-level restatement; harmless to output. Also at: the other nine files named above (counted by
  Grep `\*\*Tier Requirement` and `\*\*Tier Guide`). | STRUCTURAL: no

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\gunnar-stavik.md (526 lines)

### File 2: magnus-dalsen.md

Checked: header and Sections 1 to 14 against template 2.1 (all present, in order; Section 3 Innate Moves REQUIRED subsection and
Manual Kit line present; 11.1 to 11.7 with 11.3a and 11.4a; Section 12 with Drift Count, Immutable Core, row 0 baseline, the
"Deferred ... none; created by the first deferral" line, Superseded table header; Section 13 all `none recorded at story start`;
Section 14 header, `Reset note: none`, one entry). Section 11.1 tally re-added (21 ASKED + 8 DERIVED + 8 N-A + 254 OPEN-AREA = 291;
every Layer's listed items re-counted against the Layer sums, all agree); 11.2 STATUS / KNOWN / END given-counts (6 / 5 / 3) agree
with the 12-row table. Calendar facts in Section 14 entry 1 verified against `ledger-worlds-calendar/_index.md`: Sorvelle is month 5
with Phase Days 123 to 158, so Day 7 to Day 10 = PD 129 to 132 (correct; Aegon's birthday Sorvelle Day 10 = PD 132 agrees); Phase 1 =
Years 1247 to 1255 (agrees with Section 1 age-band note: age 56, elder band at 66 = Year 1257). Residue Grep: every hit read in
context; all are rules, plan references to Chapter Spec 1.1.1.009 / 1.1.2.001, schema labels, or Section 14 wording "not yet written".
Evolution Entry 1 (Section 14) is an author ruling of 2026-10-31 on a plan, dated, "not yet written": lawful baseline, kept by the
clean-slate "keep every author ruling" rule. Pointers verified: Manual Ledger `characters.csv` line 25 `MGD` (Tier B, Gale, Ruler L1
Low, Wind:Echo, GLV: agrees with Sections 2 and 3) and `character-kits.csv` lines 52 to 54 (three `MGD` rows, matching the three
manual IDs in Section 3); `gale-kingdom-military.md` and `gale-kingdom-state.md` hold Ruler Level 1 Low (Marshal) and Ruler Level 2
Mid (the king) as Section 2 and 11.3 say; `corin-vale.md` line 337 agrees with Magnus's "Address fact" (he says "Marshal" to Dalsen
and Dalsen says "Commander" to him); Chapter Spec `part-2/chapter-001-spec.md` plans the widened scope (R1) and names him as the
file says. AL-6: no forbidden term.

Findings for this file:

- LS01-F01 (continued): same stale spec quote at `magnus-dalsen.md:337` and `:338`; see F01 above.
- LS01-F03 | Minor | cat 7 | `ledger-character-side/magnus-dalsen.md:501` | "an italic note in Section 12 (Drift Count unchanged, no log row,
  nothing superseded) and a Section 10 row; the header date moved." | The 2026-10-31 changelog says it added a Section 10 row. Section
  10 (lines 197 to 200) is a header with no row, so the changelog points at a row that no longer exists (a pointer to a note that
  the scrub removed; the Section 12 note and the Section 14 entry it names do exist). Leftover provenance, steers nothing. The same
  changelog also quotes `Ref: 1.1.2.001; no Chapter written`, which is a lawful plan reference. | STRUCTURAL: no

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\magnus-dalsen.md (503 lines)

### File 3: max-pryce.md

Checked: header and Sections 1 to 14 against template 2.1 (all present, in order; Section 3 Innate Moves REQUIRED subsection and Manual
Kit line present; 11.1 to 11.7 with 11.3a and 11.4a; Section 12 with Drift Count, Immutable Core, row 0 baseline, empty Deferred table
with header, Superseded table header; Section 13 `none recorded at story start`; Section 14 header, `Reset note: none`, one entry).
Section 11.1 tally re-added (23 ASKED + 16 DERIVED + 15 N-A + 236 OPEN-AREA + 1 OPEN-AUTHOR = 291; every Layer's items re-counted
against the Layer sums: all 36 agree); 22 Signature rows = 22 as stated, spread 10 Layers as stated; 11.2 STATUS counts (7 x -03, 1 x
-02, 14 x -05) agree with the table. Residue Grep: every hit read in context; all are rules, plan references to Chapter Spec
1.1.1.004 / 1.1.1.007, schema labels, or "not yet on the page" wording; Section 14 entry 1 is an author ruling of 2026-10-20 "ruled
before drafting; not yet written": lawful. Pointers verified: `characters.csv` line 22 `MXP` (Tier B, Azure Sky, Senior L3 High,
Swords:Harmony, STS) and `character-kits.csv` lines 35 and 36 (two `MXP` rows, both Sapphire Ascent Academy, L-1, Adept, agree with
Section 3); `nine-halls.md` and `sapphire-ascent-foundation-yard.md` exist; Chapter Spec `chapter-004-spec.md` carries line 24 dates
"Ilovany, Day 8" (agrees with Section 1 "Year 1247, Ilovany, Day 8") and now names Max's codes at lines 574, 582 and 586.
AL-6: no forbidden term.

Findings for this file:

- LS01-F01 (continued): stale statements about Chapter Spec 1.1.1.004's Behavioral Plan at `max-pryce.md:324` ("names for him only
  `B39-L29-WAIT-05` ... and says his other Signatures are 'set at his Tier B registration'") and `:325` (flag 4: "still reads
  'the codes and wording are set at the registration and none is chosen here' ... the codes above are not yet named in the Spec").
  `chapter-004-spec.md` lines 574 (`B39-L10-PRAISE-02`), 582 (`B39-L26-WEAKER-05`) and 586 (`B39-L11-RECV-05`) name them, and its
  Audit and Settlement Notes at lines 814 and 896 say the "set at the registration" row "is replaced by the registered picks".
- LS01-F03 (continued): `max-pryce.md:487` ("the notes in the header, Sections 1, 9, 10, 11 and 12 written") and `:488` ("an italic
  note in Section 12 ... and a Section 10 row") point at a Section 10 note and row that are gone: Section 10 (lines 163 to 166) is a
  header with no row. Grep of the whole folder for a Section 10 row `| 1.x.x.xxx` returns no hit, so the scrub emptied Section 10
  everywhere and left the changelog sentences. Also at: `magnus-dalsen.md:501`.
- LS01-F04 | Info | cat 7 | `ledger-character-side/max-pryce.md:6` | "**Also On-Page:** Not yet established — to be defined in prose" |
  A header field that Template 2.1 does not define (Part 37 Area 2.3 line 417 defines `First On-Page Appearance` and `Also On-Page`
  for the Hero ledger only). Five side files carry it (edran-voss, kellan-rothe, max-pryce, tamsin-holt, yun-ashvale); the other 13
  entity files do not. Harmless: value is the story-start token. | STRUCTURAL: no

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\max-pryce.md (488 lines)

### File 4: wulfric-rask.md (side folder stub)

Read in full (5 lines). It is a pointer stub: "WULFRIC RASK — MOVED (pointer stub; no record is kept here)". It states that on 2026-10-18
the author mapped him a Tier B villain, that his one canonical file moved to `ledger-character-villain/wulfric-rask.md`, that the
stub "holds no value and no record", and that "it is to be deleted (`git rm ledger-character-side/wulfric-rask.md`)". Verdict is
below (after the index is read, because the index decides whether the character is side, villain or both).

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\wulfric-rask.md (5 lines)

### File 5: _index.md (the side index; 490 lines, CRLF line endings, read lines 1 to 491 in 17 chunks)

Structure read: header block (lines 1-9, Total Entries 128), Purpose and Tier Definitions (11-33), Tier A table (37-53, 9 rows),
Tier B table (57-67, 7 rows incl. the Wulfric pointer row), Annotations and the Drafting status / address table (69-135), Tier C
table (139-152, 10 rows incl. the Hadric Stoll pointer row) and its behavioral lines (154-180), Tier D registry (184-323: 104 rows
at lines 194-297, annotation paragraphs 299-323), Pending author confirmations (327-353, 19 rows), Part 39 registration section
and Registration Status Registry (357-418, 25 rows), Part 28 Area 17 Lore section and Lore Section Compliance Registry
(422-490). Tables checked by exact pipe-count Grep (the file is CRLF, so `\s*$`): Tier A 11 cells x 11 lines, Tier B 12 cells x 9,
Tier C 8 cells x 12, Tier D 10 cells x 106 (104 rows + header + separator), Pending/Lore-Tier-B 4 cells x 29, requirement table 6
cells x 5, Registration Registry 7 cells x 27, Lore Tier A 5 cells x 11, Lore Tier C 3 cells x 12 (11 + the stray Magnus address row,
F06): every row has the header's cell count, no broken or headerless table.

Both-ways check, rows to files: Tier A 9 rows -> 9 files; Tier B 6 counted rows -> 6 files (+ Wulfric pointer row -> villain
file); Tier C 9 counted rows -> 2 files (brannic-ost, vaneth) and 7 rows that are the whole record; Tier D 104 rows -> no files.
Files to rows: 17 entity files each have exactly one row (names, tiers, status Active, "Not yet established" first area all agree
with each file's title, Ledger Type, First Area Appearance, Section 9 tier and Survival Status, Grep of the 14 files outside my
group); the 18th file is the Wulfric stub (see verdict). Total Entries arithmetic re-added: Tier A 9 + Tier B 6 + Tier C 9 = 24;
+ Tier D 104 = 128 (7 pre-registered + 97 further = 104); the annotation row ranges (7 / 1 / 4 / 3 / 1 / 9 / 14 / 16 / 16 / 15 / 5 / 7
/ 6 = 104) match the table's line numbers. Registration Registry rows for Max Pryce, Gunnar Stavik and Magnus Dalsen re-checked
against each file's own tallies (23/16/15/236/1; 19/47/13/212/0; 21/8/8/254/0), Signature counts (22; 12; 12) and drift rows
(2/6 mapped; 0/6; 3/6): all agree. Address-table rows for Max, Gunnar and Magnus agree with Section 7 of each file.
Pointers verified to exist: `ledger-character-villain/wulfric-rask.md`; villain index entries for Wulfric Rask (line 41, 104, 137)
and Hadric Stoll (lines 63, 102, 135); `ledger-worlds-location/{gullrock,bellway,azure-sky-palace}`, `azure-sky-military.md` section
6.2b, Part 19 Rules 19.1.2.4 and 19.1.2.7, Part 38 Rule 38.2.2a.1, Part 39 Rules 39.4.3.1a / 39.45.1.4 / 39.42.4.1. Pointers INTO the
side folder from other ledgers (Grep, all story-memory ledger and spec files): every target file exists (no broken pointer).

Tier D and abbreviated rows against template 2.11 (Area 2.11 Tier D template, lines 1148-1152):
- Header is exactly the template's ten columns with the B/L marks. All 104 rows: Classification "Side Character — Tier D (Part 19)",
  Entity File "none — this entry is the entity's whole ledger record", Status Active, a date in Last Updated.
- Code cell (Part 39 Rule 39.3.5.2 grammar, tested by one strict regex over all 104 rows): 14 segments in order, ROLE token, band
  (YC-n or B39-L30-BAND-05..07), F1-F5, two PSM, 3 or more conduct codes, RLM, CC-S, AFN, SOUL, HEART, ideology (12-code list), IS-1,
  PIS-1/2, CPT; marks `[AI]` or `[ASKED]` on every Class A token; exactly one `[SIG]` per row (104 of 104; none on an anchor); strictly
  ascending Layer order with no repeated Layer (regex over every adjacent pair found no violation); no barred Layer (L14, L17-L20, L26,
  L31-L36); no barred partial option (L10 NAME-01..04, OATH-04/07/08; L25 MOVE/ESCAL/KILL/TARGET; L27 PIS3/5/7; L30 CROSS/RETAIN) and no `-99`
  option; every YC-1 or YC-2 row (19) carries 3 anchors and no other row carries any; AFN-NONE, SOUL-NONE, HEART-NONE and a single-letter
  ideology in all 104; realm and stratum agree (Mortal Tier 1 stages and UNAWAKENED -> CC-S1, Senior and above -> CC-S2) in all 104; the
  link rules (L24-PLACE and the like need a realm other than UNAWAKENED) hold. No Tier D row carries Section 11 or 12 material.
- One-Line Descriptor: 103 filled; Talan Yeo (line 209) blank, which the annotation at line 315 records as the author's ruling of 2026-10-07
  ("His one-line descriptor is blank, and the row stays as it is"), so it is lawful baseline and not scrub damage.
- Pair-Senior: "**Yes**" on 9 rows (the seven Ninth rows, Hasler, Ferris), blank elsewhere, as the annotations say.
- Current Condition: see LS01-F08.
- Tier C abbreviated rows: six standard columns + Role/Function + Current Condition (8 columns, as 2.11 and Area 2.1 Section 13 set out);
  behavioral lines beneath the table keyed to the Entity Name in the Part 39 Area 41.3 form; 9 counted persons + the Hadric Stoll pointer.
Clean-slate residue Grep on the index (all 14 patterns): 21 hits, all read in context: rules (Gate 1 / Gate 2 as obligations), schema
labels ("established in ledger, not yet in prose"), and plan references to Chapter Specs; none claims prose was written, except the
two provenance notes of LS01-F09. Forbidden realm vocabulary: 0 hits (folder-wide Grep).

Wulfric verdict (the question put to this instance). (a) Is the 5-line `ledger-character-side/wulfric-rask.md` a lawful pointer? It is
harmless but not a schema-prescribed artifact: Part 37 prescribes a pointer ROW in the old folder's `_index.md` (the index row at
line 64 is that pointer; for monsters the "Migrated to the Villain Ledger" table does the same), never a pointer file; the stub holds
no value and no record, so it does not breach "no duplication across ledgers"; its own text says it exists only because the writer
could not delete and "is to be deleted (`git rm`)". Verdict: a stray file, not a lawful pointer (LS01-F10, Minor); the clean-slate
rule "never delete a file" is why it was left. (b) Does the index treat him as side, villain or both? Villain only, consistently:
Classification "Villain — Tier B (Part 18); pointer row, not counted in this index" (line 64), Entity File "none here — the one canonical
file is `ledger-character-villain/wulfric-rask.md`", excluded from Total Entries and from the Tier B count of 6 (line 9), annotation at
line 79, address table line 126, Registration Registry line 396 ("Villain, Tier B (pointer row)"), voice paragraph line 410 ("not one
of the fourteen side characters"), Lore Registry line 473 ("Pointer row"). The villain index holds his entry and the villain file
is a Tier B Villain Ledger, so there is exactly one canonical record. No finding against the index for him beyond the stub.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\_index.md (490 lines)

## Findings on the index and cross-file (continued numbering)

- LS01-F05 | Minor | cat 7 | `ledger-character-side/_index.md:467-475` | "### Tier B" table of the Lore Section Compliance Registry lists
  Corin Vale, Bastion Crowe, Kellan Rothe, Wulfric Rask (pointer), Max Pryce, Gunnar Stavik | No row for Magnus Dalsen, a Tier B person with
  a full file and a row at line 67. He appears at lines 67, 129, 343, 399 and 416 but not here (Grep of "Magnus Dalsen" over the file).
  AL-5 and AL-10: a file with no row in this registry. Steers nothing. | STRUCTURAL: no
- LS01-F06 | Minor | cat 7 | `ledger-character-side/_index.md:129` | "| Magnus Dalsen | `magnus-dalsen.md` | complete: the block is written
  to the Area 16 structure" | Rows 110-128 of the address table are blockquote lines (`> | ...`); this row has no `> ` prefix, so it falls outside the
  quoted table (a broken row). Harmless to a reader of raw text. | STRUCTURAL: no
- LS01-F07 | Minor | cat 7 | `ledger-character-side/_index.md:361` | "Gate 1 runs **22** checks (Check #22, Plain Language and Narrative Impact)" |
  Stale count: canon v10.0 runs 24 Gate 1 checks (`guardrails/_index.md` line 86). Same sentence at `ledger-character-hero/_index.md:86` and
  `ledger-character-villain/_index.md:116` (not mine; also at). Descriptive only. | STRUCTURAL: no
- LS01-F08 | Minor | cat 7 | `ledger-character-side/_index.md:201` (first of many) | "none recorded at story start. Description: a stoop set by years at a low desk;" |
  Area 2.11 reserves the Current Condition (L) cell for the two-line state (body; mind, feeling, soul), rewritten by the Post-Write Update after
  every Area. 95 of the 104 Tier D rows (lines 201-297) and 7 of the 9 Tier C rows (143-145, 148, 150-152) put Baseline "Description:" or "Qi:" sentences
  (and in three rows an author ruling or a name note) in that cell, so a Living cell holds Baseline facts that an update could overwrite. Counted
  by Grep (`Description:` or `Qi:` in the last cell). Not a lost fact today. | STRUCTURAL: no
- LS01-F09 | Minor | cat 7 | `ledger-character-side/_index.md:73` | "The explicit future-recurrence commitment in Brannic's parting line is kept
  as a narrative hook and does not raise the tier." | Reports a line of written prose ("parting line"; "a single-scene ... liaison soldier" in the same
  sentence); no spec plans that line (Grep of the spec chain for "parting line" and "future-recurrence": no hit; Brannic is named in `part-1-spec.md`
  and `chapter-009-spec.md` only in cast lists, and as "off the page" after the Chapter 009 variance of 2026-10-22). Also at `_index.md:311` "Ruan Fenner and Orla were named in Garth Maddock's speech at
  drafting". Clean-slate rule: drop notes that report what a written page showed. The recurrence hook itself is a lawful descriptive fact. | STRUCTURAL: no
- LS01-F10 | Minor | cat 7 | `ledger-character-side/wulfric-rask.md:5` (and `_index.md:64`) | "it is to be deleted (`git rm ledger-character-side/wulfric-rask.md`)" |
  Stray 5-line pointer stub for a character the index files as villain only; the index row says "none here" while the file exists; Part 37 prescribes a
  pointer row, not a stub file. Left in place because `/clean-slate` never deletes a file. For the author: delete by `git rm`. | STRUCTURAL: no
- LS01-F11 | Minor | cat 7 | `ledger-character-side/_index.md:67` | "| 2026-10-23 |" in the Last Updated cell and a Status that does not mention
  the Evolution Entry | The Magnus Dalsen row is the only Tier B row of the three Route-1 people whose Status and Last Updated lag the file: `magnus-dalsen.md:7`
  reads "Ledger Version: v1.2 ... Evolution Entry 1 (2026-10-31)" and Section 14 holds that entry, while the row reads 2026-10-23 and omits it (the Max Pryce row at line 65
  does state its Evolution Entry 1). The file owns the fact (Area 5, one owner); the mirror is stale. Line 416 of the same index does record the entry. | STRUCTURAL: no

Information findings (no deduction):

- LS01-F12 | Info | cat 7 | `ledger-character-side/max-pryce.md:62` and `gunnar-stavik.md:63` | "No Named Move register row is written by this registration;
  the rows are made at the Gate 2 of the Area that first writes each move" | `ledger-named-moves/_index.md` already holds full rows listing these two files as
  users: lines 107, 110, 115, 116 (Max's four moves, dated 2026-10-18) and 132, 149, 150, 151 (four of Gunnar's eleven, dated 2026-10-23), each with First Area "Not yet
  established" and Status Active (that register's Purpose line says a move is recorded "even if no one does yet", so the rows are lawful). The two sentences read as if no
  row exists yet. Rule-level wording, not a false fact. | STRUCTURAL: no
- LS01-F13 | Info | cat 7 | `ledger-character-side/_index.md:188` | "When the table passes about 100 rows it moves to `ledger-character-side/_tier-d.md`" | The Tier D
  registry has 104 rows and the file is about 195 KB; `_tier-d.md` does not exist (folder Glob). Part 19 Rule 19.1.2.7 / Part 39 Rule 39.3.5.6 item 7 make the figure "a signal ... and
  nothing else". For the author. | STRUCTURAL: no
- LS01-F14 | Info | cat 7 | `ledger-character-side/_index.md:92` | "All fourteen side characters in this folder and the eight heroes (22 in all) carry a registered Part 29 speech register" |
  The folder holds 17 side entity files (+ the Wulfric stub); line 408 repeats "fourteen ... full cast of 22" but lines 410-416 add Wulfric, Max, Gunnar and Magnus as "not one of the fourteen".
  Line 92 carries no such qualifier, so the count is stale there. Steers nothing (all 17 do carry a register). | STRUCTURAL: no
- LS01-F15 | Info | cat 7 | `ledger-character-side/_index.md:299` | "Chapter Spec 1.1.1.009 names no Tier D person (Part 38 Rule 38.2.2a.1)" | `chapter-009-spec.md` line 1130
  (Settled, 2026-10-23) names Colm Ardley, Marden Sewell, Haldor Vinje, Sten Marrick and Finn Hallgren as Tier D. Rule 38.2.2a.1 allows a spec to name Tier D people ("records them as Tier D
  and carries no block"), so only the annotation's wording is stale. | STRUCTURAL: no

Observations that are not findings: (1) every Last Updated (L) cell of the 17 file-backed rows differs from the file header (all 2026-12-11, the clean-slate date); the file stands
(Area 5 "one owner"), and the headers moved only because of the scrub. (2) Gunnar's, Magnus's and Max's Section 12 tables carry a row 0 "Registration baseline established; no drift
executed", and Magnus's and Max's Section 14 hold one author-ruled Evolution Entry each, dated 2026-10-31 and 2026-10-20 and marked "not yet written": lawful baseline and kept
rulings under `/clean-slate` Keep rule 2. (3) `ledger-schema-law` template 2.1 and `guardrail-ledger-schema-law.md` still say "thirteen-section" while the template body and every side
file carry Section 14 (Evolution Entries): wording drift in the schema text, filed under FOR ANOTHER INSTANCE below.

## FOR ANOTHER INSTANCE

- LP (spec instances): `phase-section-part-chapter-area-specs/phase-1/section-1/part-2/part-2-spec.md:353` (Open: "The widened Voice Register scope of `magnus-dalsen` ...
  needs its ledger entry (an Evolution Entry ...) before Chapter 001 is drafted") and `:398` ("the widening of the Voice Register of Magnus Dalsen ... stay owed") read as unmet,
  while `magnus-dalsen.md` Section 14 holds Evolution Entry 1 (ruled 2026-10-31). Spec Open notes are the spec lane's to close.
- SK or CG instance (schema text): `skills/ledger-schema-law/SKILL.md:120` ("Area 2.1 carries thirteen sections") and `guardrails/ledger/guardrail-ledger-schema-law.md` ("Character
  ledgers are thirteen-section") against the template body, which ends at Section 14 — Evolution Entries (SKILL.md line 370) and which every side file carries. Info.
- LV01: `ledger-character-villain/wulfric-rask.md` lines 9, 562, 564 point at `ledger-character-side/wulfric-rask.md` (the stub); if the stub is deleted these pointers need a line each.
- LS02 to LS08 (the other 14 side files): the same "Tier Requirement" label (F02) and, for edran-voss, kellan-rothe, tamsin-holt and yun-ashvale, the extra "Also On-Page" header
  field (F04) are in their files; the Brannic and Vaneth files repeat the "explicit future-recurrence commitment" hook (brannic-ost.md:369-370, vaneth.md:475-476) that F09 reads at the
  index.

## Clean-slate Verify list for this group (the four patterns `/clean-slate` names, plus the protocol's others)

- `(Ref: 1.1.` hits: `gunnar-stavik.md:9` (1.1.1.009), `magnus-dalsen.md:9` (1.1.1.009) and `:501` (1.1.2.001), `max-pryce.md:10` (1.1.1.004). Each cites a
  confirmed spec as the plan ("made before any prose shows him ... Chapter Spec ... (Ref: ...)"), which `/clean-slate` Keep rule 3 lets stand; none cites written text.
- `as-built`, `rollback` / `rolled back`, `Last Sync`, `WRITTEN`, `DRAFTED`, `COMPLETED`: 0 hits in the five files.
- `Gate 2` / `Gate 1`: rule text only ("the Gate 2 of the Chapter that first writes him", "Check #21 is expected at the Gate 1 that first shows him"); the same in the index
  (lines 9, 19, 81, 83, 166, 174, 186, 309, 345, 361).
- `established in`: only the Part 39 L34-STATUS catalog wording ("established in another entity's ledger", "established in the ledger and not yet in an Area").
- `the page` / `on page` / `Area block`: rules ("shown by speech ... on the page"), plan references to Area blocks of Chapter Specs 1.1.1.004 and 1.1.1.009, and "not yet on the page".

## NOT READ

None. All five files of the group were read from first to last line.

## COUNTS

Critical 0 · Major 0 · Minor 10 (F01, F02, F03, F05, F06, F07, F08, F09, F10, F11) · Info 5 (F04, F12, F13, F14, F15).
Severity note: F08 and F05 touch schema (ledger schema drift can be Major); both were taken at the lower severity because no fact is lost, nothing steers a draft, and each
fix is a data edit.
