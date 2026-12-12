# /run-canon-audit 2026-12-12: instance LW01 log

- **Instance:** LW01
- **Lane:** ALCA Mode B, ledger-facing (section D of the run protocol)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-12
- **Read-only instance.** The only file written is this log.
- **File group:** `.claude/story-memory/ledger-worlds-location/_index.md` plus 26 entity files, `aerie-palace.md` to
  `millbrook.md` in alphabetical order (aerie-palace, aerie-plateau, ashford, azor-river, azorion, azure-sky-kingdom,
  azure-sky-palace, barley-halt, bellway, bluecleft-mine, central-highlands, eastern-windward, ember-reach, fallowfield,
  farrowharbor, gale-kingdom, greater-eastern-ocean, greenhollow-cross, greyspan, hammer-and-hilt-gate, highgale, lee-halt,
  long-coast, lower-road, lyraen-river, millbrook).
- **Index ownership:** this instance owns the location `_index.md` and checks every row against the 52 entity files both
  ways. The other 26 files (moon-of-saha to windward-range) are read by LW02; here only their header and identity lines
  are Grepped.
- **Templates:** `skills/ledger-schema-law/SKILL.md` 2.4 Location (lines 442-536) and 2.11 Registry entry (1120-1201).

## Read set done before the group

READ IN FULL: .claude/guardrails/_index.md (137 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-canon-scorecard.md (86 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-alca.md (66 lines)
READ IN FULL: .claude/guardrails/ledger/guardrail-ledger-schema-law.md (161 lines)
READ IN FULL: .claude/guardrails/ledger/guardrail-ledger-update-law.md (170 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-prohibited-creative-acts.md (46 lines)
READ IN FULL: .claude/commands/clean-slate.md (89 lines)
READ IN FULL: .claude/temp/run-canon-audit-protocol.md (256 lines)

## Per-file record (file by file, as read)

### _index.md (read first; cross-checks against the entity files follow below as they are read)
READ IN FULL: .claude/story-memory/ledger-worlds-location/_index.md (260 lines)
- Registry rows 36-116 = 81 rows; header says Total Entries 81 (52 entity files + 29 pointer rows): counted, agrees.
- All 52 entity files on disk have exactly one row of their own; 29 pointer rows point into another file.
- Lore Section Compliance Registry rows 206-257 = 52 rows, one per entity file: agrees with the 52 files.
- Residue Grep (Gate 2, Gate 1, as-built, rollback, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, Last Sync): no hit in the index.
- Forbidden realm vocabulary Grep over the whole folder: one hit, `sol-star-system.md:109`, inside the prohibition statement (lawful, LW02 group).
- Candidates noted while reading (to confirm file by file): Parent (L) column vs each file's Immediate Parent field;
  Last Updated cell vs each file header; Ledger Ver. cell vs each file header; Area Tier/CS%/TS%/faction cells vs each file.

### aerie-palace.md
- Header v1.6, Last Updated 2026-12-11, CS 80% TS 25%, controller Gale Kingdom: agree with index row 65.
- Cross-references verified: DIST-010, 011, 012, 014 exist and agree with the file (12 km ESE, an hour; four days from the post below Twinpost; ~480 km is DIST-013); `gale-kingdom-state.md`, `gale-kingdom-military.md` exist; Gudrun Nyland, Leif Bakke, Ranulf Skeld, Ragna Holm have rows in `ledger-character-side/_index.md`; `aeries.md` holds `B39-L13-DOWN-99` and `B39-L19-PLACE-02`; Chapter Spec 1.1.1.005 exists as `chapter-005-spec.md`.
- `Immediate Parent (file name): OPEN-AREA` (line 22) while line 16 says "Sub-location within Aerie Plateau" and index row 64 says the Palace is located on the Plateau (candidate for the Parent finding).
- No `Monster Kinds Present` line (lawful: the template says no existing file is backfilled).
- Events Log empty to its header; CBC block present and Registered 2026-10-18 (an author ruling, kept).
READ IN FULL: .claude/story-memory/ledger-worlds-location/aerie-palace.md (130 lines)

### ashford.md
- Header v1.0, Last Updated 2026-12-11; index row 45 says Last Updated 2026-10-05 (candidate: row date behind the file).
- Section 1 holds only Full Name, naming etymology, Containing Kingdom, Physical Description, Cultural Association: Common Name / Aliases, Part 13 Class Code, Part 13 Character, Sacred Ground Status, Special Zone Status, Historical Depth, Immediate Parent, Containing World, Containing Star System are missing; Section 2 lacks Distance, Ambient Energy Class, Dominant Affinity, CS%, TS%, Flora and Fauna; Section 3 lacks Contested Status; Section 5 lacks Schema, Depth Standard and Audit Hook lines; no Collective Behavior Code stub (candidate: thin-town-file schema finding, to compare with the other four town files).
- DIST-005 (Azorion to Ashford, NW about 210 km, Brackenhold frontier, cold river OPEN-AUTHOR) agrees with the file.
- Events Log empty to its header.
READ IN FULL: .claude/story-memory/ledger-worlds-location/ashford.md (68 lines)

### aerie-plateau.md
- Header v1.4, Last Updated 2026-12-11, CS 75% TS 30%, controller Gale Kingdom: agree with index row 64.
- `Immediate Parent (file name): OPEN-AREA` (line 22) while line 16 names "Sub-region of Central Highlands; sub-region of Gale Kingdom territory"; index Parent (L) is OPEN-AREA too (Parent finding candidate).
- No Collective Behavior Code stub (the file ends after Section 5) and no `Monster Kinds Present` line (the stub absence is a candidate for the CBC-stub finding; the Monster line is lawful).
- Cross-references verified: DIST-016 (Stirrup Ford to Aerie Palace, three days in the saddle by the north road) agrees; Ottar Haug, Knut Dahl and Hallgerd Vorn have rows in `ledger-character-side/_index.md`; the Kite Line has a row in `ledger-named-items/_index.md` (line 131). `lee-halt.md`, `highgale.md` and `windward-range.md` pointers are checked as those files are read.
READ IN FULL: .claude/story-memory/ledger-worlds-location/aerie-plateau.md (114 lines)

### azor-river.md
- Header v1.0, Last Updated 2026-12-11; index row 61 says Last Updated 2026-10-18 (row date behind the file; candidate).
- All five template sections, `Monster Kinds Present`, and the CBC stub ("Code Status: Not yet registered") are present; Immediate Parent `azure-sky-kingdom.md` agrees with index Parent (L).
- DIST-004 (Millbrook NNW about 60 km of Azorion) agrees; `ledger-people-society-affiliation/lyraen-river-compact.md` exists.
- Line 21 holds a naming-check note that says a search covered "the written Chapters and Area files under `projects/`": a dated provenance note about a past search; it steers nothing (Info at most).
- "not yet named on the page" (lines 6 and 10) is a story-start state (the river is not yet named in prose): lawful.
READ IN FULL: .claude/story-memory/ledger-worlds-location/azor-river.md (97 lines)

### azorion.md
- Header v1.2, Last Updated 2026-12-11, CS 70% TS 70%, Tier 4 Capital, controller Azure Sky Kingdom: agree with index row 42.
- `Immediate Parent (file name): OPEN-AREA` (line 24) while line 18 and the header say "within Sapphire Basin; within Azure Sky Kingdom" (Parent finding candidate); index Parent (L) OPEN-AREA.
- No `Monster Kinds Present` (lawful). CBC block Registered 2026-10-22 (author-accepted, plan record); Events Log empty; Section 5 axes 1-14 present.
- Cross-references verified: DIST-001, DIST-002, DIST-014 agree with Section 2; Corin Vale, Halric Mear, Brya Tull have side-index rows; `azure-sky-kingdom-state.md`, `azure-crafters-concord.md`, `nine-halls.md`, `aster-house.md`, `northern-accord-expeditionary-wing.md` exist; Chapter Spec 1.1.1.009 exists.
READ IN FULL: .claude/story-memory/ledger-worlds-location/azorion.md (205 lines)

### azure-sky-palace.md
- Header v1.0, Last Updated 2026-12-11, CS 70% TS 70%: agree with index row 67; row 67 section pointers (§5.5 to §5.8) match the file.
- `Immediate Parent (file name): OPEN-AREA` (line 22) while line 16 says "Sub-location within the Sapphire Basin capital; within Azure Sky Kingdom". Index row 69 (The Twin Courts Bridge, a row inside this file) has Parent (L) OPEN-AREA while rows 68, 70 and 71 name `azure-sky-palace.md` (Parent finding candidate).
- Cross-references verified: "about 480 km east" agrees with DIST-013; Ivo Lathram and Nessa Pryor have Tier D rows (side index lines 201-202); `B39-L16-PERMIT-99`, `B39-L13-BOUND-06`, `B39-L19-PLACE-02`, `B39-L19-SEAM-99`, `B39-L24-SESSION-99` exist in `varys.md`; `B39-L19-SEAM-07` exists in `varya.md`.
- CBC block Registered 2026-10-06 (author approval), `[DERIVED]` marks are in the index legend; Events Log empty.
READ IN FULL: .claude/story-memory/ledger-worlds-location/azure-sky-palace.md (205 lines)

### barley-halt.md
- Header v1.0, Last Updated 2026-12-12, Parent `azure-sky-kingdom.md`, Azure Sky ground: agree with index row 115.
- Template fields missing: Section 1 lacks Part 13 Character, Sacred Ground Status, Containing World, Containing Star System; Section 2 lacks Dominant Affinity Presence, CS%, TS% (candidate: template-fields finding).
- DIST-010 order of stops (Lee Halt day 1, Barley Halt evening of day 2, Gate day 3) agrees with lines 30-31; DIST-010 is the home of the journey.
- CBC block present, Code Status None by the author's ruling of 2026-10-31; the cited spec (`part-2/chapter-001-spec.md`) exists and holds section 5.0b and R5. Plan-name note (Author answer 2026-12-11) is a lawful plan record.
READ IN FULL: .claude/story-memory/ledger-worlds-location/barley-halt.md (73 lines)

### bellway.md
- Header v1.3, Last Updated 2026-12-11: agree with index row 77 (CBC None, the Part 2 Chapter 1 Spec R5).
- `Immediate Parent (file name): OPEN-AREA` (line 28) while the Location Tier line names Azorion (Parent finding candidate).
- Template fields missing: Section 1 lacks Part 13 Character, Sacred Ground Status, Containing World, Containing Star System; Section 2 lacks Travel Time, Ambient Energy Class, Dominant Affinity Presence, CS%, TS%; Section 3 lacks Contested Status (candidate: template-fields finding).
- Pointers verified: `azure-sky-palace.md` §1 (Twin Courts Bridge, one structure) agrees; Events Log empty; CBC block present.
READ IN FULL: .claude/story-memory/ledger-worlds-location/bellway.md (69 lines)

### bluecleft-mine.md
- Header v1.0, Last Updated 2026-12-11, tier, faction text: agree with index row 91, EXCEPT Parent (L): row 91 reads "OPEN-AREA (it stands at the top of the lower road)" while file line 23 names `azure-sky-kingdom.md` (AL-5 row-versus-file mismatch; candidate for the Parent finding).
- All template fields present, `Monster Kinds Present` present, CBC stub present (the one fully template-complete thin file so far).
- Calendar check: Phase Day 0 is `1246.12.27 / PD 0` (calendar ledger line 80), so 1246.12.8 is PD -19: the file's "1246.12.8 / PD -19" is correct. `redhaft-vanguard.md` exists. Ansel Roke (Tier C, side index line 148) and Davin Tarn, Jessa Lowe, Gareth Sefton, Wil Harker, Edric Gower, Hobb Marlow, Emmet Wicker, Perrin Lisle (lines 219-226) have rows.
READ IN FULL: .claude/story-memory/ledger-worlds-location/bluecleft-mine.md (90 lines)

### azure-sky-kingdom.md
- Header v1.0, Last Updated 2026-12-11, Tier 5 Kingdom, classification OPEN-AREA, controller: agree with index row 41. CS%/TS% are held by `ledger-worlds-kingdom-state/azure-sky-kingdom.md` Section 2 (70% and 70%): the index row's 70%/70% agrees with that owner.
- `Immediate Parent (file name): OPEN-AREA` (line 24) while line 20 names "Containing Continent: Nine Suns Continent (cross-ref: nine-suns-continent.md)" (Parent finding candidate).
- No Collective Behavior Code heading or stub for the kingdom as a whole (the file ends after §5.16; the only block is the hospital pointer at §5.16, which says it gives the kingdom no location-form code) (CBC-stub candidate). Section 1 has no explicit `Part 13 Character` line.
- Cross-references verified: `ledger-worlds-kingdom-state/brackenhold.md`, `azure-sky-kingdom.md` (kingdom-state) exist; `azure-sky-military.md`, `nine-halls.md`, `gale-kingdom-state.md`, `aster-house.md` exist; all eight hero files exist; "1246.12.8 / PD -19" agrees with `bluecleft-mine.md`; §5.1 north-west frontier, Ember Reach ridge, Azor and Southern Sea rulings agree with the index rows and with DIST-008, DIST-015 and DIST-C2.
- The index registry rows 92-94 (Kingdom Hospital, Ferry Landing, Hay Market Gate) point at §5.16, which exists and describes all three.
READ IN FULL: .claude/story-memory/ledger-worlds-location/azure-sky-kingdom.md (234 lines)

### central-highlands.md
- Header v1.0, Last Updated 2026-12-11, CS 70% TS 55%: CS/TS agree with index row 51; index row 51 Last Updated is 2026-10-05 (row behind the file; candidate).
- Section 1 lacks Part 13 Class Code, Special Zone Status, Historical Depth, Immediate Parent; Section 2 lacks Flora and Fauna; no CBC stub; Section 5 is a stub with its Schema/Depth/Hook lines (candidate: template-fields finding).
- AL-7: neighbours (Southern March south, Ember Reach west, Eastern Windward east, Northern Frozen Marches north via the Windward Range) agree with the sibling region files; "contains the Aerie Plateau" agrees with `aerie-plateau.md`.
READ IN FULL: .claude/story-memory/ledger-worlds-location/central-highlands.md (67 lines)

### eastern-windward.md
- Header v1.0, Last Updated 2026-12-11, CS 65% TS 45%: CS/TS agree with index row 54; index row Last Updated 2026-10-05 (candidate).
- Section 1 lacks Part 13 Class Code, Special Zone Status, Historical Depth, Immediate Parent; Section 2 lacks Flora and Fauna; no CBC stub (same pattern as central-highlands.md).
- Section 3 "Known Characters Present: King Aeries and Queen Aalia (Gale Kingdom — Long Coast portion)" while `aerie-palace.md` Section 3 places both as resident at the Aerie Palace (Info candidate: a sovereign listed for a region where the palace file says they live elsewhere; `central-highlands.md` lists them too).
- `Tempest Valleys` is named in `nine-suns-continent.md` (one hit) as the file says.
READ IN FULL: .claude/story-memory/ledger-worlds-location/eastern-windward.md (66 lines)

### ember-reach.md
- Header v1.0, Last Updated 2026-12-11, CS 60% TS 60%, controller Cindervast and other fire-polities: agree with index row 53 (incl. the §5.1 pointer and the 2026-12-11 date).
- `Immediate Parent (file name): OPEN-AREA` (line 22) while line 16 names "Sub-region of Nine Suns Continent (cross-ref: nine-suns-continent.md)" (Parent finding candidate). No CBC stub. Has Class Code, Special Zone, Historical Depth, Flora and Fauna.
- `ledger-worlds-kingdom-state/cindervast.md` exists; the ridge ruling of 2026-10-18 agrees with `azure-sky-kingdom.md` §5.1 and §5.8.
READ IN FULL: .claude/story-memory/ledger-worlds-location/ember-reach.md (75 lines)

### fallowfield.md
- Header v1.0, Last Updated 2026-12-11; index row 46 Last Updated 2026-10-05 (candidate).
- Thin file: Section 1 holds only Full Name, Containing Kingdom, Physical Description and Cultural Association; Section 2 holds only "Position: Not established"; Section 3 lacks Contested Status; Section 5 has no Schema/Depth/Audit Hook lines; no CBC stub (candidate: template-fields finding).
- Line 10: "Only what the prose established" while no prose is written (candidate: depth-standard residue finding, with ashford.md:10, farrowharbor.md:10, greyspan.md:10).
- DIST-006 (Azorion to Fallowfield SW about 120 km, "fallowfield.md Section 2 fixes none") agrees with "Position: Not established".
READ IN FULL: .claude/story-memory/ledger-worlds-location/fallowfield.md (61 lines)

### farrowharbor.md
- Header v1.0, Last Updated 2026-12-11; index row 48 Last Updated 2026-10-05 (candidate).
- Thin file (same shape as fallowfield.md). Line 10 "Only what the prose established" (depth-standard residue candidate). Line 19: "author-supplied at spec build, delivered in prose" is ambiguous provenance wording next to "pre-prose" on line 21 (Info).
- Cross-references verified: DIST-008 (Azorion to Farrowharbor S about 450 km), DIST-015 (Lyraen delta about 200 km east along the coast) agree with Section 2; `azure-sky-military.md` exists; Southern Sea ruling agrees with `azure-sky-kingdom.md` §5.1.
READ IN FULL: .claude/story-memory/ledger-worlds-location/farrowharbor.md (67 lines)

### gale-kingdom.md
- Header v1.0, Last Updated 2026-12-11, Tier 5 Kingdom: agree with index row 43; CS%/TS% are held by `ledger-worlds-kingdom-state/gale-kingdom.md` (75% and 45%): index 75%/45% agrees.
- `Immediate Parent (file name): OPEN-AREA` (line 24) while line 20 names "Containing Continent: Nine Suns Continent" (Parent finding candidate). No CBC heading or stub (file ends after §5.13) (CBC-stub candidate). No explicit `Part 13 Character` line.
- AL-7 verified: Festival of the Gale Ascent (Month 7, Day 8, PD 191) and Twin Oath (Month 5, Day 16, PD 138) match the calendar ledger Fixed Days rows (lines 137-138); the Stormbreak Foothills climb and the Aerie Plateau under the Range's eastern stretch match the author ruling quoted at `windward-range.md` line 71; Highgale 12 km ESE agrees with DIST-011; the Kite Line statement agrees with `aerie-plateau.md` §5.4.
- Line 73 "the Seam Road ... on Gale's northern frontier with Brackenhold (a plan fact)": `brackenhold.md` line 23 records the same plan fact and states that how a Brackenhold border with Gale sits on one map with the north-west ruling is not established, so the tension is declared in both files (no finding).
- Gunnar Stavik and Magnus Dalsen have rows (side index lines 66-67, Tier B).
READ IN FULL: .claude/story-memory/ledger-worlds-location/gale-kingdom.md (185 lines)

### greater-eastern-ocean.md
- Header v1.0, Last Updated 2026-12-11; index row 56 Last Updated 2026-10-05 (candidate). CS%/TS% "Not yet established" agrees with the index.
- Section 1 lacks Part 13 Class Code, Special Zone, Historical Depth, Immediate Parent; Section 2 lacks Flora and Fauna; no CBC stub (same shape as the other region stubs).
- "about 480 km east of the Azure Sky Palace platform" agrees with DIST-013.
READ IN FULL: .claude/story-memory/ledger-worlds-location/greater-eastern-ocean.md (66 lines)

### greyspan.md
- Header v1.0, Last Updated 2026-12-11; index row 47 Last Updated 2026-10-05 (candidate). Tier 2 Town and "near bank" controller agree.
- Thin file: Section 1 lacks Common Name/Aliases, Part 13 Character, Sacred Ground, Containing World, Containing Star System; Section 2 holds only Position and Flora and Fauna; Section 5 has no Schema/Depth/Audit lines; no CBC stub. `Immediate Parent: OPEN-AREA` (line 26) while Containing Kingdom is Azure Sky (Parent candidate). Line 10 "Only what the prose established" (depth-standard candidate).
- DIST-007 (Azorion to Greyspan ESE about 190 km; stretch of river OPEN-AREA) agrees with open item 1. The standing-exclusion paragraph names P30-L8 entities only inside a prohibition (lawful).
READ IN FULL: .claude/story-memory/ledger-worlds-location/greyspan.md (71 lines)

### greenhollow-cross.md
- Header v1.2, Last Updated 2026-12-11, Tier 1 Village, Parent `azure-sky-kingdom.md`, Azure Sky controller: agree with index row 81 and the pointer rows 83-86 (Hedge Well, Alder Bridge, Longsaw Mill, Rowantree Inn all described at §5.8).
- Template complete (all 13 Section 1 fields, all Section 2 fields with `Monster Kinds Present`, Section 3, Events Log, Section 5, CBC block "None, by the author's ruling of 2026-10-06").
- Cross-references verified: the six levels in line 20 (Yestin Hocking Senior 6 Mid, Selyf Chenoweth Senior 4 Mid, Morwenna Keast Senior 3 Low, Jory Michell Senior 2 Low, Enyd Carrow and Uthno Nancarrow Senior 1 Low) agree with the side-index realm tokens (`RLM-SENIOR-...`); all 27 named villagers have rows in `ledger-character-side/_index.md`; the six Skyvein Kinds (Gloam Wolf, Hart Bear, Hook Wing, Bone Fox, Wood Raven, Crag Buck) are in `ledger-character-monster/_index.md` (lines 66-71); `ledger-worlds-travel/alder-bridge.md` exists; Chapter Specs 1.1.1.002 and 1.1.1.006 exist.
- No residue: spec references are plan references; "the ledger governs from here" (line 10) is a rule.
READ IN FULL: .claude/story-memory/ledger-worlds-location/greenhollow-cross.md (287 lines)

### hammer-and-hilt-gate.md
- Header v1.2, Last Updated 2026-12-11: agree with index row 76. `Immediate Parent (file name): OPEN-AREA` (line 23) while line 4 and line 16 name Azorion (Parent finding candidate); index Parent (L) OPEN-AREA.
- Template fields missing: Section 1 lacks Part 13 Character, Sacred Ground Status, Containing World, Containing Star System; Section 2 lacks Travel Time, Ambient Energy Class, Dominant Affinity, CS%, TS%; Section 3 lacks Contested Status (template-fields candidate).
- CBC block Registered 2026-10-22 (author-accepted); the line "Nothing of the Gate in use is yet on a page" is true at story start (lawful).
- Halric Mear and Brya Tull: side-index rows 144-145 (Tier C) agree with Section 3 and with `azorion.md`.
READ IN FULL: .claude/story-memory/ledger-worlds-location/hammer-and-hilt-gate.md (83 lines)

### highgale.md
- Header v1.5, Last Updated 2026-12-11, Tier 4 Capital, Parent `aerie-plateau.md`, controller Gale Kingdom: agree with index row 66 (including the CBC "None, reconfirmed 2026-10-22" text).
- Template complete (13 Section 1 fields, Section 2 with `Monster Kinds Present`, Section 3, Events Log, Section 5, CBC block).
- Cross-references verified: DIST-011 (12 km ESE, an hour) and DIST-014 (four days) agree with Sections 2 and 5.1; the eight districts of §5.3 match the index row 66 list; Gunnar Stavik has a side row; the Manual Ledger IDs quoted at line 21 (`CMV-ELI-WND-003-11`, `MAN-SIG-KUK-011`, `MAN-SIG-TON-011`, `MAN-SIG-CLB-012`) exist in `ledger-manuals/`.
- Line 21 and line 93 are dated records of naming scans (they mention searching "the written Chapters and Area files"); they steer nothing (Info at most, same as azor-river.md line 21). Line 89 "Not yet written" is a story-start state (lawful).
READ IN FULL: .claude/story-memory/ledger-worlds-location/highgale.md (135 lines)

### lee-halt.md
- Header v1.0, Last Updated 2026-12-12, Parent `gale-kingdom.md`, Gale ground: agree with index row 114.
- Template fields missing: Section 1 lacks Part 13 Character, Sacred Ground Status, Containing World, Containing Star System; Section 2 lacks Dominant Affinity Presence, CS%, TS% (template-fields candidate; same shape as barley-halt.md).
- DIST-010 first-day stop agrees with line 30; `aerie-plateau.md` §5.1 does name the Stormbreak Foothills as line 22 says; `aerie-plateau.md` §5.6 and this file agree that no note of the masts is heard at the halt. CBC block "None, by the author's ruling (2026-10-31)" present; plan-name note is a lawful plan record.
READ IN FULL: .claude/story-memory/ledger-worlds-location/lee-halt.md (71 lines)

### long-coast.md
- Header v1.0, Last Updated 2026-12-11, CS 65% TS 40%: CS/TS agree with index row 63; index row Last Updated 2026-10-05 (candidate).
- Section 1 lacks Part 13 Class Code, Special Zone, Historical Depth, Immediate Parent (line 16 names "Sub-region of Eastern Windward"); Section 2 lacks Flora and Fauna; no CBC stub (region/coast shape).
- Verified: DIST-012 and DIST-013 exist and agree (about 480 km east of the palace platform); `gale-kingdom.md` §5.13 holds the Silent Tower; `nine-suns-continent.md` holds a storm-concentration statement (one hit).
READ IN FULL: .claude/story-memory/ledger-worlds-location/long-coast.md (64 lines)

### lower-road.md
- Header v1.0, Last Updated 2026-12-11, Parent `azure-sky-kingdom.md`, patrol-post controller: agree with index row 87; rows 88-90 (Lower Ford, Last Toll-House, Relay Hut) match §5.3, §5.4, §5.5 (their own Last Updated cells, 2026-12-11, 2026-10-17, 2026-10-17, are per-feature dates and are not a finding).
- Template complete (all Section 1 and Section 2 fields incl. `Monster Kinds Present`, CBC stub present). "1246.12.8 / PD -19" is a correct calendar pair (see bluecleft-mine.md). The raid and the clamp are pre-story backstory facts (descriptive facts: kept).
- Verified: Elowen Tregear and Bastion Crowe have side rows; Ossian Kade has side rows; `azure-sky-military.md` and `redhaft-vanguard.md` exist; `Skyveil` is in `ledger-named-items/_index.md` (line 125); Brackenhold-across-the-ford agrees with `azure-sky-kingdom.md` §5.1 and index row 95.
READ IN FULL: .claude/story-memory/ledger-worlds-location/lower-road.md (115 lines)

### lyraen-river.md
- Header v1.1, Last Updated 2026-12-11: agree with index row 60 (including the §5.2 description of the bridge, the near-end customs table and the far-end toll house).
- Section 1 lacks Part 13 Class Code, Special Zone, Historical Depth, Immediate Parent; Section 2 lacks Flora and Fauna; no CBC stub (waterway shape; Parent column of index row 60 is OPEN-AREA).
- Verified: `ledger-worlds-kingdom-state/saltmere.md` and `ironshore.md` exist; the course ruling agrees with DIST-015; the Azor tributary text agrees with `azor-river.md`; the Gullrock paragraph (§5.2: "at story start the wire has not reached it", Year 1247 Sorvelle) agrees with `ledger-worlds-travel/gullrock.md` lines 17, 25, 33, 52 and index row 113; the road order (Gale-side near end, Azure Sky far end, barley beyond) agrees with `barley-halt.md` and DIST-010; `Hourline` is in the named-items register (line 128).
READ IN FULL: .claude/story-memory/ledger-worlds-location/lyraen-river.md (87 lines)

### millbrook.md
- Header v1.0, Last Updated 2026-12-11; index row 44 Last Updated 2026-10-05 (candidate). Tier 2 Town and controller agree.
- Thin file: Section 1 holds Full Name, Aliases, Containing Kingdom, Physical Description, Cultural Association; Section 2 holds Position and one Distance/travel line; Section 3 lacks Contested Status; Section 5 has no Schema/Depth/Audit lines (axes 13 and 14 are at 5.3 and 5.4); the CBC stub IS present ("Code Status: Not yet registered") (template-fields candidate).
- Residue wording: line 10 "Populated to the full extent of what the prose established"; line 50 "the reason the town entered the story at all ... established through a sergeant's leave arithmetic rather than through description" (candidate: depth-standard/established-in-prose residue finding with ashford.md:10, fallowfield.md:10, farrowharbor.md:10, greyspan.md:10).
- DIST-004 (Azorion to Millbrook NNW about 60 km, the Azor) agrees with Position; the Azor ruling agrees with `azor-river.md`.
READ IN FULL: .claude/story-memory/ledger-worlds-location/millbrook.md (75 lines)

## All 26 entity files of the group read in full (see the READ IN FULL lines above); index read in full.

<!-- LOG-ANCHOR: append further per-file records above this line -->

## Mechanical sweeps and cross-checks (results)

- **AL-6 forbidden realm vocabulary.** Case-insensitive Grep of the whole folder for all ten terms: one hit, `sol-star-system.md:109`, inside that file's required "Forbidden Realm Vocabulary" statement (a prohibition list, lawful; LW02 group). No hit in my 26 files or the index.
- **Clean-slate residue tokens** (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`, `written Area`, `written prose`, `so far`): no hit in the index or in my 26 files that records written prose, except the wording items under F06 and F08 below. Lawful hits judged: "not yet established in prose" (no prose exists), "not yet named on the page" (`azor-river.md:6,10`), "Nothing of the Gate in use is yet on a page" (`hammer-and-hilt-gate.md:65`), "no written prose shows it" in the plan-name notes (`barley-halt.md:17`, `lee-halt.md:17`), and spec references used as plan references (`Chapter Spec 1.1.1.00N`, all of which exist on disk). One residue token hit in the other group: `skyvein-forest.md:116` ("the Gate 1 of the Area that first writes it", a rule about a future gate, lawful).
- **Index integrity.** 81 registry rows (lines 36-116) = header `Total Entries: 81`; every registry line has exactly 12 cells (Grep count 83 = 81 rows + header + separator); 52 entity files on disk, each with exactly one row of its own; 29 pointer rows (81 - 52) resolve to existing targets and each described subject is present in its target (Sword Court and Twin Courts Bridge and The Table Room in `azure-sky-palace.md`; Lowfield, Wagonyard, Accord Hall in `azorion.md` Section 3; Hedge Well, Alder Bridge, Longsaw Mill, Rowantree Inn in `greenhollow-cross.md` §5.8; Lower Ford, Last Toll-House, Relay Hut in `lower-road.md` §5.3-5.5; Kingdom Hospital, Ferry Landing, Hay Market Gate in `azure-sky-kingdom.md` §5.16; nine Academy halls in `sapphire-ascent-academy.md`; Mule Stair in `seam-road.md`; Shalegate Pass in `windward-range.md` §5.5; Brackenhold in `ledger-worlds-kingdom-state/brackenhold.md`; Gullrock in `ledger-worlds-travel/gullrock.md`). The header's prose count of pointer rows (2+9+2+4+3+3+1+3+1+1 = 29) agrees.
- **Lore Section Compliance Registry.** 52 rows = 52 files; each lore status word and section list for the 26 files I read matches the file (millbrook open items 5.2 and axes 13/14 at 5.3/5.4; aerie-plateau §5.1-§5.6; aerie-palace §5.1-§5.5; azorion §5.1-§5.15; lower-road, bluecleft-mine, highgale, greenhollow-cross and the rest agree), except two version labels (F01).
- **Row versus file, `Ledger Ver.`:** agrees for every row with a version (52 files). **`Last Updated (L)`:** lags the file header in 22 rows (F01). **CS%/TS%:** agree with the file or with the kingdom-state owner for all 52 files (checked: aerie-palace 80/25, aerie-plateau 75/30, azorion 70/70, azure-sky-palace 70/70, azure-sky-kingdom 70/70 and gale-kingdom 75/45 via `ledger-worlds-kingdom-state`, central-highlands 70/55, eastern-windward 65/45, ember-reach 60/60, long-coast 65/40, and for LW02 files: saha 65/65, moon-of-saha 90/10, nine-suns 60/60, sol 55/60, southern-march 45/65, sapphire-basin 70/70, windward-range 70/45, windward-pass TS 40). **`First Area Appearance`:** "Not yet established" in all 52 files and all rows (story-start state).
- **Events Logs:** Section 4 of all 26 files is empty to its table header. **Active Travel Records:** one row "No active travel at story start" (lawful). **Current Character Position Registry:** the 8 heroes, 2 Tier B villains and 9 Tier A side characters all exist in their ledgers at the stated tier (side index lines 41-49, villain index lines 41-42, hero folder 8 files); all positions read OPEN-AREA or plan baseline (story-start state).
- **AL-7 distances.** Every distance or journey time in my 26 files was compared with `ledger-worlds-distance/_index.md`: DIST-001, 002, 004, 005, 006, 007, 008, 010, 011, 012, 013, 014, 015, 016 and C1/C2 agree with the places that cite them (12 km ESE and an hour to Highgale; four days post-to-Highgale; three days foot post-to-Gate; three days palace-to-Gate by carriage with Lee Halt, Gullrock, Barley Halt as stops; Millbrook NNW 60 km on the Azor; Ashford NW 210 km on the Brackenhold frontier; Farrowharbor S 450 km and the delta 200 km east; 480 km to the Long Coast; Stirrup Ford three days in the saddle). No file states a figure the distance ledger contradicts. Triangle check: Azorion to Twinpost 65 km NNE, Azorion to Aerie Palace 255 km ENE gives about 214 km Twinpost to Palace, agreeing with DIST-014 (210 km, E).
- **AL-7 calendar.** Phase Day 0 = `1246.12.27 / PD 0` (calendar ledger line 80), so `1246.12.8 / PD -19` (used in bluecleft-mine, lower-road, azure-sky-kingdom, index row 87) is correct; the Chapter 004 spec's "twenty-one days before Day 2" agrees. Festival days in `azure-sky-kingdom.md` §5.4 (Month 5 Day 16, PD 138) and `gale-kingdom.md` §5.4 (Month 7 Day 8, PD 191) match the calendar Fixed Days table (lines 137-138). Season statements agree with the calendar (Day 1 is the first day of spring).
- **AL-7 parents, regions, neighbours.** Containing World and Star System lines point at `saha.md` and `sol-star-system.md` (exist). Region files agree with one another (Central Highlands bounded by Southern March, Ember Reach, Eastern Windward, Northern Frozen Marches; contains the Aerie Plateau; Gale Long Coast in Eastern Windward). Part 13 tier names used (Tier 1 Village, 2 Town, 4 Capital, 5 Kingdom, 7 World, 8 Star System) match `worlds-location-law` Area 2.1. The Brackenhold-on-Gale-frontier tension is declared in both `gale-kingdom.md:73` and `brackenhold.md:23` (no finding).
- **Pointers verified (cross-ledger).** Faction files `gale-kingdom-state`, `gale-kingdom-military`, `azure-sky-kingdom-state`, `azure-sky-military`, `azure-crafters-concord`, `nine-halls`, `aster-house`, `northern-accord-expeditionary-wing`, `redhaft-vanguard`, `lyraen-river-compact` exist; section anchors checked: azure-sky-kingdom-state §7.2, 7.3, 7.4, 7.8, 7.11; gale-kingdom-state §7.3, 7.4; gale-kingdom-military §6.5; nine-halls §6.1 and §6.1a; azure-crafters-concord §6.1; northern-accord-expeditionary-wing §6.7; nine-suns-continent §5.1, 5.6, 5.7, 5.11; skyvein-forest §5.5, 5.9, 5.10, 5.14, 5.15; windward-range §5.1, 5.5; sapphire-ascent-academy §5.7; varys.md and aeries.md §11.1 and §11.5; the hero codes cited exist in `varys.md`, `varya.md`, `aeries.md`. Side-index rows exist for every person named (about 60 names checked). The six Skyvein Kinds are in the monster Kind Registry. Named items `Kite Line`, `Skyveil`, `Hourline`, `Thornweft` are in `ledger-named-items/_index.md`. Manual Ledger IDs quoted at `highgale.md:21` exist. Dangling pointers: F05 only.
- **Template compliance matrix** (Section 1 = 13 fields, Section 2 = 7 fields, Section 3 = 3 fields, Section 5 header lines, CBC block). Complete in Sections 1-5: aerie-palace, aerie-plateau, azor-river, azorion, azure-sky-palace, bluecleft-mine, ember-reach, greenhollow-cross, highgale, lower-road (10). Missing fields: barley-halt, lee-halt (S1: Part 13 Character, Sacred Ground, Containing World, Containing Star System; S2: Dominant Affinity, CS%, TS%); bellway, hammer-and-hilt-gate (the same S1 four, S2 Travel/Ambient/Affinity/CS/TS, S3 Contested Status); ashford, fallowfield, farrowharbor, greyspan, millbrook (thin: S1 holds 4-5 fields, S2 one or two lines, S5 without Schema/Depth/Audit lines); central-highlands, eastern-windward, greater-eastern-ocean, long-coast, lyraen-river (S1 lacks Class Code, Special Zone, Historical Depth, Immediate Parent; S2 lacks Flora and Fauna) (14 files). azure-sky-kingdom and gale-kingdom carry "Part 13 Kingdom Class" in place of a `Part 13 Character` line (counted as equivalent). `Monster Kinds Present` is present in 7 of 26 (azor-river, barley-halt, bluecleft-mine, greenhollow-cross, highgale, lee-halt, lower-road) and absent from 19: lawful, the template says no existing file is backfilled.
- **Tool note.** One `files_with_matches` Grep over `story-memory/` (word "pause") returned file names from `session-log/` because my glob exclusion did not apply; no session-log file was opened or read.

## Findings

**LW01-F01 | Minor | category 7 (AL-5) | `.claude/story-memory/ledger-worlds-location/_index.md:44` | STRUCTURAL: no**
- Evidence: `| Millbrook | OPEN-AREA | Not yet established | millbrook.md | Active — see millbrook.md | 2026-10-05 |` against `millbrook.md:7` `**Last Updated:** 2026-12-11`.
- What is wrong: the `Last Updated (L)` cell of 22 of the 52 entity rows is older than the entity file's own `Last Updated` header (the file headers were moved to 2026-12-11 or 2026-12-12, the rows were not). Nothing steers on the cell; the registry is Living and is expected to equal the file.
- Also at (my group): rows 45 Ashford, 46 Fallowfield, 47 Greyspan, 48 Farrowharbor, 51 Central Highlands, 54 Eastern Windward, 56 Greater Eastern Ocean, 61 The Azor (2026-10-18), 63 Long Coast (all 2026-10-05 against 2026-12-11). Also at (files read by LW02, rows owned here): rows 37 Saha, 38 Moon of Saha, 39 Nivalis, 49 Saltmarsh, 52 Southern March, 55 Northern Frozen Marches, 57 Southern Sea, 58 Western Reach, 59 Northern Ice, 72 Sapphire Basin (2026-10-05), 97 Sapphire Ascent Academy (2026-10-21), 62 Windward Range (row 2026-12-11, file 2026-12-12). Also two Lore registry version labels: `_index.md:212` `azorion.md ... POPULATED (v1.0;` against file v1.2, and `_index.md:244` `greenhollow-cross.md ... PARTIAL (v1.1;` against file v1.2.
- Severity reason: a date cell that steers nothing; Minor.

**LW01-F02 | Minor | category 7 (AL-5) | `_index.md:91` | STRUCTURAL: no**
- Evidence: row 91 Parent (L) reads `OPEN-AREA (it stands at the top of the lower road)` while `bluecleft-mine.md:23` reads `azure-sky-kingdom.md: the hills of Azure Sky's north-western frontier`.
- What is wrong: the Parent (L) column and the Immediate Parent field were not kept in step with each other or filled where the container is already stated. (a) Row 91 disagrees with its file. (b) Row 69 The Twin Courts Bridge reads `OPEN-AREA` while its sibling rows 68, 70, 71 and 116 name `azure-sky-palace.md`. (c) Row 95 Brackenhold holds a prose sentence, not a file pointer (template 2.4: "the file named in the entry's Immediate Parent field"). (d) Ten files leave `Immediate Parent (file name)` as `OPEN-AREA` although the same file names the container, and their rows carry OPEN-AREA too: `aerie-palace.md:22` (line 16 "Sub-location within Aerie Plateau"), `aerie-plateau.md:22` (line 16, Central Highlands), `azorion.md:24` (line 18, Sapphire Basin), `azure-sky-kingdom.md:24` (line 20, Nine Suns Continent), `azure-sky-palace.md:22` (line 16, Sapphire Basin capital), `bellway.md:28` (line 4, Azorion), `ember-reach.md:22` (line 16, Nine Suns Continent), `gale-kingdom.md:24` (line 20, Nine Suns Continent), `greyspan.md:26` (line 20, Azure Sky Kingdom), `hammer-and-hilt-gate.md:23` (line 4, Azorion); rows 64, 65, 42, 41, 67, 77, 53, 43, 47, 76. The same pattern holds for six LW02 files whose Immediate Parent line reads OPEN-AREA (nine-suns-continent.md:23, sapphire-basin.md:22, southern-march.md:22, stonemill-crossing.md:22, twinpost.md:23, windward-pass.md:22; I did not read their bodies here).
- Severity reason: a derived pointer column; the tree can be walked from the other fields; Minor.

**LW01-F03 | Minor | category 7 (AL-4) | `barley-halt.md:16-33` | STRUCTURAL: no**
- Evidence: Section 1 ends `**Cultural Association (Part 25):** Not established.` with no `Part 13 Character`, `Sacred Ground Status`, `Containing World` or `Containing Star System` line; Section 2 has no `Dominant Affinity Presence`, `Cultivation Synergy %` or `Technology Synergy %` line.
- What is wrong: 14 of the 26 files omit template fields of Part 37 Area 2.4 (matrix in the sweep section above). `barley-halt.md` and `lee-halt.md` were made on 2026-12-12, so for them the fields were absent at creation. The five thin town files (ashford, fallowfield, farrowharbor, greyspan, millbrook) carry 4-5 of the 13 Section 1 fields and no Section 5 header lines. The schema-law guardrail says a missing field is added, `OPEN-AREA`, when the entity is next touched.
- Also at: lee-halt.md, bellway.md, hammer-and-hilt-gate.md, ashford.md, fallowfield.md, farrowharbor.md, greyspan.md, millbrook.md, central-highlands.md, eastern-windward.md, greater-eastern-ocean.md, long-coast.md, lyraen-river.md.
- Severity reason: between Minor and Major (the scorecard names ledger schema drift as Major); taken as Minor because the guardrail itself allows the field to be added at the next touch and every absent field would read open to the Pre-Write Ledger Check.

**LW01-F04 | Minor | category 7 (AL-4) | `aerie-plateau.md:111-113` | STRUCTURAL: no**
- Evidence: the file ends `[Further lore subsections to be populated as prose evidence accumulates — founding history, Oath-Voices tradition]` then `---`; it has no `## Collective Behavior Code (Part 39 Layer L19) (B/L)` heading.
- What is wrong: Part 37 Area 2.4 requires the empty stub (`**Code Status:** Not yet registered`) to be inserted when a location file is first populated, so that Part 39 Layer L19-PLACE has a block to bind to. 13 of my 26 files lack the heading: aerie-plateau, ashford, azure-sky-kingdom, central-highlands, eastern-windward, ember-reach, fallowfield, farrowharbor, gale-kingdom, greater-eastern-ocean, greyspan, long-coast, lyraen-river. Folder-wide 28 of 52 files lack it (the other 15 are in LW02's group: moon-of-saha, nine-suns-continent, nivalis, northern-frozen-marches, northern-ice, olympus, saha, saltmarsh, sapphire-basin, sol-star-system, southern-march, southern-sea, western-reach, windward-pass, windward-range). `azure-sky-kingdom.md` §5.16 says its hospital pointer "gives the kingdom as a whole no location-form code".
- Severity reason: the stub is inert until a scene seats two named people there; the Pre-Write check would find no block and ask; Minor (the author may instead rule older region and town files exempt, which is a decision, not a fix).

**LW01-F05 | Minor | category 7 (AL-5, scrub damage) | `aerie-palace.md:101` | STRUCTURAL: no**
- Evidence: `The custom is recorded at `ledger-people-society-faction/gale-kingdom-state.md`, Section 6.` Section 6 of that file (line 70) is `## Section 6 — Events Log (L)` with an empty table, and the file holds no word on the pause.
- What is wrong: the pointer lands on an Events Log the clean-slate scrub emptied. The custom itself is kept in `aerie-palace.md:91` ("a short pause means the word is easy, and a long one means it will never be taken back"), so no fact is lost; only the pointer is dead.
- Also at: `lower-road.md:48` `(the Skysworn's, by `ledger-people-society-faction/azure-sky-military.md`, Section 5)`; Section 5 there (line 97) is the empty `Events Log (L)`, and Captain Elowen Tregear is held in Section 3 (line 71).
- Severity reason: a broken reference (scorecard: Major) whose facts survive in the citing files; Minor.

**LW01-F06 | Minor | category 7 (clean-slate residue) | `ashford.md:10` | STRUCTURAL: no**
- Evidence: `> **Depth standard: Proportionality Exception.** Only what the prose established.`
- What is wrong: the depth-standard line says the entry holds only what written prose established, and no prose exists; the facts themselves are author-authored plan facts (the same files call them "author-authored, pre-prose"). clean-slate rule: where a ledger says something was established by a Chapter that no longer exists, keep the fact and drop the claim that it was shown.
- Also at: `fallowfield.md:10`, `farrowharbor.md:10`, `greyspan.md:10`, `millbrook.md:10` ("Populated to the full extent of what the prose established and no further") and `millbrook.md:50` ("established through a sergeant's leave arithmetic rather than through description"); in LW02's group `saltmarsh.md:10`.
- Severity reason: a leftover provenance claim that steers nothing; Minor.

**LW01-F07 | Info | category 7 (AL-5) | `_index.md:15` | STRUCTURAL: no**
- Evidence: `showing the current canonical location of all major characters (hero, villain, Tier A side characters)`; the villain index has `The Veiled Party | Villain — Tier A (Part 18)` (line 43) and `Osgar Brack | Villain — tier unmapped (Part 18)` (line 53); neither has a row in the Current Character Position Registry (rows 132-149).
- Observation: all 19 rows read OPEN-AREA or plan baseline, so nothing is wrongly located; the author may want the two villains added or the scope line narrowed. Not scored.

**LW01-F08 | Info | category 7 | `azor-river.md:21` | STRUCTURAL: no**
- Evidence: `of the written Chapters and Area files under `projects/`, and of the rest of `.claude/``.
- Observation: dated records of naming-collision scans (also `highgale.md:21` and `highgale.md:93`) say the scan covered written Chapters and Area files. The result (no collision) stays true; the sentence steers nothing. Not scored.

**LW01-F09 | Info | category 7 (AL-5) | `eastern-windward.md:46` | STRUCTURAL: no**
- Evidence: `King Aeries and Queen Aalia (Gale Kingdom — Long Coast portion)` against `aerie-palace.md:48` `King Aeries and Queen Aalia (both resident)`.
- Observation: the region file lists the sovereigns as known characters of the Long Coast portion while the palace file seats both at the Aerie Palace (Central Highlands). Read loosely as "the kingdom's rulers", but the two lines can be read as two places. Not scored.

**LW01-F10 | Info | category 7 (AL-4) | `_index.md:34` | STRUCTURAL: no**
- Evidence: header `| Area Tier | CS% | TS% | Controlling Faction | Ledger Ver. | Parent (L) |`; only `Parent (L)` carries a B or L mark.
- Observation: template 2.11 says the Baseline or Living mark of the registry's columns sits in the header row; the six mandatory columns are marked, the five other extra columns are not. Not scored.

**LW01-F11 | Info | category 7 (AL-4) | 19 of 26 files | STRUCTURAL: no**
- Observation: `Monster Kinds Present (Part 40)` is absent from 19 of my 26 files. Template 2.4 says the line is added when a file is next touched and that no existing file is backfilled, so this is lawful and no action is owed. Not scored.

## FOR ANOTHER INSTANCE

- `ledger-character-side/_index.md:148` (Ansel Roke) and `:222` (Perrin Lisle): Current Condition reads `none recorded at story start`, while the plan's story-start state has both wounded (`chapter-004-spec.md:27` "Ansel Roke lives, badly cut, his wound not taking to mending"; the raid is PD -19, `chapter-004-spec.md:107`; `azure-sky-kingdom.md:219` and index row 92 say both "lie badly hurt"). The plan then has the clerk die the night before Day 2 (a scheduled change, correctly kept out of the ledgers). Possible clean-slate over-reach on the two Current Condition cells (LS lane).
- `saltmarsh.md:10` (LW02): the same "Only what the prose established" wording as F06.
- No other problem seen outside my group.

## Counts

Critical 0 | Major 0 | Minor 6 | Info 5.

## NOT READ

None. All 27 files of the group (the index and 26 entity files) were read from first line to last; the 26 other entity files were touched only by header, identity, parent, CS%/TS%, Code Status and residue Greps, as the protocol sets.

## Supporting reads (targeted, in full or by passage)

`skills/ledger-schema-law/SKILL.md` lines 58-65, 442-536, 1120-1201; `ledger-worlds-distance/_index.md` lines 55-84; `ledger-worlds-calendar/_index.md` lines 74-86 and 128-141; `ledger-character-villain/_index.md` lines 36-64; `ledger-character-side/_index.md` lines 148 and 222; `ledger-people-society-faction/gale-kingdom-state.md` lines 62-77; `azure-sky-military.md` lines 94-105; `chapter-004-spec.md` lines 774-777; plus the Greps named above.
