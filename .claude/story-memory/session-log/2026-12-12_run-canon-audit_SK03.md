# /run-canon-audit 2026-12-12: instance SK03 log

- Instance: SK03
- Lane: CCIA and ALCA rule-facing (read-only; no audited file was edited)
- Category: 1 (Skills)
- Date: 2026-12-12
- File group: `E:\Code\saga-repo\.claude\skills\technology-scale-law\SKILL.md` (Part 8, Technology Scale Law)
- Manifest rows: `canon-manifest/skill-index.json` lines 966 to 1296
- Guardrails read first: `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`
- Protocol read in full: `.claude/temp/run-canon-audit-protocol.md` (257 lines)

## Status

COMPLETE. 1 of 1 file read in full. Nothing unread.

READ IN FULL: E:\Code\saga-repo\.claude\skills\technology-scale-law\SKILL.md (2728 lines; read in eight chunks, 1-350, 351-700, 701-1050, 1051-1400, 1401-1750, 1751-2100, 2101-2450, 2451-2728)

## Counts

Critical 0 · Major 0 · Minor 16 (15 charged to category 1, 1 charged to category 3) · Info 13

## What was checked and how

- AL-6 sweep: Grep of the whole file for Nascent, Foundation Establishment, Qi Condensation, Golden Core, Spirit Severing, Dao Seeking, Mahayana, Tribulation Transcendence, Eternal Life, Immortal Ascension (case-insensitive): 0 hits. The other hits for "Foundation" are the plain word (Foundational Principles) and "Core Formation" is a Part 7 realm name. Clean.
- Frontmatter: `name: technology-scale-law` equals the folder name; description matches what Part 8 governs (checked against every Area).
- Numbering: Areas 1-29, 31-34, 36-39 present (37 Areas); 30 and 35 unused and declared at line 23; Area 7 holds only 7.4 and says so (line 988). No duplicate or missing Area or Rule number inside the Part (Rules 4.1.x, 5.1.x, 6.1.x, 6.3.x, 6.4.x, 7.4.x, 8.1.x, 8.2.x, 10.1.x, 11.1.x, 12.1.x to 12.3.x, 15.1.1 to 15.14.5, 17.1.x, 23.1.1, 28.1.x, 29.1.x, 29.2.x all continuous).
- AL-9 skill-index.json rows 966-1296: skill_id, part 8, domain `technology`, title "Technology Scale Law" (= H1), output_path (exists), area_count 37 (= 37 `## Area` headings). All 37 Area titles equal the headings. All 37 `line_count` values equal the distance between heading lines (checked one by one, e.g. Area 2 = 75 to 501 = 426, Area 39 = 2703 to 2728 = 25). `related`: 10 edges, all on Area 1, all to `cultivation-combat-and-fight-law` Areas 1-10, relation HARD; that skill has 16 Areas so every target exists; they mirror dependency-graph.json lines 52-56.
- dependency-graph.json for Part 8: Part 8 is authority in 8 edges (dependents 5, 6, 7, 16, 31, 32, 33, 37; lines 52, 94, 108, 220, 507, 556, 577, 619) and dependent in 2 (authority 33 at line 122; authority 1 at line 801). See F17 and Info I8.
- domain-map.json for Part 8 (lines 50-55): "Technology Scale", tier 1, sub_domains "Technology tier system (Tiers 1-20), Type 8 domain levels, weapon tier source". See Info I7.
- Cross-Part citations: about 135 distinct cited targets were located by Grep or targeted Read in the cited skill, guardrail, command or ledger (every Part cited, every numbered Rule or Law cited: Part 3 Rule 1.7.3, Part 12 Rule 2.2.3, Part 18 Rule 18.4.1.3, Part 33 Rule 33.4.1, P9-4, P13-8, P14-FTL-1 to 4, P24-ITC4-2, P28-2; Part 31 Areas 2.3, 3.1, 3.2, 5, 7.3, 8, 9, 9.1, 9.2, 9.3, 10, 10.1, 10.2, 12, 13, 13.1, 13.2, 13.3, 15, 17, 19.2; Parts 3, 4, 5, 7, 9, 10, 11, 13, 14, 15, 16, 21, 22, 23, 24, 25, 29, 30, 32, 33 sub-Areas; C-10, C-13, C-19; FC-2, FC-3, FC-13; AL-6, AL-7; `sol-star-system.md`, `ledger-technology-weapon`, both kingdom-state ledgers, continent ledger section 5.6, Part 37 character Section 2). Every locator exists. For about 40 of them the claim was also compared with the target's text. Six claims do not match their target (F06 three claims, F08 two claims, F05 one claim); they are findings below.
- Skill-owned counts checked against disk: Part 13 Areas 1-27, Part 14 Areas 1-17, Part 15 Areas 1-20, Part 21 Areas 1-22, Part 22 Areas 1-30, Part 25 Areas 1-29 (all equal manifest area_count); 19 transitions in 17 rows (Part 9 Area 4.2 has 17 rows); 50 affinity types (Part 4 Area 1.3); five paradigm bands (Part 15). Agree.

