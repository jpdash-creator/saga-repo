# /run-canon-audit 2026-12-12: instance LH03 log

- Instance: LH03
- Lane: ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group (read in full): `.claude/story-memory/ledger-character-hero/bison.md` (297 KB, 1,278 lines, CRLF)
- Templates read: ledger-schema-law 2.1 Side Character (114-383), 2.3 Hero (406-441), Area 5 Field Classification (2272-2299); Part 39 Area 41 (5801-6028)
- Guardrails read: `_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-ledger-schema-law.md`, `guardrail-ledger-update-law.md`, `guardrail-prohibited-creative-acts.md`; `commands/clean-slate.md`
- Mode: read-only. No audited file was edited, no script was run, no agent-memory note was written. This is the only file written.

## Status

COMPLETE for the file group. READ IN FULL: `E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\bison.md` (1278 lines), in 14 chunks from line 1 to line 1278. NOT READ: none.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\bison.md (1278 lines)

## Findings

### LH03-F01 | Major | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:211` (Section 1, Registration notes, Rules 29.2.1.1b and 29.2.1.1c bullet)
- Evidence: "Canon Amendment 2026-10-08: contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended)" and, in the same bracket, "a later agent's example line ... may use contractions".
- What is wrong: that amendment was reversed. `skills/narration-dialogue-and-social-interaction-law/SKILL.md:17` says Rule 29.2.1.1c "bars contractions in narration and in dialogue (Canon Amendment 2026-10-16, reversing the amendment of 2026-10-08)"; the guardrails index and plain-language guardrail say the same. The bracket also contradicts its own bullet (first sentence: "contractions are categorically prohibited"; next sentence: "no element above is ever rendered with ... an elision"; last: "Any example a later agent writes must obey both prohibitions") and Section 14 Entry 9 (line 1270: "no contraction (Rules 29.2.1.1c and 29.2.1.7a)"). It is a stale licence in the register block a drafting agent reads before writing Bison's dialogue.
- Severity reasoning: Major, not Critical: Gate 1 Check #4 fails a contraction mechanically and Part 29 is Tier 0, so the two authorities do not leave an agent without a ruling. Major, not Minor: the line grants an explicit permission that is false.
- Also at (Grep of the exact phrase "contractions are now lawful in this character", 16 files in all): hero `aalia.md`, `aegon.md`, `aeries.md`, `hercules.md`, `valia.md`, `varys.md` (not `varya.md`); side `corin-vale.md`, `doran-fell.md`, `edran-voss.md`, `isolde-farrow.md`, `kellan-rothe.md`, `maren-cole.md`, `ossian-kade.md`, `vaneth.md`, `yun-ashvale.md`.

### LH03-F02 | Major | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md` Sections 1, 2, 3, 5, 6, 7, 8, 9 and 14 (first sightings: Section 8 `Territory / Controlled Locations: None` at line 586 with no `Treasury and Wealth` line; Section 7 Allies at lines 414-415 with no Trust Capital word; Section 6 cascades at lines 394-397)
- Evidence: Part 37 Area 5 (ledger-schema-law SKILL.md line 2290): "Only the eight heroes, the Section 1 side cast ... are backfilled now". Part 37 Area 2.3 lines 424-434 list the hero-only fields. A Grep of 24 of their names (all but Presence, Enemies and the Tier 1 and Tier 2 ally groups) across all of `ledger-character-hero/` returns 0 matches; those three were checked in `bison.md` only (a Grep for them in `hercules.md` also returns 0).
- What is wrong: 27 hero-only fields of the Area 2.3 template are absent from `bison.md`, not even as `OPEN-AREA`: Section 1 Lifespan Stage, Presence; Section 2 Realm History, WU Class; Section 3 Combat Power Estimate, Primary Combat Style, Fusion Moves, Notable Techniques, Combat Weaknesses, Peak Performance Conditions; Section 5 Psychological Baseline Health, Resolved Wounds, Heart Status, PIS Event History, Current Psychological State, Psychological Combat Modifier; Section 6 Consequence History, Outstanding Debts, Relational Consequence Map; Section 7 Faction Rank or Position, Allies in Tier 1 and Tier 2 groups, Enemies, Significant Others, Relationship History; Section 8 Treasury and Wealth; Section 9 Current Stakes, Surviving Catalyst Events. Present from that list: Mentor(s), Rivals, Coping Mechanisms, Territory. Three related template items are also missing: the Trust Capital word on each relationship line of Section 7 (Part 37 line 241; Grep "Trust Capital" = 0 in the hero folder), the earliest and latest landing in each Section 6 Pending Consequence Cascade line (template line 231), and the Section 14 `**Reset note:**` line (template line 374; present in 15 monster, side and villain files, in none of the eight hero files).
- Severity reasoning: Major because Area 5 says the eight heroes are backfilled "now" (so this is a rule breach, not a lawful deferral) and the scorecard lists ledger schema drift as Major. Minor was considered: Area 2.3 also says a missing hero field is added "when the hero is next touched at Gate 2" and no unfilled field blocks an Area. The author may read that deferral as governing; reported for decision. The fix is a backfill with `OPEN-AREA`, no schema change.
- Also at: the other seven hero files (the 24-name Grep covered the whole folder: 0 matches; `Reset note` and `Trust Capital` absent from all eight).

