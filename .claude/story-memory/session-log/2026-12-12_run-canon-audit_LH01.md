# /run-canon-audit 2026-12-12: instance LH01 log

- Instance: LH01
- Lane: ALCA Mode B, ledger-facing (section D of the protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group (under `.claude/story-memory/ledger-character-hero/`): `_index.md`, `aalia.md`, `aeries.md`
- Extra ownership: the hero index (all eight rows of `_index.md` against the eight hero files; the other six files are read by LH02 to LH05 and are only Grepped here for header and identity lines).
- Templates: Part 37 Area 2.3 Hero (lines 406-441) on top of 2.1 Side Character (lines 114-383) and 2.11 Registry entry (lines 1120-1201). Birth years checked against the "Birth Years of the Eight Heroes" table of `ledger-worlds-calendar/_index.md`.
- Mode: read-only. This file is the only file written.

## Reads done before the group files (lane set)

`guardrails/_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-ledger-schema-law.md`, `guardrail-ledger-update-law.md`, `guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`, `skills/ledger-schema-law/SKILL.md` lines 32-441 (Area 1, 2.1, 2.2, 2.3) and 1120-1201 (2.11), and the protocol file. Part 39 Area 41 (`character-behavioral-synthesis-law/SKILL.md` lines 5801-6030) was read after both hero files, to check the Section 11 and 12 shape (blocks 11.1 to 11.7, 11.3a, 11.4a, Section 12 tables and the Rule 39.41.5.2 owed-beats form). Also read, as targeted passages only: `phase-section-part-chapter-area-specs/.../chapter-005-spec.md` lines 93, 756, 757 and 824; Part 30 `narration-novel-macro-story-law/SKILL.md` lines 109-155, 837, 843; Part 41 birth-year rule (`worlds-calendar-law/SKILL.md` line 339); the Part 29 Rule 29.2.1.1c line (`narration-dialogue-and-social-interaction-law/SKILL.md` line 75); the calendar ledger birth-year table (`ledger-worlds-calendar/_index.md` lines 146-157).

## File 1 of 3: `ledger-character-hero/aalia.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\aalia.md (1095 lines; read in chunks 1-150, 151-400, 401-650, 651-880, 881-1095)

Structure: header block (Governing Canon Parts, Ledger Type, First Area Appearance, First On-Page Appearance, Also On-Page, Last Updated, Ledger Version), Sections 1 to 14 in order, 11.1 to 11.7 including 11.3a and 11.4a. All story-start states hold: First Area / On-Page / Also On-Page read "Not yet established"; Section 10 table is empty to its header; Section 12 log, Deferred table and Superseded line are empty; Section 13 reads `none recorded at story start` in every field; drift count 0.

Checks that passed (evidence):
- Counts: 291 dimension lines in 11.1 (Grep count of `^- \`B39-L..-`), 18 lines carrying `[SIGNATURE]`, 2 `[IMMUTABLE]`, 6 drift rows (rows 1 and 5 `[N-A]`). The index registry says 36/36, 291/291, 18/12 (2 immutable, 10 Layers), 6/6 with 2 N-A rows. All agree.
- Level: Section 2 Ruler Level 1 Mid; Section 9 Start Ruler Level 1 Mid, End-State Ruler Level 2 High. Index row: Ruler L1 Mid, Ruler L2 High. Agree. CA/CS 75%, TA/TS 45%. Index row 75% / 45%. Agree.
- Age 33 (Section 1) and Section 9 Start Age 33, End-State 42 (33+9). Calendar ledger birth-year table: Aalia 33, 1213; Part 41 rule "birth year is 1246 minus the age on Phase Day 1" gives 1213. Agree.
- Evolution Entries 1 to 3 in Section 14 = index "Evolution Entries 1 to 3" (Lore registry row and pending-table row). Item-7 `[KEEP PROFILE]` 2026-10-19 = pending-table row. Agree.
- Manual Kit pointer: `MAN-SIG-SHS-009;MAN-SIG-BFS-009;MAN-SIG-HKS-008;MAN-SIG-DAG-010` are the four AAL rows at `ledger-manuals/character-kits.csv` lines 15 to 18.
- Section 7 Tier D pointer names (Ragna Holm, Ranulf Skeld, Dagmar Sund, Sverre Vik, Gudrun Nyland, Leif Bakke, Ottar Haug, Knut Dahl): all eight are rows of `ledger-character-side/_index.md` (lines 255 to 264).
- Spec pointers: `chapter-005-spec.md` holds the "Aalia's five arc cells" Settled note (line 756) and the address ruling (lines 93, 757, 824); `part-2/chapter-001-spec.md` exists.
- File pointers all exist: `ledger-people-society-faction/{gale-kingdom-state,gale-kingdom-military,azure-sky-kingdom-state,azure-sky-military,northern-accord-expeditionary-wing}.md`, `ledger-worlds-location/aerie-palace.md`, `ledger-people-society-civilization/minotaur.md`. `gale-kingdom.md` (aalia.md:457, bare name) exists in BOTH `ledger-worlds-location/` and `ledger-worlds-kingdom-state/` (ambiguous pointer, see F04).
- Part 30 setups rows: aalia.md:502-503 (Row 4 The Third Faction planted S3, paid S7; Row 10 Phase Transition planted S7 and S8, paid S8) agree with `narration-novel-macro-story-law/SKILL.md` lines 837 and 843.
- Realm names (Senior, Warrior, Champion, Ruler, Monarch) are the Part 3 ladder.
- Forbidden realm vocabulary (AL-6): Grep of the whole hero folder for the ten terms: no hit in `aalia.md`, `aeries.md` or `_index.md`. (Hits at bison.md:283 and hercules.md:261 only; see FOR ANOTHER INSTANCE.)
- Clean-slate residue Grep (terms from the protocol) on aalia.md: 22 hits, all judged lawful: rule or template text ("written at Gate 2 by the Post-Write Ledger Update" 941, 1094; "Gate 1 Check #21" 90, 1021, 1094), render rules ("must be on the page", "appears on the page only as performed action": 81, 281, 389, 1028), the template label "Paid on the page at: not yet" (932), "NOT WRITTEN HERE" and "WRITTEN PLAINLY" as ordinary words (319, 385), and "not yet established in prose" (108, 137, 139, 149, 269, 943 to 946). No `as-built`, `rollback`, `(Ref: 1.`, `DRAFTED`, `COMPLETED`, `Last Sync` hit.

Findings from this file (final ids and severities in the consolidated list below):
- Stale contractions note, line 107 (also in six other hero files).
- Cut sentence, line 98.
- Superseded Section 7 address block still standing, line 249 (block 273-441).
- Owed Beats table header is a value, line 943 (all eight files).
- Hero-only template fields absent (all eight files).
- Ambiguous pointer `gale-kingdom.md`, line 457.
- Section 12 "Superseded behaviors" is a prose line, not the header-only table, line 1056 (the other seven hero files carry the table).
- Section 7 line 248 names eight Tier D court persons while 11.4a line 979 says individual court NPCs are not established.

## File 2 of 3: `ledger-character-hero/aeries.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\aeries.md (1059 lines; read in chunks 1-200, 201-430, 431-670, 671-870, 871-1059)

Structure: same header block as aalia.md, Sections 1 to 14 in order, 11.1 to 11.7 including 11.3a and 11.4a. Story-start state holds: First Area / On-Page / Also On-Page "Not yet established"; Section 10 empty to header; Section 12 log, Deferred table and Superseded table empty to their headers (aeries.md:1006-1020); Section 13 `none recorded at story start`; drift count 0. Section 9 Hero Arc Phase "Initial State".

Checks that passed (evidence):
- Counts: 291 dimension lines (Grep count), 14 `[SIGNATURE]` lines, `[ASKED]` 45 and `[N-A]` 17 (both equal the file's own tally at line 856; 45+229+17+0 = 291), L25 = 16 lines (tally says 16), Layer sums in the tally add to 291. The index registry says 36/36, 291/291, 14/12 (2 immutable, 11 Layers), 6/6 with row 1 deferred and row 5 N-A. Agree (2 `[IMMUTABLE]` lines: `L18-WEIGHT-99`, `L23-OFFDUTY-99`).
- Level: Section 2 Ruler Level 2 Mid; Section 9 Start Ruler Level 2 Mid, End-State Ruler Level 3 Mid; age 34 to 43 (34+9). Index row: Ruler L2 Mid, Ruler L3 Mid. Part 30 line 153 gives the same end-state. CS% 75, TS% 35, CA 75, TA 35 agree with the index row.
- Calendar: Aeries age 34, birth year 1212 (calendar ledger table; Part 41 rule 1246 minus 34). Agree.
- Manual Kit pointer `PER-AER-01;MAN-SIG-GRS-007;MAN-SIG-GRS-009;MAN-SIG-GRS-010`: the four AER rows at `character-kits.csv` lines 11 to 14.
- Tier D names in Section 7 line 268 (Ranulf Skeld, Gudrun Nyland, Leif Bakke, Dagmar Sund) are rows of `ledger-character-side/_index.md`.
- `gale-kingdom.md` section pointers (§5.2, 5.3, 5.4, 5.7, 5.9, 5.10, 5.12) all exist as headings in `ledger-worlds-kingdom-state/gale-kingdom.md` (lines 101 to 171). The bare name also exists in `ledger-worlds-location/gale-kingdom.md` (see F09).
- Spec pointers: the "Aeries's five arc cells" Settled note and the 2026-10-18 practice-time ruling are in the Phase 1 Section 1 spec chain (Grep of the specs finds the phrases 85 times across 10 spec files); Part 30 section 1.5 arc vector titles exist at `narration-novel-macro-story-law/SKILL.md` lines 373 and 376.
- Forbidden realm vocabulary: no hit. Clean-slate residue Grep on aeries.md: 21 hits, all lawful (rule or template text, "not yet established in prose", "established in another entity's ledger" at 868, "Paid on the page at: not yet" at 900 and 903).
- Evolution Entries 1 and 2 (Section 14) = index "Entries 1 and 2"; `[KEEP PROFILE]` 2026-10-22 note (line 1014) = index pending-table row.

Findings from this file: stale contractions note line 126 (same root as aalia.md:107); Owed Beats header line 914 (same root); Section 7 address block lines 267 and 292-391 (same root as aalia.md:249); Section 7 line 265 versus lines 268 and 953 (court persons); bare `gale-kingdom.md` pointers (lines 407, 497, 519, 542 and others).

## File 3 of 3: `ledger-character-hero/_index.md` (and the eight-row check)

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\_index.md (190 lines by newline count; the Read tool shows an empty line 191; read in one pass)

Structure against Area 2.11: the registry table carries the six mandatory columns in order (Entity Name (B), Classification (B/L), First Area Appearance (B), Entity File (L), Status (L), Last Updated (L)) followed by the hero extras (CS%, TS%, Current Level, Phase 1 End-State, Ledger Ver.) and the two cast columns Scene-Ready (L) and Stoppers (L), which Area 2.11 places after the standard ones. Header: Total Entries 8 equals 8 rows equals 8 hero files on disk (aalia, aegon, aeries, bison, hercules, valia, varya, varys; `Grep ^` count lists exactly these plus `_index.md`). Two registries follow (Registration Status, Lore Section Compliance) and the Pending author confirmations table (27 rows).

Row-by-row check against the eight hero files (header and identity lines only for the six that LH02 to LH05 read):

| Hero | Ledger Type | Last Updated | Ledger Ver. | Age (file / calendar table) | Birth year (table / 1246 minus age) | Current Level and End-State (file Section 9, Part 30) | CS% / TS% (file Section 2) | Status (file Section 9) | Signatures / immutable / dimension lines (Grep) |
|---|---|---|---|---|---|---|---|---|---|
| Varys | Hero, Co-Equal | 2026-12-11 | v1.0 P39 REGISTERED | 35 / 35 | 1211 / 1211 | Ruler L3 Mid to L4 Mid, age 35 to 44 | 80 / 65 | Active | 12 / 2 / 291 |
| Valia | same | same | same | 33 / 33 | 1213 / 1213 | Ruler L1 Mid to L2 High, 33 to 42 | 65 / 92 | Active | 12 / 2 / 291 |
| Varya | same | same | same | 8 / 8 | 1238 / 1238 | Mortal Tier 1 to Senior L6 High, 8 to 17 | 5 / 5 (latent 70 CA, 75 TA) | Active | 12 / 8 / 294 |
| Aeries | same | same | same | 34 / 34 | 1212 / 1212 | Ruler L2 Mid to L3 Mid, 34 to 43 | 75 / 35 | Active | 14 / 2 / 291 |
| Aalia | same | same | same | 33 / 33 | 1213 / 1213 | Ruler L1 Mid to L2 High, 33 to 42 | 75 / 45 | Active | 18 / 2 / 291 |
| Aegon | same | same | same | 8 / 8 | 1238 / 1238 | Mortal Tier 1 to Senior L6 Mid, 8 to 17 | 5 / 5 (latent 70 CA, 40 TA) | Active | 14 / 7 / 300 |
| Hercules | same | same | same | 28 / 28 | 1218 / 1218 | Champion L8 High effective to Ruler L7 Low effective; true Demigod L1 Mid | 70 / 50 | Active, alive but lost and suppressed | 13 / 2 / 291 |
| Bison | same | same | same | 27 / 27 | 1219 / 1219 | Champion L8 High effective to Ruler L6 High effective; true Demigod L1 Mid | 60 / 60 | Active, alive but lost and suppressed | 13 / 2 / 291 |

Every index cell in that table equals the file value (Part 30 `narration-novel-macro-story-law/SKILL.md` lines 109, 128, 138, 141 to 143, 153 and 155 give the same end-state levels and the +3 minor step Combat Level Advantage for all eight; every hero file's Combat Level Advantage line reads +3). Index claims also checked and found true: all eight files carry the `Relational Address Standards (Part 29 Area 16)` heading; Rule 29.4.4.1a is cited in all eight files; Evolution Entry counts (Varys 8, Valia 7, Varya 1, Aeries 2, Aalia 3, Aegon 1, Hercules 12, Bison 12; Entry 12 rows found in hercules.md:1183 and bison.md:1273); the Section 7 and Section 14 statements the Aeries and Aalia pending rows make agree with the files. Pointers the index makes all resolve: `azure-sky-kingdom-state.md`, `gale-kingdom-state.md`, `northern-accord-expeditionary-wing.md` section 6.4 (line 180), `azure-sky-military.md` MA.13, `gale-kingdom-military.md` sections 6.10 and 6.11 (lines 517 and 551), `minotaur.md` section 4.1 (line 65). Part 16 Areas 17 to 19 and Part 17 Co-Equal Protagonist Law exist.

Not re-verified by me (belongs to the instance that reads the file, and I read only the header and identity lines): the pending-table claims about the other six files' Sections 1, 7, 11.1 and 11.6 contents.

Clean-slate residue in `_index.md`: 5 Grep hits (lines 86, 116, 141, 173), all lawful rule or label text ("ALL EIGHT PRESENT AND WRITTEN" at 116 refers to ledger blocks, not prose). Pending-table rows that say "left open in Chapter 002", "in Chapter 002 the villagers use his bare first name" and "did not fire it in the Chapter 8 hour" (lines 68, 70, 71) read as written-history phrasing, but the Chapter 002 spec plans "bare first name" (6 hits in `chapter-002-spec.md`), so they are plan references and are not reported.

Findings from this file: stale "Gate 1 runs 22 checks" (line 86); "complete" address table (lines 120 to 129) alongside rows 62, 64 and footnote 78 that record the three Gale blocks as superseded and not rewritten (folded into F05).

## Consolidated findings (final ids)

Severity rule used: between two severities, the lower. No Critical and no Major found in this group.

**LH01-F01 | Minor | category 7 | STRUCTURAL: no**
- File: `ledger-character-hero/aalia.md` line 107. Quote: "Canon Amendment 2026-10-08: contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended)".
- Contradicted by `skills/narration-dialogue-and-social-interaction-law/SKILL.md` line 75: "Contractions: Barred in Narration AND in Dialogue, Mandatory (Canon Amendment 2026-10-16, reversing the Canon Amendment of 2026-10-08)". The same bullet in the file opens "contractions are categorically prohibited", so the file also contradicts itself, and ends "a later agent's example line ... may use contractions".
- Wrong: a Registration note still carries the 2026-10-08 dialogue allowance that the 2026-10-16 amendment reversed; it tells a drafter the opposite of the current Tier 0 rule.
- Also at: aeries.md:126, aegon.md:144, bison.md:211, hercules.md:189, valia.md:153, varys.md:111 (varya.md has no such note).
- Why Minor and not Major: Gate 1 Check #4 FAILs any contraction whatever a ledger says, the bullet's own first sentence states the right rule, and the bracket is dated; it would be Major if the author counts a Tier 0 misstatement in seven files that every drafter reads as steering.

**LH01-F02 | Minor | category 7 | STRUCTURAL: no**
- File: `aalia.md` line 943. Quote: "| Rule | Code | Not yet established in prose |".
- Part 39 Area 41.1 (`character-behavioral-synthesis-law/SKILL.md` line 5882) gives the table header `| Rule | Code | Shown in Area |`, and Rule 39.41.5.2 says each cell reads `Shown in Area P.S.N.CCC.AA` or `OPEN`.
- Wrong: the third column header is a state value, not a label, and the cells mix "Not yet established in prose" with "OPEN" (aalia.md:945-947; aeries.md:916-920). Looks like scrub damage: a "Shown in Area NN" phrase was replaced everywhere it occurred, header included.
- Also at: aegon.md:1037, aeries.md:914, bison.md:1079, hercules.md:995, valia.md:1033, varya.md:954, varys.md:1001 (identical header in all eight).

**LH01-F03 | Minor | category 7 | STRUCTURAL: no**
- File: `aalia.md` line 98. Quote: "Technical-register default (item 7) was in this list until and is no longer: the author ruled it on that date".
- Wrong: scrub damage. The date after "until" is gone and "that date" has no antecedent; no other line of the file gives the date of the author's ruling that registered item 7 (the only dated item-7 ruling in the file is the 2026-10-19 `[KEEP PROFILE]` on the drop-depth at line 92). The author, not an agent, must restore the date.
- Only hero file with this sentence (Grep of "was in this list until" over the folder).

**LH01-F04 | Minor | category 7 | STRUCTURAL: no**
- File: `aalia.md` line 1056. Quote: "none — no pre-registration behavioral history exists in canon (never in prose; no withdrawn material".
- Part 37 Area 2.1 (`ledger-schema-law/SKILL.md` lines 341-343) and `commands/clean-slate.md` (empty the superseded table "to their headers") give a table `| Code | Superseded value | Reverts under | Last seen |`; the other seven hero files carry it (e.g. aeries.md:1016-1019).
- Wrong: the Superseded-behaviors table is replaced by one prose line, so there is no table for a later Permanent drift to write into (AL-4: table not whole).

**LH01-F05 | Minor | category 7 | STRUCTURAL: no**
- File: `aalia.md` line 249. Quote: "It supersedes the lines of this Section 7 that use the acknowledgment, wind-names and "Storm-Counsel". Those lines are not yet rewritten".
- Wrong: the Section 7 Part 29 Area 16 blocks (aalia.md:273-441, aeries.md:292-391) still apply the acknowledgment, wind-name and office-noun system that the author's ruling of 2026-10-18 sets aside, including error row 1 that makes "Your Majesty" from an official CRITICAL (aalia.md:414, aeries.md:375), which the ruling overturns. `_index.md` lines 62, 64 and 78 record the lag, but `_index.md` lines 120-129 still reads all eight address blocks "complete". aalia.md:249 states no replacement forms at all (aeries.md:267 does: "Sire" and "Madam" private, "Your Majesty" public, birth names, bare rank nouns, no wind-names). The two interim rules also differ: aalia.md:249 and aeries.md:267 say "the author's ruling governs where it differs"; `chapter-005-spec.md` line 824 says "where the ledger and the ruling differ on an established fact, the ledger stands until the step is done, and the plan follows the ruling meanwhile".
- Mitigation found: the ruling is carried in the spec chain (41 hits across `section-1-spec.md`, `part-1-spec.md`, `part-2-spec.md` and Chapter specs 004 to 009 and Part 2 Chapter 001), and `chapter-005-spec.md` line 824 lists the ledger rewrite as an open "ledger step at the Gate 2". So Minor: a documented, pending ledger step, not a missed ruling. Hero ledgers are frozen except by author permission (`ledger-schema-law` line 128), so the rewrite is the author's to order.
- Also at: aegon.md Section 7 (named at chapter-005-spec.md:824), `gale-kingdom-state.md` section G16, `aerie-palace.md` Section 3, `gale-kingdom-military.md` section 6.11 (FOR ANOTHER INSTANCE).

**LH01-F06 | Minor | category 7 | STRUCTURAL: no**
- File: `ledger-character-hero/_index.md` line 86. Quote: "Gate 1 runs **22** checks (Check #22, Plain Language and Narrative Impact)."
- Current canon: `guardrails/audit/guardrail-audit-gate-law.md` line 23 "24-check mandatory sequence"; `guardrails/_index.md` line 86 "24 Gate 1 checks".
- Wrong: stale count in the Part 39 Audit Hook line (AL-3). Descriptive only, steers nothing.
- Also at: `ledger-character-side/_index.md:361`, `ledger-character-villain/_index.md:116` (identical text).

**LH01-F07 | Minor | category 7 | STRUCTURAL: no**
- File: `aalia.md` line 979. Quote: "Individual court NPCs are §7 "not yet established"; no persons invented."
- Contradicted inside the same file by aalia.md:248 (Section 7 names Ragna Holm and seven other Tier D persons of the Court, all rows of `ledger-character-side/_index.md`).
- Same shape in aeries.md: line 265 "Notable NPCs in Relational Web: Not yet established" and line 953 "none established in canon (§7 "not yet established")" against line 268 "The Court he keeps: Ranulf Skeld, steward".
- Wrong: stale parenthetical and stale "not yet established" lines after the Tier D persons were pointed at from Section 7 (AL-5, same fact two ways). Steers nothing: Tier D persons are negotiable.

**LH01-F08 | Info | category 7 | STRUCTURAL: no**
- Files: all eight hero files (Grep of the folder). The hero-only fields of Part 37 Area 2.3 (`ledger-schema-law/SKILL.md` lines 424-434) are absent: Section 1 Lifespan Stage, Presence; Section 2 Realm History, WU Class; Section 3 Combat Power Estimate, Primary Combat Style, Fusion Moves, Notable Techniques, Combat Weaknesses, Peak Performance Conditions; Section 5 Psychological Baseline Health, Resolved Wounds, Heart Status, PIS Event History, Current Psychological State, Psychological Combat Modifier; Section 6 Consequence History, Outstanding Debts, Relational Consequence Map; Section 7 Faction Rank or Position, Enemies, Significant Others, Relationship History; Section 8 Treasury and Wealth; Section 9 Current Stakes, Surviving Catalyst Events. The Trust Capital word of Part 37 Area 2.1 line 244 is absent from every Section 7 relationship line (e.g. aalia.md:241-244). The Section 9 heading reads "Arc Status" in all eight (Area 2.1 says "Narrative Role and Arc Status"; Area 2.3 states no heading).
- Lawful lag: `guardrail-ledger-schema-law.md` "A field the template gains" says such a field is added when the entity is next touched at Gate 2, written OPEN-AREA, and the hero ledgers are frozen except for evolution entries. Reported as information so the author sees the list; nothing is wrong.

**LH01-F09 | Info | category 7 | STRUCTURAL: no**
- Files: `aalia.md` line 457 and `aeries.md` line 407 ("cross-ref: gale-kingdom.md") plus aeries.md section pointers such as lines 497, 519, 542 ("gale-kingdom.md §5.12", "§5.4", "§5.2").
- The bare name exists in two ledgers: `ledger-worlds-location/gale-kingdom.md` (Location Ledger) and `ledger-worlds-kingdom-state/gale-kingdom.md` (Kingdom-State Ledger). Only the kingdom-state file holds the §5.x headings (lines 101-171). A pointer that names the folder would not need a Glob to resolve.

Counts: Critical 0 · Major 0 · Minor 7 · Info 2.

## FOR ANOTHER INSTANCE

- LH02 to LH05 (the six other hero files): the stale contractions note (F01) is at aegon.md:144, bison.md:211, hercules.md:189, valia.md:153, varys.md:111; the Owed Beats header (F02) is in all six; hero-only template fields absent (F08) in all six; the 2026-10-18 address ruling lag (F05) touches aegon.md Section 7. I read none of those lines beyond the Grep hits above.
- Side-index and villain-index instances: "Gate 1 runs **22** checks" at `ledger-character-side/_index.md:361` and `ledger-character-villain/_index.md:116` (F06).
- Faction and location instances: per `chapter-005-spec.md` line 824, `gale-kingdom-state.md` section G16, `gale-kingdom-military.md` section 6.11 and `aerie-palace.md` Section 3 carry text the 2026-10-18 address ruling supersedes; the ledger step is open. Also two files named `gale-kingdom.md` in `ledger-worlds-location/` and `ledger-worlds-kingdom-state/` (different schemas; whether both are wanted for one place is for those instances).
- The ten forbidden terms appear at `bison.md:283` and `hercules.md:261` inside blockquoted prohibition lists, which are lawful (not a hit); noted so LH instances need not re-raise them.

## NOT READ

None. Every file of the group was read from its first line to its last: `_index.md` (190 lines), `aalia.md` (1095), `aeries.md` (1059).

## Method notes

- Counts by Grep (count mode of `^- \`B39-L..-` and tag variants); whole-file reads in chunks of 150 to 250 lines.
- Tools used: Read, Grep, Glob only. No file edited except this log. `session-log/` and `calibration/` not read; `_archive` not touched.
- Glob returned empty or "time limit" results for directory-wide patterns in `skills/`, so skill paths were confirmed by Grep of `^name:` lines.