## Findings

### SK03-F01 | Minor | category 1 | STRUCTURAL: yes
File: `.claude/skills/technology-scale-law/SKILL.md` line 9
Evidence: "Domain Authority — Parts 2–27, 30–33, 35, 37–38 and 40 to 42"
Wrong: the Tier 1 list is stale. `guardrails/authority/guardrail-authority-tier-system.md` line 41 reads "Parts 2–27, 30–33, 35, 37–38 and 40 to 45" (Parts 43, 44 and 45 are Tier 1). AL-3 stale count. Harmless to output.
Also at: `skills/ledger-schema-law/SKILL.md:22`, `skills/narration-novel-macro-story-law/SKILL.md:9`, `skills/technology-growth-law/SKILL.md:9` (same sentence, found by Grep "and 40 to 4"; other skills may phrase it differently).

### SK03-F02 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 943 (Table 6.2, Tier 7 row)
Evidence: "Emerging symbiotic capability; outer system integration networks; early Relic Class 3 prototypes"
Wrong: Table 6.3 (line 960) sets "Class 3 — Integrated Hybrid System | Level 8 | Level 8 | Level 8" and Rule 6.3.1 (line 962) says "All three domain minimums must be met simultaneously"; Rule 15.1.3 (line 1356) says "Standard Tier 6–7 manufacturing processes are insufficient for Class 3 hybrid component production". Table 6.2 lets Type 12 Level 7 reach a Class 3 prototype; Table 6.3 and Rule 15.1.3 do not. Two rules of one Part that give different answers to "can a Level 7 civilization build a Class 3 hybrid". Between Major and Minor; taken as Minor because Levels 7 and 8 sit far above the Phase 1 Tier 3 ceiling and no Chapter Spec plans one.

### SK03-F03 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` lines 129-130 (Area 2.3, Type 2 Levels 6 and 7)
Evidence: "Interplanetary real-time communication within a stellar system (FTL or light-lag communication architecture within inner system distances)"
Wrong: Part 14 Area 5.2 (`worlds-distance-law/SKILL.md` lines 504-508) sets light-lag at Tier 5 ~8 minutes, Tier 6 ~40 minutes, Tier 7 ~6-7 hours and "Tier 8 (FTL comm unlocked)". Part 8 itself says "Tier 8 unlocks **FTL communication" (line 627) and its own Area 14 Part 14 row (line 1315) says "FTL comms unlocked at Tier 8+" and that Part 14's lag rules constrain Type 2. Level 6 offering "FTL" and "no appreciable lag", and Level 7 "real-time data exchange across entire solar system" (line 130), cannot be followed together with those. The "or light-lag" hedge lets a reader pick, which is the ambiguity.

### SK03-F04 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 1316 (Area 14, Part 13 row)
Evidence: "terraforming (Part 8 Domain 11, Levels 9–12) is the process of world type transition"
Wrong: Area 2.12 puts planetary terraforming at Level 5 ("partial terraforming", line 397) and Level 6 ("Full planetary terraforming", line 398), and Rule 15.10.2 (line 1474) says "Terraforming ... is a Level 6 Environmental & Terraforming capability". Levels 9-12 of Type 11 are multi-stellar to Local Group (lines 401-404).