### LH03-F03 | Minor | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:1079` (header) and `1081-1084` (the four rows), Section 11.3a Owed Beats
- Evidence: "| Rule | Code | Not yet established in prose |", and each of the four cells in that column reads "Not yet established in prose".
- What is wrong: Part 39 Area 41.1 (SKILL.md line 5882) and Part 37 Area 2.1 define the table as `| Rule | Code | Shown in Area |` with `Area ref or OPEN` in the cell. The column label is gone and the cells no longer use the `OPEN` token that the note under the table still uses ("Each line stays OPEN until an Area shows it", line 1086). The side and villain files keep `| Rule | Code | Shown in Area |` (Grep: 14 files). Looks like a scrub or replace artifact confined to the hero files; the meaning (beat owed, not yet shown) survives.
- Also at: `aalia.md:943`, `aegon.md:1037`, `aeries.md:914`, `hercules.md:995`, `valia.md:1033`, `varya.md:954`, `varys.md:1001`.

### LH03-F04 | Minor | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:301` (Section 3, Innate Moves subsection; nested blocks at 302-320, blank line at 311)
- Evidence: "- Not yet established -- to be defined in prose"
- What is wrong: the lead bullet of the subsection is a placeholder, and the heading bullets that should name the two moves are gone (the first block opens at "Move Type", the second after a blank line), yet the blocks below it are fully registered S-3 moves. It contradicts line 298 ("are registered in the Innate Moves subsection below"), line 322 ("canonically valid as registered"), `ledger-named-moves/_index.md` rows 81-82 (Chaprachup and Chalakudhaal, Active, Entity File "bison.md (§3 Innate Moves)"), the hero `_index.md` line 190 ("Chaprachup, Chalakudhaal (S-3 Species-Innate ...)") and `minotaur.md:119` ("already canon — registered in bison.md"). The double-hyphen string occurs nowhere else in `story-memory/` (Grep), so it looks like scrub damage: a heading replaced by a default placeholder.
- Severity reasoning: Minor, not Major: the two blocks, the attestation line, both registers and the species entry all agree and make the true state recoverable.

### LH03-F05 | Minor | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:1230` (Section 12 closing note)
- Evidence: "PLANNED rows P1–P6 execute per the 11.6 map; execution appends a new row and never edits these."
- What is wrong: the Section 12 log table (lines 1217-1218) is header-only, as the scrub and Part 39 Area 41.2 require ("no row is restored"), so there are no PLANNED rows P1 to P6 to execute or to leave unedited; the phrase occurs in no skill. A pointer to rows that no longer exist; steers nothing.
- Also at (Grep, 20 files): `aalia.md:1058`, `aeries.md:1021`, `hercules.md:1140`, `valia.md:1153`, `varys.md:1122`, and 14 files under `ledger-character-side/` and `ledger-character-villain/`.

### LH03-F06 | Minor | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:659` (Section 11 header, Species rule)
- Evidence: "eight non-baseline dimensions spread across seven Layers beyond L32"
- What is wrong: the eight dimensions the sentence lists (L01-ENTRY-99, L01-PROX-99, L01-POSTURE-99, L03-LEAK-99, L10-OATH-99, L21-CROWD-08, L23-DRESS-99, L29-WAIT-06) sit in six Layers (L01, L03, L10, L21, L23, L29). The register lines tagged "Non-baseline — Rule 39.36.1.1" are exactly those eight (lines 685, 690, 693, 712, 784, 890, 904, 976); the two "species-fact carrier" lines (883, 955) are named separately in the same sentence. A count slip; the "well past the floor of three" conclusion is unaffected.

