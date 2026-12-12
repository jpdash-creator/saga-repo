# /run-canon-audit 2026-12-12: instance LV01 log

- **Instance:** LV01
- **Lane:** ALCA Mode B, ledger-facing (section D of the run protocol)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-12
- **Mode:** read-only. This file is the only file written.
- **File group (each read in full, under `E:\Code\saga-repo\.claude\story-memory\`):**
  - `ledger-character-villain\`: `_index.md`, `osgar-brack.md`, `the-man.md`, `the-veiled-party.md`, `wulfric-rask.md`
  - `ledger-character-monster\`: `_index.md`, `bone-fox-kind.md`, `crag-buck-kind.md`, `gloam-wolf-kind.md`, `hart-bear-kind.md`, `hook-wing-kind.md`, `wood-raven-kind.md`
- **Templates:** 2.2 Villain with 2.1 Side Character, 2.11 Registry entry, 3.10 Monster (`skills/ledger-schema-law/SKILL.md`)
- **Cross-check:** `ledger-character-side\wulfric-rask.md` (5-line file, instance LS01 reads it): consistency of the pair, from the villain side.
- **Protocol amendment received mid-run (orchestrating command):** for remaining files under about 30 KB, several are read in one message and the log is written once per batch (one `READ IN FULL:` line per file, findings together). Applied to the monster folder (batch 3). Every file was still read in full.

## Read-set record (guardrails, schema, references)

Read in full: `guardrails/_index.md`; `guardrails/audit/guardrail-canon-scorecard.md`; `guardrails/audit/guardrail-alca.md`; `guardrails/ledger/guardrail-ledger-schema-law.md`; `guardrails/ledger/guardrail-ledger-update-law.md`; `guardrails/authority/guardrail-prohibited-creative-acts.md`; `commands/clean-slate.md`; `temp/run-canon-audit-protocol.md`.
Schema read from `skills/ledger-schema-law/SKILL.md`: lines 1-113 (header, Area 1 thresholds), 114-405 (2.1 Side Character, 2.2 Villain), 1120-1201 (2.11 Registry entry), 1850-2071 (3.10 Monster), 2220-2299 (Area 4 folder registry, Area 5 field classification).
Law read: `skills/character-villain-law/SKILL.md` lines 280-430 (Area 6, 6.3, Rules 18.6.3.1 to 18.6.3.6); `skills/character-behavioral-synthesis-law/SKILL.md` lines 157-250 (3.5, the Tier D compact code, Rules 39.3.5.1 to 39.3.5.7); `skills/narration-novel-macro-story-law/SKILL.md` lines 330-345 (Law P30-L9 and the Canon Amendment 2026-10-19 exception).
Verification reads and Greps (targeted, never an audit of another group): see the per-file notes.

## FINAL FINDINGS (0 Critical, 0 Major, 8 Minor, 7 Info)

Each line was re-opened by Grep with its line number at the end of the run.

### LV01-F01 | Minor | cat 7 | `ledger-character-villain/osgar-brack.md:22` | STRUCTURAL: no
- Quote: "**It has no ledger file yet;** its kingdom-state and location entries are made at the Gate 2 that first writes the name"
- Wrong: contradicted by disk. `ledger-worlds-kingdom-state/brackenhold.md` exists (v1.3, "Last Updated 2026-12-11", Threshold L-2 met; its Section 1 names King Osgar Brack and points back at this file), and `ledger-worlds-location/_index.md:95` has a Brackenhold row that points at it (line 8 of that index says so too). `wulfric-rask.md:22` and `:27` already point at the kingdom-state file, so two files of this group disagree about one file. The sentence would send a Gate 2 writer to make an entry that exists (duplicate-file risk, "No Duplication Across Ledgers"). Severity: between Minor and Major; Minor because the Pre-Write Ledger Check reads the folder first and the sentence is an identity note, not a state field.

### LV01-F02 | Minor | cat 7 | `ledger-character-villain/the-veiled-party.md:9` | STRUCTURAL: no
- Quote: "'Plan' in this file means Chapter Spec 1.1.1.006 DRAFT v0.9, a plan and not canon (Part 38 Rule 1.3.2)."
- Wrong: the registry row `phase-section-part-chapter-area-specs/_index.md:108` reads `chapter-006-spec.md | 1.1.1.006 | CONFIRMED | v1.0 | 2026-12-11` and the spec's own header (line 4 to 5) reads `CONFIRMED`, `v1.0`, confirmed 2026-10-20. The ledger still calls it a DRAFT. One root cause.
- Also at: `the-veiled-party.md:206` ("Chapter Spec 1.1.1.006 DRAFT v0.9; PLANNED, not established"); and in all six Kind files of `ledger-character-monster/` at line 10 ("from the Chapter 006 spec DRAFT section 5.0b (a proposal, not canon)") and line 59 ("`[DRAFT-SOURCED]` = the spec DRAFT section 5.0b"): `bone-fox-kind.md`, `crag-buck-kind.md`, `gloam-wolf-kind.md`, `hart-bear-kind.md`, `hook-wing-kind.md`, `wood-raven-kind.md`. Section 5.0b itself exists in the confirmed spec (lines 121, 149, 205 and others), so only the status words are stale. Minor: the meaning "a plan, not canon" is unaffected.

### LV01-F03 | Minor | cat 7 | `ledger-character-villain/the-man.md:9` | STRUCTURAL: no
- Quote: "The registration digest (`.claude/temp/registration-digest-the-man.md`) was accepted on 2026-10-20"
- Wrong: the pointed file does not exist (Read of the exact path: "File does not exist"). A pointer to a working note that is gone. Minor: provenance only.
- Also at: `the-man.md:454` (Changelog, same path); `the-veiled-party.md:9` (`.claude/temp/registration-digest-the-veiled-party.md`, also "File does not exist"). `wulfric-rask.md` names "the digest of 2026-10-18" with no path, so it is not a hit.

### LV01-F04 | Minor | cat 7 | `ledger-character-villain/_index.md:116` | STRUCTURAL: no
- Quote: "Gate 1 runs **22** checks (Check #22, Plain Language and Narrative Impact)."
- Wrong: canon runs 24 Gate 1 checks (`guardrails/_index.md:86`; `guardrail-audit-gate-law.md` lines 23, 65, 85, 119, 247). Stale count in the Audit Hook line (AL-3). Minor, not Major: it describes an audit hook and the gate law, not this line, tells an agent how many checks to run.
- Same sentence outside my group: see FOR ANOTHER INSTANCE.

### LV01-F05 | Minor | cat 7 | `ledger-character-monster/_index.md:106` | STRUCTURAL: no
- Quote (106): "No name, no stage number and no entry is placed here until the author opens the class." Quote (110, the row of that same table): "Veinmane (ledger epithet only, `[ASKED]` author's choice 2026-10-19; never on the page" with the stages "Ruler Level 2 Mid (after); Champion Level 9 Peak (before)".
- Wrong: the table's own note says no name and no stage number is placed, and the row beneath it holds an epithet and two stages. The row is the one lawful exception of Law P30-L9 (Canon Amendment 2026-10-19; checked against `narration-novel-macro-story-law` lines 330-345: lion-kind beast, Skyvein forest, Champion Level 9 Peak to Ruler Level 2 Mid, named Xiantian artifact, the unnamed man's single mention) and the first sentence of the note carves it out ("save the one artifact-made exception recorded in the row below"), but the last sentence does not. Line 22 repeats the same pattern ("holds no awakened monster: no names, no numbers, no entries of that class. It holds one Reserved fact only"). The Chapter Spec 1.1.1.006 (line 79) records the epithet Veinmane as ledger text, so the row is on disk and authorised. Minor: a leftover sentence from before the row was written; the safeguard (no awakened monster) is intact. Part 30's own text calls the table "(empty)": see FOR ANOTHER INSTANCE.

### LV01-F06 | Minor | cat 7 | `ledger-character-monster/_index.md:147` | STRUCTURAL: no
- Quote: "*No entries yet. Schema applies to every Kind file and every Tier A and Tier B file from creation.*"
- Wrong: six Kind files exist (created 2026-10-19), so "No entries yet" is stale for the Lore Section Compliance Registry (AL-10), while the villain index lists a row per file (four rows). Each Kind file does meet the Kind Depth Test of line 138 in fact (what it is, where it lives, what it does with people, what it fears, what its body yields: Sections 1, 4, 8), so the gap is the missing certification rows, not missing lore. Minor.

### LV01-F07 | Minor | cat 7 | `ledger-character-villain/_index.md:67` | STRUCTURAL: no
- Quote: "the Vanguard's own entry, being registered by a separate pass, is the cross-reference to read" (and, same line: "being registered on its own entry by a separate pre-draft pass").
- Wrong: `ledger-people-society-faction/redhaft-vanguard.md:85` reads "Code Status: Registered 2026-10-08" (and the NO MARK provision "Registered 2026-10-22"). The Hadric Stoll behavioral line still describes the registration as in progress. Stale status; the pointer itself still works. Minor.

### LV01-F08 | Minor | cat 7 | `ledger-character-villain/the-man.md:18` | STRUCTURAL: no
- Quote: "Check #17(a) WAIVER (Part 28 Area 20; Part 44 Check #17)"
- Wrong: Part 44 (`cultivation-battle-plausibility-law`) holds no Check #17 (Grep: 0 hits; its check is #23). Check #17, Entity Naming, is owned by Part 28 Area 20 (`guardrail-entity-naming-law.md`), which the same parenthesis already cites. The string "Part 44 Check #17" appears nowhere else under `.claude`. A wrong cross-Part citation (AL-2). Minor: the correct citation sits beside it.

### Information items (no deduction)
- **LV01-I01.** Section 12 of `osgar-brack.md` (line 224), `the-man.md` (line 401), `the-veiled-party.md` (line 458) and `wulfric-rask.md` (line 500) each hold a row `0` ("Registration baseline established; no drift executed"). It is a baseline marker, not a drift entry; the Part 37 template shows an empty table. The Veiled Party and Wulfric files explain it ("row 0 stays the baseline"); `the-man.md:403` says "no row is added to the log table above" while row 0 stands above it, which is the same meaning in different words. Lawful baseline under the clean-slate rule.
- **LV01-I02.** `wulfric-rask.md:28` still paraphrases the older NO MARK wording ("plain clothes, no colour, nothing on him that names a kingdom"). The code now reads (`redhaft-vanguard.md:90`, author ruling of 2026-10-22): nothing on the outside shows a colour, and a plain red band is worn under the outer clothes. The outside view agrees; the band is not in the Physical Description (it is in `wulfric-rask.md:454`).
- **LV01-I03.** Behaviour Note cell, `ledger-character-monster/_index.md` lines 66 to 71. The rule (line 41 and Part 37 Area 2.11) says the cell holds the six-trait line for a Tier C Kind and `see the Kind file` for any Kind that has a file. All six Kinds are Tier C and have a file, so both clauses apply; the rows hold the six-trait line. All six lines were compared with their Kind files and agree word for word, so nothing drifts. STRUCTURAL: yes (the overlap is in the Part 37 text).
- **LV01-I04.** The tag `[DRAFT-SOURCED]` is used in all six Kind files and is defined only in each file's Status line (line 6); it is not in the Marker Legend of the monster index (line 53 to 58) or in Part 37 Area 5. No confusion results.
- **LV01-I05.** The six Kind files give Section 13 as a two-line "Kind level" statement and omit the six state fields and the wounds table of the Part 37 Area 3.10 template, and omit the italic B/L footers. A Kind has no current state of its own; the Individual does. All six read alike.
- **LV01-I06.** `osgar-brack.md` follows the Part 18 Area 6.2 field lists in Sections 3, 6, 7 and 8 and lacks fields the Part 37 Area 2.1 template lists: Section 3 `Known Weapon Systems`, `Effective Combat Range`; Section 6 `CSS Debt Summary`, `Accumulated Consequence Weight`, `Resolved Consequence Events`, `Pending Consequence Cascades`; Section 7 `Allies`, `Antagonists`; Section 8 `Named Weapons`, `Named Vehicles`, `Debts and Obligations (money)`. The other three villain files carry both sets. Lawful until the file is next touched at Gate 2 (Part 37 Area 5, "A field the template gains"), and the file is a "lighter file" by the author's ruling of 2026-10-08.
- **LV01-I07.** The pair `ledger-character-side/wulfric-rask.md` and `ledger-character-villain/wulfric-rask.md` is consistent from the villain side (verdict below).

## Per-file notes

### BATCH 1: villain folder, four files

#### `ledger-character-villain/_index.md`
- Template check (Part 37 Area 2.11 "Villain registries"; Part 18 Area 6.3, Rules 18.6.3.1 to 18.6.3.6): PASS. The tier tables are all present with the schema's columns: Tier A and B and "Tier not yet mapped" carry the six standard columns plus CS% and TS%; Tier C carries Role/Function (B), Serves (L), Current Condition (L); Tier D carries One-Line Descriptor (B), Code (B), Serves (L), Current Condition (L); "Moved from the Monster Ledger" is present with its header and no rows (no sentient monster has moved, which agrees with Rule 18.6.3.6 and Law P30-L9). Classification cells use the three lawful forms.
- Tier mapping (Rule 18.6.3.3): Wulfric Rask (Tier B, 2026-10-18), the man (Tier B, 2026-10-19, relayed) and The Veiled Party (Tier A) are each stated as the author's mapping; Chapter Spec 1.1.1.006 records the Tier A and Tier B rulings on disk (lines 8, 83, 84, 751, 850). Osgar Brack stays UNMAPPED. No agent named a tier.
- Counts: Total Entries 10 = Tier A 1 + Tier B 2 + unmapped 1 + Tier C 1 + Tier D 5; table rows 3 + 1 + 1 + 5; "Five rows so far" = 5; "Four files so far" = 4. PASS.
- Tier D codes (the five side villains) validated against Part 39 Rules 39.3.5.2 to 39.3.5.5 (V1 to V4, V6, V7): 17 tokens each; ROLE-HALBERDIER; band `B39-L30-BAND-05/06` or `YC-3`; `F3`; two different PSM; three conduct codes in strictly ascending Layer order (L01/L08/L29, L03/L08/L29, L03/L08/L10, L01/L08/L10, L08/L11/L15), one per Layer, exactly one `[SIG]`; Class A tokens each marked `[AI]`; ideology codes valid (OMI, LBI, PCI); `IS-1`; `PIS-1/2`; `CPT-OPEN`. All fourteen conduct option ids exist in the Part 39 catalog (lines 437 to 5068). PASS. None of the five has a row in `ledger-character-side/_index.md` (one entity, one record); the faction file lists them as members.
- Rows to files (AL-5): the four files exist; no file without a row. Pointer rows promised exist in `ledger-character-side/_index.md` (Hadric Stoll line 149, Wulfric Rask line 64). `WLR` exists at `ledger-manuals/characters.csv:23` and `character-kits.csv:37`; the man, the Veiled Party and Osgar Brack have no `characters.csv` row, as the index says. `/character-behavior` exists in `commands/`. Part 40 Area 12 and Rule 40.12.3.1 exist.
- Part 39 registry figures: Wulfric 21 + 52 + 19 = 92 and 92 + 198 + 1 = 291 (re-computed from his file); the man 17 + 29 + 7 = 53 and 53 + 235 + 3 = 291 (re-computed from his file). PASS.
- AL-6: no hit (all ten forbidden terms, and "Nascent"). Clean-slate residue: every `Gate 1`, `Gate 2` and "established in ledger, not yet in prose" hit is a rule, a schema label or a plan reference; First Area Appearance cells read "Not yet established"; Current Condition cells read `none recorded at story start`; the drift and event tables hold no written-history row. No finding from residue.
- FINDINGS: LV01-F04 (line 116), LV01-F07 (line 67).
READ IN FULL: story-memory/ledger-character-villain/_index.md (179 lines)

#### `ledger-character-villain/osgar-brack.md`
- Template check (Part 37 Area 2.2 on the 2.1 skeleton): header block PASS; Sections 1 to 14 present in order; Section 9 carries the villain fields (`Villain Depth Tier` UNMAPPED, correct under Rule 18.6.3.3; `Last On-Page Pressure`; `Merged or Per-Wing Phases`); Section 3 carries the REQUIRED `Innate Moves` subsection and the `Manual Kit` pointer; Section 11 has 11.1 to 11.7 with 11.3a and 11.4a; Section 12 has Drift Count, Immutable Core, the table, the superseded table; Section 13 has the six state lines, the wounds table, `Last changed`; Section 14 has the reset note, the table and the closing note. The "lighter file" status is the author's ruling of 2026-10-08 and is stated. Figures agree with the index row.
- AL-6: no hit. AL-8: human; no monster filed as a villain; no sentient monster. Residue: none (`Gate 2` at lines 22 and 265 is rule text; the changelog records ledger edits and an author ruling only). The date "Year 1246, Ulenor, Day 8" at line 34 is the planned flashback of Chapter Spec 1.1.1.003 (Phase Day -19), consistent with the calendar ledger (Phase Day 0 is 1246.12.27).
- FINDING LV01-F01 (line 22). Info LV01-I01 (row 0, line 224), LV01-I06 (Part 18 field lists, fields of Part 37 Area 2.1 lacking).
READ IN FULL: story-memory/ledger-character-villain/osgar-brack.md (270 lines)

#### `ledger-character-villain/the-man.md`
- Template check: header block PASS; Sections 1 to 14 in order; Section 11 has 11.1 to 11.7 including 11.3a and 11.4a; Section 12 has Drift Count, Immutable Core, the table (row 0), a "Deferred: none" note, the superseded table; Sections 13 and 14 are in story-start form. Section 9 villain fields present (Tier B, mapped by the author 2026-10-19, stated as relayed).
- Arithmetic: the 36 Layer lines of 11.1 give 291 (per-Layer totals 12, 8, 9, 7, 7, 10, 9, 8, 8, 11, 7, 8, 11, 6, 9, 8, 8, 7, 9, 8, 7, 8, 11, 11, 16, 7, 10, 9, 7, 6, 7, 5, 5, 4, 3, 5); open 238 = 235 + 3; addressed 53 = 17 + 29 + 7 over 20 Layers; the Layer-by-Layer tally of the file sums to 53. PASS.
- Cross-references (Glob, Read, Grep): `the-veiled-party.md`, `ledger-worlds-location/third-kingdom-castle.md`, `ledger-character-side/max-pryce.md` exist; the *Grayseed* row at `ledger-energy-relics-artifacts/_index.md:45` agrees (giver the Veiled Party, holder "the man", Tier 2 Xiantian, one lion-kind beast of the Skyvein Forest to Ruler Level 2 Mid and sentient, Reserved row of the monster ledger); the villain-side technology exception cited as "Canon Amendment of 2026-10-19" exists in Part 8 (`technology-scale-law` line 848) and Part 30; Part 3 Rule 1.7.3 and the "Level 9 Peak" forms exist.
- AL-6: no hit. AL-8: human; the sentient-monster fact he touches is held by the monster ledger's Reserved row (batch 3). Residue: the hits are rule references and plan statements ("Every Chapter 006 fact in this file is PLANNED, not established").
- FINDINGS: LV01-F03 (lines 9 and 454), LV01-F08 (line 18). Info LV01-I01 (row 0, line 401; the note at line 403 says "no row is added").
READ IN FULL: story-memory/ledger-character-villain/the-man.md (454 lines)

#### `ledger-character-villain/the-veiled-party.md`
- Template check: header block PASS; Sections 1 to 14 in order; Section 11 has 11.1 to 11.7 with the full 12-slot 11.2 table (slots 2 to 6 and 10 to 12 `OPEN-AUTHOR`, held for the interview owed before the second acting appearance, Rule 39.4.3.4); Section 12 has Drift Count, Immutable Core, the table (row 0), the Deferred table (header only), the superseded table; Sections 13 and 14 in story-start form; Section 9 villain fields present (Tier A, the author's, `[ASKED]`).
- Arithmetic: Layer sums equal 291; addressed 63 = 4+2+2+5+2+1+7+7+8+9+3+6+4+3 over 14 Layers = 5 + 46 + 12; open 228 = 176 (22 Layers with no line, summed) + 52 held proposals (8+6+7+5+7+7+1+4+1+5+1). PASS.
- Cross-references: the man and *Grayseed* agree with the man's file and the relics row. AL-6: no hit. AL-8: Species is `OPEN-AUTHOR` and the file says a sentient-beast answer "would need a Canon Amendment" (P30-L9); filed as a villain; no monster. Residue: none (plan references only).
- FINDINGS: LV01-F02 (lines 9 and 206), LV01-F03 (line 9, also at). Process note at line 512 names the session log; no finding. Info LV01-I01 (row 0, line 458).
READ IN FULL: story-memory/ledger-character-villain/the-veiled-party.md (512 lines)

### BATCH 2: villain folder, `wulfric-rask.md` (read in three chunks, 1-190, 191-380, 381-564)

#### `ledger-character-villain/wulfric-rask.md`
- Template check (Part 37 Area 2.2): header block PASS (Ledger Version v2.1); Sections 1 to 14 in order; Section 9 carries the villain fields; Section 3 carries `Innate Moves` and `Manual Kit`; Section 11 has 11.1 to 11.7 including 11.3a and 11.4a, twelve Signature rows in 11.2 and six drift rows in 11.6 (3 mapped, 3 `[N-A]`); Section 12 has Drift Count, Immutable Core, the table (row 0), notes, the Deferred table (header only), the superseded table; Section 13 `none recorded at story start`; Section 14 `none recorded`. PASS.
- Arithmetic (re-computed): addressed by Layer sums to 92 over 24 Layers (21 `[ASKED]` = 12 Signatures + KILL + BAND + IMMUTABLE + four L34 lines + CONTRA + COST; 19 `[N-A]` = 7 + 5 + 4 + 3; 52 `[DERIVED]`); open by Layer sums to 199 (198 `OPEN-AREA` + 1 `OPEN-AUTHOR`); every Layer's addressed plus open equals its total, and the totals sum to 291. Agrees with the index row and the registry row. PASS.
- Cross-references verified: `brackenhold.md` exists (so `osgar-brack.md:22` is the stray: F01); `redhaft-vanguard.md` exists and agrees with the dated provisions stated here (code Registered 2026-10-08; NO SOLDIER'S BLOOD removed 2026-10-18; NO MARK replaced 2026-10-22); `ledger-named-moves/_index.md` has rows for ***Subjugating Hookback*** (line 92) and ***Axefall Decree*** (line 93), two words each (Move-Naming Law), bold-italic; `ledger-manuals/manuals/signature/HAL.csv:14` holds `MAN-SIG-HAL-013` and `moves/signature/HAL.csv` lines 137 and 143 hold the two names; `characters.csv:23` and `character-kits.csv:37` (`WLR`) agree with Sections 2 and 3; the catalog code `B39-L34-STATUS-02` and its wording exist (Part 39 line 5634); Part 4 Rule 1.7.5 and `B39-L30-BAND-05` exist; Phase 1 is Years 1247 to 1255 in the calendar ledger (drift row 5).
- AL-6: no hit. AL-8: human, Tier B villain by the author's mapping.
- Residue: no `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `rollback`, `as-built` hit. The hits at lines 373 to 383 ("established in another entity's ledger") are the catalog meaning of `L34-STATUS-03`; those at 384, 392 and 564 ("established in the ledger and not yet shown in prose") are the catalog's `L34-STATUS-02` and record the author's ruling of 2026-12-11 that returned Signature row 12 to the story-start state (an author ruling is kept; no write is claimed). `Gate 1`/`Gate 2` hits (411, 460, 471, 556) are rules. No finding.
- No new finding. Info LV01-I01 (row 0, line 500), LV01-I02 (line 28).
READ IN FULL: story-memory/ledger-character-villain/wulfric-rask.md (564 lines)

Villain folder: 5 of 5 files read in full.

### Cross-check read (outside my group): `ledger-character-side/wulfric-rask.md`, 5 lines (instance LS01 reads it)
- It is a pointer stub: "MOVED (pointer stub; no record is kept here)". It names `ledger-character-villain/wulfric-rask.md` as the one canonical file and holds no value. It also says "it is to be deleted (`git rm ledger-character-side/wulfric-rask.md`)".
- **Verdict from the villain side: CONSISTENT.** The villain index (line 8 and the Tier B row) says the file moved from `ledger-character-side/` on 2026-10-18 and that the side index keeps a pointer row; `ledger-character-side/_index.md:64` is that pointer row ("none here — the one canonical file is `ledger-character-villain/wulfric-rask.md`") and lines 9, 79, 126, 396, 410 and 473 of the side index say the same; `wulfric-rask.md:564` (villain file) says the side stub "holds no value and was not touched". No value is duplicated, so the "one canonical file" rule holds. The stub is a leftover file whose own text asks for its deletion; LS01 owns it.

### BATCH 3: monster folder, seven files (read in one parallel batch under the protocol amendment, then analysed together)

#### `ledger-character-monster/_index.md`
- Template check (Part 37 Area 2.11 "Monster registries"; Area 3.10): the six tables are present with their columns: Kind Registry (six standard + Stage Band (B/L), Habitat (B/L), Behaviour Note (B), Aliases (B)); Individuals Tier A and B (Kind, Stage, Threat Role, Scene-Ready, Stoppers); Tier C (Kind, Stage, Behaviour Line, Current Condition); Tier D (Kind, One-Line Descriptor, Behaviour Note, Current Condition); Reserved — Sentient Monsters (Tier A and B columns); Migrated to the Villain Ledger (Kind, Migrated On, Villain Entry File). The Individual tables, the Migrated table and Pending author confirmations are header-only, which is correct for the story-start state. PASS.
- Kind Registry: six rows (Gloam Wolf, Hook Wing, Crag Buck, Bone Fox, Hart Bear, Wood Raven), all Tier C, `Monster Kind — [class] — Tier C`; the three class names exist in Part 40 Rule 40.2.2.1 (lines 95, 96, 98); each `Entity File` exists and follows the `[kind-slug]-kind.md` rule; names are in roman; Total Entries 6 = rows 6. Each stage band and each six-trait line equals the same cell of the Kind's file (checked six of six). The Kinds were set by the author in an interview (Threshold M-1 allows a Kind before its Area on that ground). Habitat "Skyvein Forest" is mirrored: `ledger-worlds-location/skyvein-forest.md:48` lists all six and each pointer file. Plan counts 8, 5, 2, 5, 3, 5 = 28 agree with the spec ("twenty-eight").
- AL-8: the monster/villain line holds: no Kind is a villain (each Narrative Function says "wild pressure, not an opposing force and not a villain"); the "Migrated" table is empty and the villain index's "Moved from the Monster Ledger" table is empty; no sentient monster is filed except the one Reserved fact, which is exactly the exception of Law P30-L9 and the Canon Amendment 2026-10-19 (checked against the law text, lines 330-345). The Reserved row agrees with the *Grayseed* row (`ledger-energy-relics-artifacts/_index.md:45`) and with `the-man.md` lines 111 and 125. The epithet Veinmane is on disk as ledger text (Chapter Spec 1.1.1.006 line 79).
- AL-6: no hit. Residue: `Gate 2` hits (44, 45) are rule text; "never on the page" hits are prohibitions; no written-history record.
- FINDINGS: LV01-F05 (lines 106, 22, 110), LV01-F06 (line 147). Info LV01-I03 (Behaviour Note cell), LV01-I04 (`[DRAFT-SOURCED]`).
READ IN FULL: story-memory/ledger-character-monster/_index.md (147 lines)

#### The six Kind files (`bone-fox-kind.md`, `crag-buck-kind.md`, `gloam-wolf-kind.md`, `hart-bear-kind.md`, `hook-wing-kind.md`, `wood-raven-kind.md`)
- Template check (Part 37 Area 3.10, Kind form): header block PASS (Ledger Type `Monster — Kind — Tier C (Part 40)`, Entry Type Kind, First Area Appearance "Not yet established", Last Updated 2026-12-11, v1.0); Sections 1 to 14 present in order with the B/L marks; Section 3 has the REQUIRED `Innate Moves` subsection `(none registered)`; Section 4 has the twelve-trait table (12 rows each, the six-trait line, `Ideology Profile: N/A — non-sentient`); Section 5 `N/A — non-sentient`; Sections 6 to 9 hold every template field; Section 10 and 12 tables are whole and empty; Section 11 holds Signature Traits (non-sentient); Section 14 has reset note, table and `none recorded`. Names in roman with the author's capitals override stated (Rule 40.13.1.1). Class, band and plan count agree with the index. Threat Roles (Raider or Swarm, Territorial Guardian, Pursuer) are lawful values. Every cited Part 40 rule exists (40.13.1.1, 40.13.2.2, 40.13.3.1, 40.6.1.4, 40.4.1.1, 40.8.1.2, 40.8.4.1, 40.10.2.1, 40.7.3.1, 40.5.1.2, 40.2.3.2, 40.2.2.1). Part 30 line 452 confirms "Senior, Warrior or Champion level" beasts at the village; all six bands are Warrior.
- AL-8: all six are non-sentient, no Named Move and no Individual (nothing owed in `ledger-named-moves`), none filed as a villain. AL-6: no hit. Residue: no written-history record (the "first night of beasts" in Narrative Function is a plan reference to Chapter Spec 1.1.1.006; "short description for the page" is a field label).
- FINDINGS: LV01-F02 (lines 10 and 59 of each, "also at"). Info LV01-I04 (`[DRAFT-SOURCED]`), LV01-I05 (Section 13).
READ IN FULL: story-memory/ledger-character-monster/bone-fox-kind.md (167 lines)
READ IN FULL: story-memory/ledger-character-monster/crag-buck-kind.md (167 lines)
READ IN FULL: story-memory/ledger-character-monster/gloam-wolf-kind.md (169 lines)
READ IN FULL: story-memory/ledger-character-monster/hart-bear-kind.md (169 lines)
READ IN FULL: story-memory/ledger-character-monster/hook-wing-kind.md (167 lines)
READ IN FULL: story-memory/ledger-character-monster/wood-raven-kind.md (167 lines)

Monster folder: 7 of 7 files read in full.

## FOR ANOTHER INSTANCE
- `ledger-character-hero/_index.md:86` and `ledger-character-side/_index.md:361`: the same sentence "Gate 1 runs **22** checks (Check #22, Plain Language and Narrative Impact)" (canon: 24).
- `ledger-character-side/wulfric-rask.md` (instance LS01): a stray 5-line pointer stub whose own text asks for its deletion; consistent with the villain file (verdict above).
- `skills/narration-novel-macro-story-law/SKILL.md:341` (Part 30, Law P30-L9): calls "the Reserved table of `ledger-character-monster/_index.md`" "(empty)"; the table now holds one Reserved fact row (monster index line 110, written 2026-10-20).
- `phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-005-spec.md:334` cites the villain file as "`wulfric-rask.md` v2.0"; the file reads v2.1.

## Counts and completeness
- Files read in full: 11 of 11 (villain 5: 179, 270, 454, 512, 564 lines; monster 7: 147, 167, 167, 169, 169, 167, 167 lines), plus the 5-line cross-check stub.
- NOT READ: none.
- Findings: Critical 0 · Major 0 · Minor 8 · Info 7.
- AL-6 (forbidden realm vocabulary): no hit in either folder.
- Manual Ledger: not audited by this instance (the command's `validate` output of 0 FAIL, 1 INFO stands); only cross-reference rows were opened by Grep (`WLR`, `MAN-SIG-HAL-013`, the two move names).