### SK03-F05 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 1321 (Area 14, Part 28 row)
Evidence: "no creative act may produce a technology output that exceeds the civilization's governed technology ceiling"
Wrong: the row says the ceiling is an absolute Locked Canon bar. Part 28 (`narration-novel-creative-flexibility-law/SKILL.md` line 1021) says "narrative deployment of technology two or more tiers above the deploying civilization's ceiling is on the Tier 2 list of Area 9.2", and Part 8's own Area 27.1 Question 3 (line 2150) says "If the claim exceeds the ceiling: not valid without Part 28 authorization", Area 36.2 Step 3 (line 2640) and Area 38 (line 2697) likewise route an excess through Part 28 authorization. The Area 14 row contradicts both.

### SK03-F06 | Minor | category 1 | STRUCTURAL: yes
Root cause: Area 14 describes other Parts and a command from an older state and was not refreshed. Three stale statements:
(a) File line 1312 (Part 10 row). Evidence: "Part 10 Area 3 Tier-by-Tier Prerequisites supersede all [P10 stub] entries in Part 9". The string "[P10 stub]" occurs nowhere in `technology-growth-law` or `technology-science-law` (Grep of `.claude/skills`: only this line). Part 9 Table 4.2 (line 280) marks the cell "*[Part 10, Area 3]*", and Part 10 Area 10.3 (line 664) says "All Category I entries are governed by Part 10 Area 3.2".
(b) Line 1326 (Part 16 row). Evidence: "the six integration character types (Pure Tech Operator through Model D Fusion Individual)". Part 16 Area 3.2 (`character-what-is-a-character-law/SKILL.md` lines 168-174) lists five types (the first is "Pure Technology Operator"), and Part 31 lines 1298 and 1312 say "five integration character types".
(c) Line 1303 (ledger row). Evidence: "[STATUS] (C-13) reports current TA tier context". `commands/status.md` reports position, story clock, spec-chain statuses, open ledger obligations and density trend; it names no technology tier. (The C-19 half of the sentence is fine: `/character-sheet` synthesizes the classification section.)

### SK03-F07 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 11 against Area 14 (lines 1301-1332)
Evidence: "Parts 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33"
Wrong: the header lists Part 31 as a governing cross-reference and Part 31 is the Part that Part 8 cites most (Overview lines 19, 21: "governed downstream by Part 31"), and `dependency-graph.json` lines 507-511 carry a HARD edge Part 31 to Part 8, yet Area 14 has 28 "Part 8 to/with Part N" rows (grep count: 28) and none for Part 31. Coverage gap in the Part's own dependency map.

### SK03-F08 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 1520 (Rule 15.14.3) and line 1623 (Area 16.9)
Evidence (1520): "spacetime-fabric materials require Spacetime Geometry Theory at L4 and Exotic Matter Physics at L4". Evidence (1623): "which include Trans-Galactic Network Theory at L3 and Cosmological Scale Engineering at L4".
Wrong: both attribute named sciences and levels to Part 10. A Grep of all of `.claude/` finds those four names only at these two lines. Part 10 Area 3.2 has no "Tier 14→15" or "Tier 15→16" item (it groups "Tier 13 → 16", lines 182-183, and "Tier 16 → 20"); Part 10 Area 4.15 (Type 14, lines 365-375) has Levels 5, 6, 8 and 20 only, so no "Level 16 requirements"; Part 10 Area 4.11 Level 15 (line 323) lists "cosmological physics" and a "dark energy observational framework", not the named theory. So the pointers land on Areas that exist but not on what is claimed. The same claim is made at line 1312 for "Part 10 governs the disambiguation ... (Level 16)". Between Major (a reference that does not say what is claimed) and Minor; taken as Minor because the content is Tier 14-16, outside the Levels 1-8 working range of Area 2.1, and Part 10's grouped Tier 13-16 block covers the same transitions.

### SK03-F09 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 81 (Area 2.1)
Evidence: "Levels 9 to 20 are registry entries; take no scene detail from them without an author ruling."
Wrong: later Areas supply scene-ready texture and benchmarks for exactly those levels with no such caveat: Area 16.6 to 16.12 (Tiers 9-20 profiles, lines 1582-1655), Area 22.1 "Tier 11 Daily Life Texture" (line 1935), Area 34.1 "Tier 8–10 Prose Texture" (line 2570), Area 37 "Level 8–11: Construction sites the size of worlds" and "Level 16–20" notes (line 2660), Area 21 benchmark rows for Levels 11, 16, 20. A reader cannot tell whether Area 2.1 or these Areas govern what may be taken into a scene.