### LH03-F07 | Minor | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:582` (Section 8 Named Weapons) and `:328` (Section 3 Known Weapon Systems)
- Evidence: "None yet established — may retain divine weapons from Olympus; to be defined in prose" against `bison.md:294` "the weapons were lost at the exile".
- What is wrong: the author's ruling of Canon Amendment 2026-10-19 (line 294; also `chapter-006-spec.md:385`: "their weapons were lost at the exile") settles the story-start state, but the two fields that hold weapons still carry the older "may retain" hedge. The update law's "Author Guidance Must Be Captured Immediately" asks the exact field to carry the guidance. Section 3 line 328 reads "may retain divine-beast weapons from Olympus".
- Severity reasoning: Minor, not Major: the ruling is recorded in the same file and the fields are hedged ("may"), not contradicted outright. Also at: `hercules.md:479` (Section 8 "may retain divine weapons from Olympus; to be defined in prose") against the same ruling recorded at `hercules.md:272`.

### LH03-F08 | Info | Category 7 | STRUCTURAL: no
- File and line: `ledger-character-hero/bison.md:630-634` (Section 9, PHASE 1 SETUPS CARRIED)
- Evidence: "Row 2 The Olympus Suppression Seal: planted in Section 1, paid in Sections 5 to 7. Status: open."
- Observation: the block lists Part 30 table rows 2, 3 and 10 (all three checked against `narration-novel-macro-story-law/SKILL.md` lines 835, 836 and 843: sections agree). Rows 11 and 12 (lines 844-845) also name "Hercules and Bison" as carriers and are not listed; `hercules.md:527-529` lists the same three rows. No rule requires the list to be complete and the block says it "adds no canon fact".

## Checks that passed (so an unread area is not assumed clean)