### SK03-F10 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` lines 128, 1115, 1819
Evidence (128, Type 2 Level 5): "exabyte-scale distributed storage with near-instant retrieval". Evidence (1819, Area 21.2 Level 4): "Zettabyte-class". Also line 1115 (Area 9.4, Tiers 3-4): "National computation infrastructure; exabyte storage".
Wrong: a later Area restates the storage scale with a different value, and the order inverts: Level 4 stores zettabytes (10^21 bytes) in Area 21.2 while Level 5 stores exabytes (10^18 bytes) in Area 2.3 and Tiers 3-4 hold exabytes in Area 9.4.

### SK03-F11 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 2341 (Area 31.3)
Evidence: "Level 3 | Model A (Parallel) | Power Crystal (all grades) | See Area 6.4"
Wrong: Table 6.4 (line 970) states the minimum for "all Common grades" and Rule 6.4.3 (line 982) adds one level for Rare to Mythic; "all grades" without that qualifier reads as Level 3 handling a Rare Power Crystal (same for Gem, Shard, Core at lines 2342-2345).
Also at: line 1875 (Area 21.5, "Power Crystal (all grades) | Level 3 minimum"), which is patched by the note at line 1883 ("Rare to Mythic specimens need one CI Technology level above the minimum shown"); Area 31.3 has no such note.

### SK03-F12 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 509 (Area 3.1)
Evidence: "The intermediate tiers (6–15) break up what would otherwise be enormous jumps into finer granularity."
Wrong: the same section, line 513, and lines 1146, 2121 define "the eight intermediate tiers (6, 7, 9, 10, 12, 14, 15, 17)", which include 17 (outside 6-15) and exclude 8, 11 and 13 (inside 6-15). "Intermediate tiers" is given two meanings in one section.

### SK03-F13 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 1725 (Area 19.1 Criterion 3)
Evidence: "meet the Sustainable Technology Tier Range for the claimed Civ tier (Area 5.1 table)"
Wrong: stale name. The Area 5.1 table column is "Majority Tier / One-Tier Leading Edge" (line 862); the phrase "Sustainable Technology Tier Range" occurs only here and at line 2101 ("used to determine sustainable technology tier range", Area 26.1). The pointer lets a reader find the table, so harmless; stale wording.

### SK03-F14 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 2382 (Archetype 1)
Evidence: "May have Tier 12+ cultivation realms present in a Tier 3–5 technology civilization."
Wrong: cultivation has no "Tier 12" in Part 3 (Grep "Tier 12" to "Tier 16" in `cultivation-power-and-lifespan-law`: 0 hits) or in Part 31's Soft Correspondence table (lines 1017-1026 name realms: Mortal, Xiantian, Core Formation, Core, Divine). "Tier N" is the technology word. A reader cannot tell which realm is meant without guessing.

### SK03-F15 | Minor | category 1 | STRUCTURAL: yes
File: `technology-scale-law/SKILL.md` line 2617 (Area 36.1 Edge Case 3)
Evidence: "Industrial at Level 6 (military-industrial archetype, overspent on weapons and short on factories)"
Wrong: Area 32 Archetype 6 "The Military-Industrial Civilization" (line 2446) sets its Domain Pattern as "Types 7, 8, 1 at or above majority-domain tier", i.e. Industrial (Type 1) at or above. The edge case labels a civilization with Industrial two levels below its Tier 8 as that archetype.

### SK03-F17 | Minor | category 3 (charged to the manifest; AL-9; possible overlap with CM01) | STRUCTURAL: yes
File: `.claude/canon-manifest/dependency-graph.json` lines 121-126
Evidence: "dependent_part": 8, "authority_part": 33, "topic": "Type 8 domain levels are weapon tier source"
Wrong: the topic says Part 33's weapon tiers come from Part 8, which is the edge already recorded the right way round at lines 576-581 ("dependent_part": 33, "authority_part": 8, "Weapon tier source is Part 8 Type 8 domain levels"). With Part 8 as dependent, the topic text states the opposite of what the edge says. (Part 8 does depend on Part 33 for one real thing, the defence-threshold table: Part 8 Rule 15.8.4 points to Rule 33.4.1; that would need its own topic.)

(F16 was drafted and then demoted to Info I13, so the numbering skips F16.)

## Info observations (not scored)

- I1 (Areas 10.1 and 33.1, lines 1138 and 2521): the DD-1 to DD-3 labels differ. Area 10.1 says "DD-1 (Scientific), DD-2 (Resource) and DD-3 (Institutional)"; Area 33.1 says "DD-1 Scientific, DD-2 Infrastructure, DD-3 Practitioner". Both are right by Part 9 (`technology-growth-law` lines 234-240 name the Depth Categories Infrastructure and Practitioner and line 240 maps them to the Resource and Institutional categories), so no conflict, but Part 8 gives no bridge.
- I2 (line 1860 against lines 1025 and 1536): Area 21.4 "Level 1–2 ... no threat to Mortal Tier 1 cultivator in direct combat" and "Cannot threaten organized groups"; Area 8.2 gives Tier 2 a "Mortal Tier 1–2" force-category equivalent and Area 16.1 says "a well-organized military force can ... challenge a low-realm cultivator". Individual versus force reading can reconcile them.
- I3 (line 2173): Area 27.3 names Tier 4 "Continental/Global"; Area 3.5 (line 567) says "Continental/Advanced Industrial Scale" (Part 14 uses the same); Area 5.1 (line 867) says "Continental/Global World" for the Civ-tier scale name.
- I4 (line 988): "Areas 7.1 to 7.3 are held by Part 31" can be read as Part 31's own Area 7.1-7.3 (Combat Synergy Applications, where 7.3 is "Technology-Relic Hybrid Class Combat Application"); the next paragraph shows it means the content moved to Part 31 Areas 3.1, 3.2, 9 and 10.
- I5 (lines 2257 and 2707): the sample prose in Rule 29.1.1 and the Area 39 usage example each carry an em dash; Part 29 Rule 29.2.1.1b bars the em dash from Area text. They are illustrations inside rule text, not Area text.
- I6 (line 2728): Area 39 "Phase 1 Technology Context" copies story-state values (Azure Sky Levels 3, Gale Level 2 with Type 12 at 3). They equal `ledger-worlds-kingdom-state/azure-sky-kingdom.md` lines 39-54 and `gale-kingdom.md` lines 39-54 today; the ledger owns them, so the copy can go stale.
- I7 (category 3): `domain-map.json` line 54 gives Part 8 only "Technology tier system (Tiers 1–20), Type 8 domain levels, weapon tier source". It omits Type 9 as the vehicle tier source (Part 8 Area 14 line 1325 says Type 9 levels are "the authoritative source for all vehicle tier assignments" in Part 32), the fourteen domains, the Technology Ceiling and the TA axis.
- I8 (category 3): all 10 `related` edges of the Part 8 manifest row hang on Area 1 and none on Area 8 ("Technology in Combat (Part 5 Interface)"); `dependency-graph.json` has 8 edges with Part 8 as authority and 2 as dependent, while Area 14 names 28 partner Parts (for example 9, 10, 11, 14, 15, 21 with no edge).
- I9 (line 938 against lines 422-423 and 2340): Table 6.2 "Tier 1–2 ... no interface capability with cultivation energy" while Area 2.13 Levels 1-2 give "rudimentary cultivation energy sensing" and "passive qi detection at short range" and Area 31.3 says "Pre-integration (sensing/containment only)". Reads as integration only.
- I10 (line 1524): "Materials Science Level N makes Common Grade N" holds for N up to 9 only; Part 11 Rule 13.3.2 stops Common grades at 9 and ties Rare to Mythic to the Grade 9 level.
- I11 (line 1304): "[RUN CANON AUDIT] (C-10) manually invokes the FCIA" is incomplete, not wrong; per `guardrail-canon-scorecard.md` the command runs CCIA, FCIA, ALCA and two harness lanes.
- I12 (line 1452): Rule 15.8.3 says "Level 7 stellar weapons"; Type 8 Level 7 is "System Strike" and stellar detonation is Level 8 (lines 1450, 311).
- I13 (lines 2268, 2705, 2726): Rule 29.2.1 bars "tier notation" from prose and Area 39 allows the Tier Name "in prose narration ... and character dialogue". A reading that numeric notation is barred and names are allowed reconciles them, but the word "notation" is not defined.
- Heavy redundancy, no value conflict beyond the findings: tier names (all 280 in Area 2.2-2.15 equal Area 39 except the duplicate "Transversal Works" below), energy budgets (Areas 2.8, 3, 21.3, 27.3, 31.2 agree on every row), force categories (Areas 8.2, 16, 22.2, 31.2 agree), the two-layer ceiling (Areas 4.4, 24.2, Area 14 Part 30 row and `sol-star-system.md` lines 70-85 agree), CPM efficiency bands (Areas 2.13, 3.12, 6.4, 21.5, 28.1.2 agree). One cosmetic point: "Transversal Works" is the Level 17 name in both Type 1 (line 111) and Type 3 (line 169), so Area 39's rule "use the Tier Name alone" does not pick a domain for that name.