- AL-6: the ten forbidden realm terms occur only at `bison.md:283`, inside the required "Always-Forbidden Terms" prohibition list. Not a hit.
- Clean-slate residue Grep (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`): no `as-built`, `rollback`, `(Ref: 1.`, `Last Sync` or status word; the Gate 1 and Gate 2 hits (lines 80, 121, 158, 188, 552, 1077, 1132, 1174, 1190, 1275) are rules or schema footer labels; the "on the page" hits are rendering rules; Chapter 002, 006 and 008 hits are author rulings or references to specs as plans (specs `chapter-002/006/008-spec.md` exist and carry the cited items). No record of written prose found. Section 10 events log, Section 12 log and its Deferred and superseded tables are header-only; Section 13 reads `none recorded at story start` in every field; Section 14 holds 12 author-ruled evolution entries with Area Ref `not yet shown`; Part 39 L34-STATUS-02 ("established in the ledger and not yet in an Area") is the story-start value on all 13 Signatures.
- Layer register (11.1): 291 dimension lines; all 36 per-Layer sums in the tally line match the lines (sum 291); tag tally 40 ASKED + 228 DERIVED + 23 N-A matches; 13 `[SIGNATURE]` lines match the 13 rows of 11.2 and the spread line (10 Layers, max 2 per Layer); 2 immutables agree in the header, 11.2, 11.1 L31 and Section 12.
- Tables whole (cell counts by Grep, CRLF handled): Section 14 12 rows x 9 cells; 11.2 13 x 5; address table B 10 x 6; error table F 4 x 4; open items G and the answers table 13 x 3; seam table 3 x 5; 11.3a 4 x 3; 11.4 12 x 3; 11.6 6 x 7; Section 13 wounds 1 x 6. All 1,278 lines end CRLF.
- Template order and blocks: header fields (incl. First On-Page Appearance and Also On-Page), Sections 1 to 14, 11.1 to 11.7 with 11.3a and 11.4a, Section 12 headers, Section 13 form, Section 9 Motive Seed (five fields), End-State blocks and Struggle Tiers Faced are present.
- Hero `_index.md` row (line 38) compared field by field with the file: name, classification, file, status, last updated 2026-12-11, CS% 60 and TS% 60, current level, Phase 1 end-state, ledger version, Motive Seed date all agree; index lines 71-76, 104 (13 Signatures, 2 immutable, 10 Layers, 6/6 drift map), 129 and 190 (12 Evolution Entries, Innate Moves) agree with the file.
- Calendar: `ledger-worlds-calendar/_index.md` Birth Years table: Bison, age 27 on Phase Day 1, birth year 1219 (same age-plus-1219 pattern as the other seven heroes); Hercules 28 and 1218, which matches "one Sol-calendar year younger" at `bison.md:626` and `hercules.md:17`.
- Part 30 (`narration-novel-macro-story-law`): end-state Ruler Level 6 High, 27 to 36, nine years (Phase Day 3285), first crack in Section 6 and growth from Section 5, arc vector "The Exiled Beast Builds a Home" (line 364), Law P30-L9 scope line 340 names "the Minotaur species and Bison" as persons not barred. Part 3 and Part 4 terms used (Demigod, Void God, True God, Absolute God, Core Formation, Core Assimilation, Core Solidification, Divine Transformation, Sea Formation, Heaven Treading, Divine Ascension, Divine Sea Realm, Heavenly Root, Keen grade 3) exist; Part 3 line 2582 repeats the Champion Level 8 High to Ruler Level 6 High path.
- Named Moves: `ledger-named-moves/_index.md` rows 81-82 (Chaprachup, Chalakudhaal) point at `bison.md` §3 Innate Moves and `minotaur.md` §6.1 and §6.2, and `bison.md` lines 310 and 320 point back; the register shows 0 Signature moves, matching Section 3 "none registered". Wind moves named at line 296 and the two named in Entry 8 exist in `ledger-manuals/cultivation/moves/`: Gale Jab (CMAN-BAS-WND-002), Flat Gust (CMAN-BAS-WND-008), Edge Gust (CMAN-INT-WND-002), Whirling Palm and Cutting Whirl (CMAN-INT-WND-007), Battering Frame (CMAN-INT-BDY-007); Turning Gale is in CMAN-INT-WND-005, which is not in his kit (agrees with "held back"); Battering Frame and Cutting Whirl are cost class MODERATE (agrees with Entry 8).
- Manual Kit: `bison.md:324` PER-BSN-01 to 04 equal `character-kits.csv` rows 23-26 and `personal/bsn-manuals.csv` (BAX Catastrophic 14 moves; BAX Signature 12; HAX Signature 11; WHM Signature 10), and the weapon types at line 328 (BAX, HAX, WHM) match; the six CMAN ids at line 326 equal `character-kits.csv` rows 44-49, mastery Expert; `personal/bsn-moves.csv` rows read Active with first_area `Not yet established`, and hold 14, 12, 11 and 10 rows for PER-BSN-01 to 04, equal to the `move_count` cells of `bsn-manuals.csv`; `character-kits.csv` holds exactly 10 BSN rows (4 PER, 6 CMAN), all six manuals named at line 326.
- Cross-reference targets exist and carry what is cited: `minotaur.md` (§4.1 to 4.3, §6.1, §6.2, §10 items 1, 9 and 11, Collective Behavior Code, Registered deviations by member), `sol-star-system.md` (Layered Suppression Model), `greenhollow-cross.md` (Azure Sky ground; his coat, gloves and hedge facts agree with Section 1), `azure-sky-kingdom.md`, `azure-sky-kingdom-state.md` (A16.x and the open items), `hercules.md` (both exception blocks, canon decisions), `aegon.md` (`B39-L02-PEOPLE-07`).
- AL-8: Minotaur is a bipedal sentient person-species (Part 16 Area 18), not a Part 40 monster; nothing in the file is filed as a villain or a sentient monster.

## FOR ANOTHER INSTANCE

- `ledger-character-hero/_index.md:86` (LH01): "Gate 1 runs **22** checks (Check #22, Plain Language and Narrative Impact)"; the guardrails index and audit gate law say 24 Gate 1 checks.
- Skill instance for Parts 37 and 39: `skills/character-behavioral-synthesis-law/SKILL.md:5862` says "Part 37 Area 2.1 carries the same columns" (the four `L34` columns per Signature), but Part 37 Area 2.1's Section 11.2 template (`ledger-schema-law/SKILL.md` line 292) has one column, `Origin (L34)`; `bison.md` follows the Part 37 five-column form.

## Counts

Critical 0 · Major 2 (F01, F02) · Minor 5 (F03, F04, F05, F06, F07) · Info 1 (F08)