## Verified clean (positive record)

- Area 5.1 CTD column equals Part 21 Area 3 names (Subsistence to Absolute, 20 of 20); Part 21 Area 2.2 TA table equals Part 8 Area 5.3 (the 7-of-14 rule).
- Area 14 TA-to-CMS mapping (TA-1..4 to CMS 1..4, TA-5 to 5, TA-6 to 6, TA-7..9 to 7, TA-10 to 8) equals Part 14 CMS Tiers 1-9 (lines 93-173); sensor range figures at lines 1315 equal Part 14 Area 5.1.
- Area 8.2 force categories equal Part 33 Table 4.1 (Force-1 to Force-11 and groups); Rule 15.8.4 equals Part 33 Rule 33.4.1 (Tier 8: Divine realm defence only for WS-I; Tier 9 and up technology shielding only).
- Rule 8.1.3, 8.2.1 and 8.2.2 equal Part 5 Area 7.7 (line 582, 587); escalation tiers E1 to E7 names equal Part 5 headings (lines 216-316).
- Phase 1 statements (Tier 3 operational, Tier 4 reachable, Tier 6 Firmament Lock cap, villain-side exception of 2026-10-19) equal Part 30 section 1.3 (line 110) and `sol-star-system.md` Two-Layer Ceiling Model (lines 70-85).
- Area 21.6 vehicle speeds equal Part 32 Areas 2.3 to 2.6 (15-25 km/h, 80-150 km/h, 850-1,200 km/h, 8-30 minutes).
- Part 9 citations (Areas 3.3, 4.1, 4.2 with 17 rows, 5, 6, 7, 8, 9, 10.3, 11, P9-4) all say what Part 8 claims; Part 9 cites back Part 8 Area 36.2 and Rule 5.1.1 correctly.

## FOR ANOTHER INSTANCE

- CG01 (guardrails): `guardrails/_index.md` line 87 says "commands C-1 to C-43" while `guardrails/commands/guardrail-command-law.md` line 174 lists C-44.
- CG01 (guardrails): `guardrails/authority/guardrail-consolidated-skill-reading.md` gives three counts for the same skill layer: "There are 43 of them" (line 12), "not counted among the 42" (line 48), "There is no layer beneath the 39 ... The canon skill layer is 39 files" (lines 65 and 67); `_index.md` line 95 says "42 in total" and line 86 says "43 skills in all".
- CM01 (manifest): `domain-map.json` line 72 gives Part 11 "CPM Grade 1–20 ... Heavenly Scale Grade 1–17", but Part 11 Rule 13.3.2 and `dependency-graph.json` line 33 say fourteen levels per state, and the Heavenly Scale is owned by Part 3 Area 3.3.
- SK for Part 31 (`synergy-cultivation-technology-law`): Area 9.1 "CI Levels Served" column (lines 687-691) splits the Common grades of one CPM state across two CI levels (Power Crystal Level 3: Grades 1-4, Level 4: Grades 5-9), while Part 8 Table 6.4 gives one minimum level for all Common grades of a state; Part 8 line 1881 says Area 6.4 governs on a difference.

## NOT READ

None. 1 of 1 file read to its last line (2728).
