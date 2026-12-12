# /run-canon-audit 2026-12-12, instance SK13

- Instance: SK13
- Lane: CCIA and ALCA rule-facing (skill instance, section A of the protocol)
- Category: 1 (Skills)
- Date: 2026-12-12
- Mode: read-only; this is the only file written
- File group:
  - `.claude/skills/society-civilization-law/SKILL.md` (Part 21), manifest rows `skill-index.json` lines 3589 to 3814
  - `.claude/skills/society-faction-law/SKILL.md` (Part 22), manifest rows lines 3815 to 4096
  - `.claude/skills/reference-military-organization-and-rank/SKILL.md` (no Part, `"part": null`), manifest rows lines 14427 to 14437
- Extra question set by the launch prompt: the standing of the reference skill (from guardrails and manifest), whether every count of skills and Parts allows for it, whether anything in it competes with a Part.

## Guardrail reads (done before the group)

READ IN FULL: .claude/guardrails/_index.md (138 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-canon-scorecard.md (87 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-ccia.md (40 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-alca.md (67 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-consolidated-skill-reading.md (85 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-domain-ownership.md (33 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-prohibited-creative-acts.md (47 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-authority-tier-system.md (78 lines)
READ IN FULL: .claude/temp/run-canon-audit-protocol.md (257 lines)

## Notes on method

- STRUCTURAL follows the protocol literally: yes when the fix would change a skill, guardrail, manifest, schema or command text. Every fix to a skill's own text is therefore "yes"; "no" is used only where nothing needs to change.
- Severity: when between two, the lower is taken and the reason is given.
- Nothing was edited or run. Verification used Read and Grep only.
- dependency-graph.json and domain-map.json hold Part numbers (`dependent_part`, `authority_part`), not skill ids: a Grep of the skill ids returned 0 hits, so the two Parts were looked up by number (21, 22). dependency-graph.json has CRLF line endings (an end-of-line anchor in a Grep missed its lines); skill-index.json and domain-map.json matched with the anchor.
- Spot checks done outside the group, only to verify citations: Part 13 class labels (V-1 to V-10, T-, C-, E-, W-, SC-, SQ-, Km-1 to Km-10, SS-, G- exist, so Part 21's "V-class", "W-class", "SC-class" shorthand lands); Part 8 Kardashev labels (Tier 5 = Type I, Tier 8 = Type II, Tier 11 = Type III, matching Part 21 Area 5's note).

## FILE 1: .claude/skills/society-civilization-law/SKILL.md (Part 21, 1,291 lines)

READ IN FULL: .claude/skills/society-civilization-law/SKILL.md (1291 lines)

Checks done: frontmatter name = folder (`society-civilization-law`); description matches the Part; 22 Areas present (headings at lines 27, 78, 265, 408, 467, 500, 620, 654, 832, 899, 941, 975, 993, 1030, 1064, 1097, 1113, 1127, 1150, 1164, 1182, 1248) and the Overview's Area-by-Area list matches them; Rule numbering has no gap or duplicate (4.1.1-3, 4.4.1-3, 7.1.1-2, 7.2.1-2, 7.4.1, 10.1.1-4, 10.2.1-3, 10.3.1-3, 10.4.1-4, 11.2.1, 12.1.1-3, 13.3.1-3, 16.1.1, 17.1.1, 18.1.1, 18.2.1, 19.1.1, 20.1.1); every in-Part cross-reference (Area 3.3 to 4.2, 4.1.3 to Area 5 and 9.2, 6.3 to 4.1.3, 9.2 to Rule 4.4.2, 10.3.3 to 4.4.1, 21.4 to Areas 2.x, 3.3, 4.2, 6.1, 7.3, 8) lands and says what is claimed. Arithmetic re-done by hand: all five Area 4.3 example rows (Base, penalty, rounded tier, hard floor, soft pull) and the Area 21.4 worked example (Base 2.50, caps 4 / 3 / 2, Type CS, Apex phase) are correct. The Area 3.2.1 CS%/TS% band table (20 rows, both columns) is identical to Part 31 Area 21.9 (synergy-cultivation-technology-law lines 1726-1747); the Area 15.1 synergy rows agree with Part 31 Area 8 for CCT-1 to CCT-11 and Area 5 minimum SA values agree with Part 31 Area 8's SA Band column. Forbidden realm vocabulary: Grep of the ten terms in this file, 0 hits. Version strings: none in the file (7 of 44 skills carry a Canon v10.0 string), so nothing to compare under AL-3.

Cross-Part citations verified (65 of about 67 distinct numbered citations; the other 2, Part 22 Area 21.2 and Area 22.1, are verified under file 2): Part 2 Area 4; Part 3 Areas 1, 2, 4, 17.3, 20 and the realm names; Part 4 Area 1.3; Part 5 Area 5; Part 8 Area 5, 5.3, Rule 5.1.3, Domain 7 (15.7), Domain 12 (15.12), P8-2; Part 9 Area 2.1, Area 8; Part 10 Areas 5, 7; Part 11 P11-6, Area 2.5; Part 12 Area 7; Part 13 P13-10, Areas 9, 15, 15.1 (Ruins World); Part 14 P14-FTL-1 to 4, Area 5.2; Part 16 Area 9; Part 20 Area 4.1; Part 23 Area 20; Part 24 Areas 3, 6.3, 9.1, 12.1, 14; Part 25 Areas 3.1, 18 and the CPC and CPT names and the CA-C, TA-C, LA-C, CuA-C, FA-C axes; Part 26 Area 5.3; Part 27 Areas 1.2, 5.2, 7, 14.3; Part 28 Area 4; Part 29 Area 6.2 (F1 Ceremonial); Part 31 Rule 2.1.3, Areas 5, 8, 9, 10, 10.2, 12, 13.2, 15.4, 21.9, Rules 8.1 and 21.14.3; Part 33 Areas 1.2, 10.1, 11.2; Part 41 Areas 1, 2, Rule 41.10.1.1; C-10 and C-13 in guardrail-command-law.md; `ledger-people-society-civilization/` exists. All land and say what is claimed, except the items in F01 to F10 below.

AL-9 for Part 21 (skill-index.json lines 3589 to 3814): skill_id, part 21, domain society, title "Civilization Law", output_path and area_count 22 all agree with the skill; all 22 Area numbers, titles and anchors agree; every `line_count` equals the distance between Area headings (51, 187, 143, 59, 33, 120, 34, 178, 67, 42, 34, 18, 37, 34, 33, 16, 14, 23, 14, 18, 66, 43; the last Area runs from line 1248 to the end of the file); the only `related` edges are 10 HARD edges from Area 1 to worlds-location-law Areas 1 to 10, all of which exist. domain-map.json: "Civilization Law", authority_part 21, tier 1 (lines 128-133) agrees. dependency-graph.json: edges for Part 21 are 21->13 HARD, 21->22 SOFT, 21->31 HARD, 21->1 universal, 21->41 SOFT, 22->21 SOFT, 25->21 HARD, 31->21 HARD, 37->21 HARD, 41->21 SOFT (lines 353-367, 374, 417, 529, 683, 892, 1663, 1739): all name Parts that exist.

FINDINGS FOR FILE 1

[SK13-F01] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:1123 | STRUCTURAL: yes
 Quote: "A CA-12 civilization (Divine Sea Realm present in leadership) does not mean all citizens are Divine Sea Realm."
 Wrong: the CA table gives CA-12 as "Sea Formation / Divine Sea Realm present" (line 122) and puts "Divine Sea Realm represented in leadership" at CA-13 (line 123). Area 17.2 glosses CA-12 with the CA-13 wording. One level described two ways. Minor, not Major: the table governs and the sentence is an illustration.

[SK13-F02] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:121 | STRUCTURAL: yes
 Quote: "CA-11 | High Divine Realm (Formation and above)"
 Wrong: "Formation" is not a stage name in Part 3 (Part 3 has Core Formation and Sea Formation, cultivation-power-and-lifespan-law lines 431 and 487). Read as "Sea Formation and above" it gives CA-11 the same Peak Realm threshold as CA-12 ("Sea Formation / Divine Sea Realm present", line 122), so the Peak Realm column does not tell the two levels apart. Part 21 also says "Formation-level techniques" (line 738) and "Formation-level cultivation" (line 752) with no stage named. Other Parts that use "Formation and above" name the stage in full (cultivation-fusion-law line 64, energy-substance-law line 624). Also at: 738, 752.

[SK13-F03] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:1083 | STRUCTURAL: yes
 Quote: "Intergalactic (CCT-12) and above | Model D extended to civilization scale"
 Wrong: this table is a copy of Part 31 Area 8. Part 31 splits the same tiers: CCT-12 to CCT-14 "Model D extended to civilization scale", and CCT-15+ "Transcendent ... Synergy beyond model classification, requires Part 28 narrative authorization" (synergy-cultivation-technology-law line 670). The Part 21 copy folds CCT-15 to CCT-20 into "Model D extended". Two copies of one table with different values for CCT-15 and above. Minor, not Major: CCT-15+ needs Part 28 authorization anyway and is not reachable on the page.

[SK13-F04] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:931 | STRUCTURAL: yes
 Quote: "Deploying a weapon of Weapon Scale Class WS-VI (Planetary Class) or WS-VII (Existential Class) (Part 33 Area 1.2) needs the Absolute Authorization Protocol."
 Wrong: Area 10.4 (Rules 10.4.1 to 10.4.4, lines 929-937) is a four-Rule block that Part 33 routes to ("WS-VI | Absolute Authorization Protocol (Part 21 council)", technology-weapon-law line 585; "Part 21 (Civilization Law) | Joint (WS-VI+, Absolute Authorization)", line 808), yet (a) the frontmatter description (line 3), the Domain line (line 10) and the Overview's Area 10 summary (line 21) do not mention it, and (b) Part 33 is cited in Rule 10.4.1 and used by Rule 10.4.3 but is absent from "Governing Canon Parts Cross-Reference" (line 11) and has no row in the Area 22 table (lines 1252-1281); the dependency graph has no 21-33 edge either. It is the only Part cited in the body that has no row. Coverage gap: a topic search for the Protocol does not reach Part 21 through its description.

[SK13-F05] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:933 | STRUCTURAL: yes
 Quote: "Where the civilization governs on more than one track (Area 6), both tracks hold seats in it."
 Wrong: Area 6 defines six Types and never defines "track" as a governance track. The words nearest to it are "co-equal development paths" and "dual-track infrastructure" for BP-Type (lines 554, 564) and "single-track civilization" for SA-0 (line 251). An agent cannot tell which Types or civilizations "govern on more than one track", what the two tracks are, or what it means for a track to "hold seats". The Council's seats are OPEN-AREA, so the sentence is the only guidance given.

[SK13-F06] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:545 | STRUCTURAL: yes
 Quote: "Absolute upper CCT limit of CCT-14 (SA-0 cap rule, Area 4.1.3) unless cultivation is adopted"
 Wrong: the same TS-Type entry says the Type is "SA-0 or SA-1 by definition" (line 543), but Rule 4.1.3 (line 418) caps only SA-0 civilizations at CCT-14 and says an SA-0 or SA-1 civilization "is not held to the Min SA column ... for an SA-0 civilization the CCT-14 cap is its only limit from SA". A TS-Type civilization at SA-1 has no CCT-14 cap under Rule 4.1.3, so Area 6.3 and Area 4.1.3 cannot both be followed for it.

[SK13-F07] Minor | cat 1 | .claude/skills/society-civilization-law/SKILL.md:1287 | STRUCTURAL: yes
 Quote: "The Part-to-Part dependency edges (with HARD and SOFT strength) are held once in `canon-manifest/dependency-graph.json`"
 Wrong: Area 22 and the frontmatter name 28 Parts, but dependency-graph.json holds edges between Part 21 and only Parts 1, 13, 22, 25, 31, 37 and 41. 23 Parts that Area 22 describes as "Active" or bidirectional dependencies have no edge (2, 3, 4, 5, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 23, 24, 26, 27, 28, 29, 30, 32). Appendix A says the edges are held once in the graph, so the graph is read as complete for this Part when it is not. Same sentence in Parts 22 to 25 (also at: society-faction-law Appendix A, society-affiliation-law, society-culture-and-social-law, society-information-and-secrecy-law). Minor: the per-Part rows hold the content; the graph is a subset. Also relevant to the manifest instance (category 3).

[SK13-F08] Info | cat 1 | .claude/skills/society-civilization-law/SKILL.md:247 | STRUCTURAL: no
 Quote: "Pure-cultivation and pure-technology civilizations are not disadvantaged in CCT by SA-0; SA-0 is offset by higher CA or TA values in the synthesis formula."
 Observation: the formula counts SA as zero for SA-0 (line 422, and the Area 4.3 row 1 note "SA counts as zero"), which lowers the Base by up to 2.0 against a civilization with the same four axes and a high SA. The Area 21.4 worked example shows it: Base 2.50 gives CCT-2; the same axes at SA-1 give Base 2.70, which rounds to CCT-3. Area 21.2 (line 1208) says "face an upper cap, not a penalty". The formula governs and is explicit, so an agent will compute correctly; the sentences describe a lesser effect than the arithmetic. Info, not Minor: the intended reading ("no special penalty beyond SA counting as zero") is available.

[SK13-F09] Info | cat 1 | .claude/skills/society-civilization-law/SKILL.md:460 | STRUCTURAL: no
 Quote: "sustained for no less than two generations (Part 9 timing referenced)"
 Observation: Part 9 states an open point that bears on this rule: "Part 9 sets no number for the generation length of a civilization whose leaders are long-lived cultivators ... the author sets it then (OPEN-AUTHOR)" (technology-growth-law line 361). Rule 4.4.2, Area 9.2 item 3 (line 872) and Area 21.2 (line 1210) all use "two generations" for CCT advancement without saying the length is open for long-lived cultivator civilizations, which is the setting's normal case. Needs an author decision, not a text fix.

[SK13-F10] Info | cat 1 | .claude/skills/society-civilization-law/SKILL.md:919 | STRUCTURAL: no
 Quote: "Rule 10.2.3 — Contact Above Five-Tier Gap: When the CCT gap is 5 or more"
 Observation: heading says "Above" and the body says "5 or more"; Rule 10.2.2's heading "Below Five-Tier Gap" and body "4 or less" agree, so a gap of exactly 5 is covered by the body only. Trivial wording.

[SK13-F11] Info | cat 1 (also in 4 other skills) | .claude/skills/society-civilization-law/SKILL.md:1256 | STRUCTURAL: yes
 Quote: "Part 4's 40+ affinity types (Part 4, Area 1.3)"
 Observation: Part 4 says "The catalog is closed at 50 types (Part 28 Locked Canon)" (cultivation-affinity-heart-and-soul-law line 66). "40+" is true but is a stale approximation of a closed count. Also at: energy-relics-and-artifacts-law:990, energy-substance-law:561 and 1430, synergy-cultivation-technology-law:840 and 1283, technology-science-law:347, technology-vehicle-law:832 (other instances' files; listed only to show it is one cause).

Cross-checks against Part 22 (done after file 2 was read): Part 22 Area 21.2 and Area 22.1 exist and say what Rules 20.1.1 and 10.4.2 claim. The faction-civilization boundary wording is filed as SK13-F17 (Info). Rule 18.2.1's "Part 8 Space Technology Level 8" label is part of SK13-F15 (filed under file 2, listed there as "also at" society-civilization-law line 1146).

## FILE 2: .claude/skills/society-faction-law/SKILL.md (Part 22, 1,409 lines)

READ IN FULL: .claude/skills/society-faction-law/SKILL.md (1409 lines)

Checks done: frontmatter name = folder (`society-faction-law`); description matches the Part; 30 Areas present (headings at lines 27, 63, 127, 231, 307, 381, 427, 468, 505, 552, 605, 660, 696, 735, 775, 822, 865, 900, 924, 959, 991, 1072, 1113, 1145, 1201, 1230, 1269, 1297, 1327, 1363) and the Overview's Area-by-Area list matches; P22-1 to P22-10 present; the 22 category rows of Area 2.1 are complete and each "Governing Areas" cell points at an Area that holds the category; SCL-1 to SCL-16 table agrees with Part 13's hierarchy as listed in Part 21 Area 22; Area 3.4 "Peak Cultivation Expected" column equals the Area 21.2 Cultivation Peak column row by row (FPT-1 to FPT-11); FPT-15+ equals SCL-15/16; Area 21.1 formula and its ±2 modifiers agree with Rule 23.2.2 ("at most +1 FPT"); Area 27.1 minimums agree with Area 3.4 ranges (it says "membership grows to the Area 3.4 range"); Part 21 Rule 20.1.1 ("an FPT-6 faction ... is Empire scale") agrees with the Area 21.2 row FPT-6 = Empire; the Part 21 Area 20.2 and Part 22 Area 29 treatment of the faction-civilization boundary agree on content (Part 22 holds the four criteria and the FPT >= CCT test, Part 21 holds the CCT assignment). Frontmatter "Governing Canon Parts Cross-Reference" (30 Parts) equals the 30 Part rows of Area 30. Forbidden realm vocabulary: Grep of the ten terms in this file, 0 hits. No version strings in the file (nothing to compare).

Cross-Part citations verified (51 distinct cross-Part citations counted in the file, 51 verified; all land and say what is claimed except the Type 10 label filed in F15 and the Part 40 omission filed in F14): Part 2 Area 4; Part 3 Areas 1, 7.2 (3-Level Rule lines 1337-1362), 14, 17.3, Tier 2 Authorization for Divine Sea Realm (line 2573); Part 5 Areas 5, 9.3; Part 7 Area 5.2; Part 8 Types 1-14 as cited; Part 9 Area 9.3; Part 12 Areas 3, 9.1, Tiers; Part 13 Areas 9, 10, 12, 15.1; Part 15 Area 2 (Void God vacuum for hours, Absolute God indefinite), Area 14, P15-4; Part 16 Areas 4 (Sect Hierarchy at line 270), 8; Part 17 Area 8.5; Part 21 Areas 2.4, 10, Rule 21.3.2 internal; Part 23 Areas 4.3, 11, 27.3; Part 24 Areas 4.1, 14, 14.2, 15, 17.1, 18.2; Part 25 Areas 5.2, 5.3, 16.1, 18; Part 26 Areas 5.3, 11.2; Part 28 Area 4; Part 29 Areas 5, 8, 11; Part 31 Areas 8, 12; Part 32 Area 12; Part 37 Kingdom-State template Section 5 "Internal Institutions" holds "Law Enforcement / Internal Security" (ledger-schema-law lines 614-619); `ledger-people-society-faction` and `ledger-character-monster` exist; C-10 and C-13 per guardrail-command-law.md; FC-1 to FC-16 range exists. Also verified the two Part 21 citations that were pending: Part 22 Area 21.2 is the FPT Reference Table (line 1010) and Area 22.1 is the governance archetype table (line 1074).

AL-9 for Part 22 (skill-index.json lines 3815 to 4096): skill_id, part 22, domain society, title "Faction Law", output_path and area_count 30 agree; all 30 Area numbers, titles and anchors agree; every `line_count` equals the distance between Area headings (36, 64, 104, 76, 74, 46, 41, 37, 47, 53, 55, 36, 39, 40, 47, 43, 35, 24, 35, 32, 81, 41, 32, 56, 29, 39, 28, 30, 36, 46); the only `related` edges are 10 SOFT edges from Area 1 to society-civilization-law Areas 1 to 10 (all exist). domain-map.json lines 134-139: "Faction Law", authority_part 22, tier 1; see F16 for its sub_domains. dependency-graph.json: Part 22 appears in edges 21->22 SOFT, 22->21 SOFT, 22->31 HARD, 23->22 HARD, 24->22 SOFT, 31->22 HARD, 37->22 HARD, 22->1 universal, 40->22 SOFT, 42->22 SOFT (lines 360-361, 374-381, 396, 403, 536, 690, 899, 1481, 1873): all name Parts that exist.

FINDINGS FOR FILE 2

[SK13-F12] Minor | cat 1 | .claude/skills/society-faction-law/SKILL.md:1351 | STRUCTURAL: yes
 Quote: "Faction FPT more than one FPT row above the row whose scale matches the civilization's territory (its LA)"
 Wrong: Area 29.1.2's table gives this as the trigger of the "State-within-a-state (Rule 21.3.2)" condition. Rule 21.3.2 (line 1038) puts the state-within-a-state at three rows: "A single faction three or more FPT rows above that row is functionally a state-within-a-state"; "more than one row" (two rows) is, in Rule 21.3.2, only the point of becoming "effectively independent". Two thresholds (2 rows and 3 rows) for one named condition, both attributed to Rule 21.3.2. Also at: line 1353 ("The 'state-within-a-state' tension state (Rule 21.3.2)"). Minor, not Major: no gate reads it, and it bites only when a spec sets a faction two rows above its host.

[SK13-F13] Minor | cat 1 | .claude/skills/society-faction-law/SKILL.md:1041 | STRUCTURAL: yes
 Quote: "A trading cartel that loses its primary trade route may drop from FPT-8 to FPT-5."
 Wrong: a three-tier drop for losing a trade route. Rule 21.4.4 (line 1062) gives the same event a smaller range: "Loss of a critical CPM source, trade route, or territory causes FPT drop of 1–2 tiers within the narrative Section". Example and rule differ by one tier. (The first example, "top three elders ... FPT-7 to FPT-4", sits inside Rule 21.4.4's 1 to 3 range for decapitation, line 1061.)

[SK13-F14] Minor | cat 1 | .claude/skills/society-faction-law/SKILL.md:760 | STRUCTURAL: yes
 Quote: "the dangerous beasts the Monster Hunting Corps eliminate are the monsters of Part 40, tracked in `ledger-character-monster`"
 Wrong: Part 40 is cited in the body but is absent from "Governing Canon Parts Cross-Reference" (line 11) and has no row in the Area 30 table (lines 1367-1400), although dependency-graph.json holds a 40->22 SOFT edge ("Part 40 Area 9 reads Part 22", line 1481) and Part 42 has a 42->22 edge too (line 1873, Part 42 Area 7 institutions). Same cause as F04 (a cited Part left out of the cross-reference list).

[SK13-F15] Minor | cat 1 | .claude/skills/society-faction-law/SKILL.md:524 | STRUCTURAL: yes
 Quote: "Part 8 Type 9 Transportation for hulls and vehicles; Type 10 for drives and gates"
 Wrong: Part 8 puts FTL travel and gates in Type 9, Transportation and Travel: Level 8 "FTL Breakthrough", Level 10 "Stellar Gate", Level 12 "Intergalactic Gate" (technology-scale-law lines 342-346), and says "FTL drive types in Part 15 Area 14 map to Type 9 Levels 8–12" (line 1324). Part 8 Type 10 is Space and Cosmological Technology (survey, mapping, stellar and cosmological engineering; Level 8 is "Multi-Star Survey", line 371). Part 22 files drives and gates under Type 10 in three places, and Part 21 Rule 18.2.1 names "Part 8 Space Technology Level 8: near-lightspeed travel or a first FTL prototype", which is Type 9 Level 8 content. Also at: society-faction-law lines 529 ("FTL drives, star gates, void engineering (Type 10)") and 678; society-civilization-law line 1146. One cause: the Type 9 / Type 10 split of Part 8.

[SK13-F16] Minor | cat 3 (found at AL-9 while checking Part 22's rows) | .claude/canon-manifest/domain-map.json:138 | STRUCTURAL: yes
 Quote: "Faction classification, faction CS%/TS% reference ranges, SII"
 Wrong: the Part 22 skill contains no CS% or TS% text (Grep: 0 hits in society-faction-law). The faction reference ranges are held by Part 31 Area 21.8 ("CS%/TS% for Factions", synergy-cultivation-technology-law lines 1653-1691, table at 1679-1691), and domain-map.json gives Part 31 "all entity CS%/TS% governance" (line 192). Two Parts are named for one topic in the manifest; the domain-ownership guardrail says one Part governs each topic. dependency-graph.json carries two HARD edges for the same topic in both directions (22->31 line 380, 31->22 line 534). An agent routed by the domain map to Part 22 for faction CS%/TS% finds nothing there. Minor, not Major: the text of Part 31 is unambiguous and Part 31 is read at every CS%/TS% check.

[SK13-F17] Info | cat 1 | .claude/skills/society-civilization-law/SKILL.md:1178 | STRUCTURAL: no
 Quote: "The boundary between "powerful faction" and "independent civilization" is governed by Part 22."
 Observation: three phrasings of who governs the faction-civilization boundary: Part 21 Area 20.2 "governed by Part 22" (line 1178); Part 21 Area 22 row Part 22 "jointly governed" (line 1270); Part 22 Area 30 row Part 21 "jointly governed" (line 1390). Part 22 Area 29's own clarification (line 1355) gives the split that reconciles them (Part 22 holds the four criteria and the FPT >= CCT test, Part 21 the CCT assigned after reclassification). No conflict of content; one wording is out of step.

[SK13-F18] Info | cat 3 | .claude/canon-manifest/skill-index.json:3834 | STRUCTURAL: no
 Quote: "Civilization contains/sponsors Factions per Part 22"
 Observation: the SOFT edges on Part 22 Area 1 point to society-civilization-law with the `source` text of the opposite graph edge (21->22, dependency-graph.json lines 359-365); the 22->21 edge reads "Faction parent civilization context from Part 21" (lines 373-379). The `related` arrays are also lossy against the graph: Part 21 lists only its 21->13 edge (not 21->22, 21->31, 21->41) and Part 22 lists only 22->21 (not 22->31 HARD).

## FILE 3: .claude/skills/reference-military-organization-and-rank/SKILL.md (no Part, `"part": null`, 646 lines)

READ IN FULL: .claude/skills/reference-military-organization-and-rank/SKILL.md (646 lines)

Checks done: frontmatter name = folder; description matches the content (R1 to R10 all present at lines 32, 57, 165, 230, 288, 331, 419, 501, 539, 596; Overview's block list matches; the description's list of tables and divergences matches R2 to R9); forbidden realm vocabulary: Grep of the ten terms, 0 hits; internal rank arithmetic re-checked (R3.1 against R4 and R5; R8.1 and R8.2 against R4 to R7; the US O-grade offset note; British "no OR-5") and consistent. Citations verified: Part 22 Areas 5 and 6 and Area 5.4 exist and the Area 5.4 Scale column carries squad, platoon, company, battalion, regiment, brigade, division, corps; Part 22 Area 5.4 places Sergeant at Squad scale and Captain at Unit Command (lines 355-365 of society-faction-law); Part 28 "Naming Freedom" exists (narration-novel-creative-flexibility-law line 3 and 169); Part 16 Area 4 is "Character Classification by Military Role"; Part 39 `[ASKED]`/`[DERIVED]` tags exist; the ledger files named in R10 and R10.1 exist (`azure-sky-military.md`, `gale-kingdom-military.md`, `northern-accord-expeditionary-wing.md`, `azure-sky-kingdom-state.md` with §7.4 "Military Command Structure", `ledger-character-side/corin-vale.md`) and their section numbers land (azure-sky-military §6.3 rank ladder, §6.4 unit ladder, §6.5 "The Unit Word: Squad", §6.7 where every named formation sits; gale-kingdom-military §6.1 rank ladder, §6.2 land, §6.3 sea, §6.4 air). Ledger content was not audited (other instances); only whether the pointers land.

AL-9 for this file (skill-index.json lines 14427 to 14437): `skill_id` equals the folder; `part` null; `domain` "reference"; `title` "Military Organization and Rank Reference (Real-World, US/UK)" equals the skill's H1; `consolidated` false; `reference_only` true (a field no other row has); `output_path` correct; `area_count` 0 and `areas` [] (agrees with "R-blocks are not canon Areas"). The file is registered, 44th of 44 `skill_id` rows (Grep count 44 = 43 Part skills + this one = the 44 skill folders). It has no entry in dependency-graph.json (Grep of the id, `"part": null` and `reference_only`: 0 hits), domain-map.json (Grep of "military", "rank", "reference": only Part 5's "rank authority" at line 36 and Part 22's "reference ranges" at line 138) or ledger-architecture-map.json (Grep of "reference" and "military": 0 hits), which is right for a non-Part.

STANDING OF THE REFERENCE SKILL, as the guardrails and the manifest give it (the launch prompt's question)
- guardrail-consolidated-skill-reading.md lines 47-48 is the only guardrail that names it: "One non-canon skill sits beside the 43 ... the only skill in the `reference` group. It has no Part number, is not counted among the 42, and is never cited as canon." Standing: non-canon, no Part number, uncounted, never cited as canon.
- guardrails/_index.md never mentions it (Grep "reference": 0 hits). guardrail-authority-tier-system.md never mentions it and assigns tiers to Parts only; the skill's own header "Authority Tier: None" is a third status the tier guardrail has no place for. guardrail-domain-ownership.md: domain-map.json has no row for it, consistent with non-canon.
- Manifest: registered as a `reference_only` row with `part: null` and `consolidated: false`; absent from the other three manifest files.
- The skill says of itself: not a Part, no authority, never overrides a canon skill, ledger or ruling, not a naming mandate, not a source of canon facts (lines 9, 21-24, 629-633, 646).
- Used in canon anyway: Part 23 Rule 4.7.2 ("Unit sizes and ranks follow `reference-military-organization-and-rank`", society-affiliation-law line 306); Part 37's Registry C template (ledger-schema-law line 1195, "named from the shared ladder of `reference-military-organization-and-rank`"); `ledger-people-society-affiliation/_index.md` line 111 ("`reference-military-organization-and-rank` R3"). The Gale military ledger cites it "generically" and says nothing depends on it (gale-kingdom-military.md line 132). No command, agent, doc page or other guardrail names it.

Do the counts of skills and Parts allow for it?
- Allow for it: guardrail-consolidated-skill-reading.md line 12 (43 Parts, 2-33 and 35-45; 32 + 11 = 43, table has 43 rows) and line 47 ("beside the 43"); guardrail-authority-tier-system.md (its Tier 0 list of 4 Parts and Tier 1 list of 39 Parts sum to the same 43 Parts and count no skills); skill-index.json (44 rows = 43 + 1, the reference row flagged); `skills/` (44 folders).
- Do not allow for it: guardrail-consolidated-skill-reading.md line 48 "not counted among the 42" (same paragraph as "the 43"); lines 65 and 67 "no layer beneath the 39" and "The canon skill layer is 39 files"; guardrails/_index.md line 95 "42 in total" and line 86 "43 skills in all" (true as a count of Part skills, but the index never mentions the 44th, so two different totals stand in one file); the skill's own lines 21 and 633 ("forty" and, in the same paragraph, "thirty-nine"). Filed as SK13-F19.

FINDINGS FOR FILE 3 (and the standing question)

[SK13-F19] Minor | cat 2 (the count is owned by the guardrail; the skill repeats it) | .claude/guardrails/authority/guardrail-consolidated-skill-reading.md:48 | STRUCTURAL: yes
 Quote: "It has no Part number, is not counted among the 42, and is never cited as canon."
 Wrong: the same paragraph says "beside the 43" (line 47) and the rule says 43 Parts have skills (line 12), so "the 42" is stale. Lines 65 and 67 still say "There is no layer beneath the 39" and "The canon skill layer is 39 files and nothing else". Other places with a stale total: guardrails/_index.md:95 ("42 in total"); reference-military-organization-and-rank/SKILL.md:21 ("one of the forty consolidated canon skills") and :633 ("one of the forty consolidated canon skills ... does not alter the canon skill count of thirty-nine": forty and thirty-nine in one paragraph). The right figures are 43 Part skills plus 1 non-canon skill = 44 folders. Minor, not Major: the guardrail's own table and lines 12 and 47 carry the right number, and none of the stale figures changes a rule; no agent acts on the number. Also in CG01's lane (category 2); one cause, filed once.

[SK13-F20] Minor | cat 1 | .claude/skills/reference-military-organization-and-rank/SKILL.md:638 | STRUCTURAL: yes
 Quote: "Its absence from `canon-manifest/skill-index.json` is expected and is not a defect."
 Wrong: the manifest registers it, as the 44th row (skill-index.json lines 14427-14437, `"reference_only": true`, `"part": null`, `"area_count": 0`). Appendix B also says the file "should not be registered there as though it were a Part": the row is flagged reference-only and is not registered as a Part, so that half agrees; the "absence is expected" half is false. A CCIA pass that reads Appendix B would call the row a defect, and the CCIA guardrail makes the manifest reconciliation mandatory.

[SK13-F21] Minor | cat 1 | .claude/skills/society-affiliation-law/SKILL.md:306 | STRUCTURAL: yes
 Quote: "Unit sizes and ranks follow `reference-military-organization-and-rank`"
 Wrong: a canon Part (Part 23 Rule 4.7.2) and the canon schema (Part 37, ledger-schema-law line 1195) make the reference skill the source for unit sizes, ranks and rung names, and a ledger index cites its "R3" (`ledger-people-society-affiliation/_index.md:111`). The guardrail says it is "never cited as canon" and the skill says "An `R`-number never appears in a canon citation" (line 28) and that Part 22 Area 5.4 "governs, not the tables below" (line 22). Followed literally, Rule 4.7.2 gives a battalion commander the reference's Lieutenant Colonel (R3.1), where Part 22 Area 5.4 gives Tactical Command (battalion) a Major (society-faction-law line 362). The skill's yield clause resolves this in Part 22's favour, so the rules can both be followed, but only through the reference's own disclaimer. Needs an author decision: either a canon Part may point at the reference (then the guardrail and the skill's disclaimers change) or the pointers go. Also at: ledger-schema-law:1195; ledger-people-society-affiliation/_index.md:111. Minor, not Major: the yield clause settles the one conflict I could construct, and the Gale ledger records that nothing depends on the reference.

[SK13-F22] Minor | cat 1 | .claude/skills/reference-military-organization-and-rank/SKILL.md:602 | STRUCTURAL: yes
 Quote: "Every kingdom uses the same real rung words: squad, platoon, company, battalion, regiment, brigade, division."
 Wrong: R10 (lines 600-607) is the only part of the file that reads as rules, and they compete with what the file says of itself and with two Parts. (1) Overview line 23 says "It is not a naming mandate", and Appendix C says R10 "does not make this file a source, an authority" (line 646); rule 1 is a naming rule for every kingdom, rule 2 coins a ruling ("Pairfile is not a rung name and not a saga term"), rule 6 reserves "Wing". (2) Rules 4 and 5 instruct audits and ledgers: "no audit raises the two against each other"; "a ledger that labels either at another tier is corrected to Part 22 Area 5.4, not recorded as a divergence" (line 606). Part 22 Area 5.4 says only "All MSF factions use a variant of the command chain hierarchy" and calls its Floor column "indicative" (society-faction-law lines 353 and 367), so "governs ... in every kingdom and every arm" is stronger than the Part. (3) Part 28 gives naming freedom (the Overview's own citation). The six rules restate the author rulings recorded in the ledgers (azure-sky-military.md header rulings (2), (3), (6) and §6.5) and add the audit and ledger-correction instructions; the ledgers say they are the authority. Same content in two places, with the audit instructions only in the file that disclaims authority. The frontmatter description and the Overview's "three jobs" never mention R10, so a reader of the description would not know the file holds rules. Minor, not Major: the file's disclaimers and the guardrail both rank it below every Part and ledger, so no gate follows R10.

[SK13-F23] Info | cat 1 | .claude/skills/reference-military-organization-and-rank/SKILL.md:615 | STRUCTURAL: yes
 Quote: "Naval (the Long Coast Fleet, Gale only)"
 Observation: the pointer table sends the naval domain to `gale-kingdom-military.md` §6.3 only. `azure-sky-military.md` §6.7b ("THE FLEET — the southern coast, author-ruled", lines 371-379) records that Azure Sky keeps a standing fleet on its southern coast, with no rung, strength or rank ladder established. The row is true for the Long Coast Fleet and for any naval ladder (only Gale has one) but gives an auditor no pointer to the Azure Sky fleet record.

[SK13-F24] Info | cat 1 | .claude/skills/reference-military-organization-and-rank/SKILL.md:53 | STRUCTURAL: no
 Quote: "Block R10 is the only part of this file that touches the saga."
 Observation: two other places state saga facts outside R10: line 226 "Because the saga has a standing fleet and land forces that interact with it" and line 435 "relevant because the saga has Space Forces". R10.1 line 617 says no saga space force exists in any ledger and Part 22 Area 6 names Space Forces only as a faction category, so line 435 reads against it.

[SK13-F25] Info | cat 2 | .claude/guardrails/authority/guardrail-authority-tier-system.md:41 | STRUCTURAL: yes
 Quote: "Tier 1 — Domain Authority: Parts 2–27, 30–33, 35, 37–38 and 40 to 45"
 Observation: the tier guardrail covers Parts only and says "Tier 0/1 assignment is fixed by this guardrail, not self-declared". The reference skill declares "Authority Tier: None — Reference Resource" (SKILL.md line 9), a status the tier system does not define, and guardrails/_index.md does not mention the skill at all. Its standing therefore rests on one guardrail paragraph (consolidated-skill-reading lines 47-48), the manifest flag and its own text. Not wrong (a non-Part cannot take a tier); stated here because the launch prompt asked what standing the guardrails give it.

## OUTSIDE MY GROUP (one line each)

FOR ANOTHER INSTANCE: CG01 (guardrails): the stale skill counts of SK13-F19 (consolidated-skill-reading:48, :65, :67; _index.md:95) and the two totals in `_index.md` (line 86 "43 skills in all" against line 95 "42 in total"); the tier guardrail has no sentence on non-Part skills (F25).
FOR ANOTHER INSTANCE: CM01 (manifest): domain-map.json:138 lists faction CS%/TS% reference ranges under Part 22 though Part 31 Area 21.8 holds them (F16); skill-index `related` arrays carry one edge per Part and the Part 22 edge text comes from the reverse graph edge (F18); dependency-graph.json holds edges between Part 21 and only Parts 1, 13, 22, 25, 31, 37, 41 (F07); the reference row is the only row with `reference_only` and `part: null`, and 7 of 44 rows carry `canon_version`.
FOR ANOTHER INSTANCE: the instance reading society-affiliation-law (Part 23): Rule 4.7.2 line 306 makes the reference skill a source for unit sizes and ranks (F21); and the instance reading ledger-schema-law (Part 37): line 1195 the same (F21).
FOR ANOTHER INSTANCE: instances reading energy-relics-and-artifacts-law:990, energy-substance-law:561 and :1430, synergy-cultivation-technology-law:840 and :1283, technology-science-law:347, technology-vehicle-law:832: "40+ affinity types" against Part 4's "closed at 50 types" (F11).

## TOTALS (for the final reply)

Files read in full: 3 of 3 (society-civilization-law 1,291 lines; society-faction-law 1,409 lines; reference-military-organization-and-rank 646 lines). NOT READ: none.
Critical 0 | Major 0 | Minor 16 (F01 to F07, F12 to F16, F19 to F22) | Info 9 (F08 to F11, F17, F18, F23 to F25)

Count check: F01 Min, F02 Min, F03 Min, F04 Min, F05 Min, F06 Min, F07 Min, F08 Info, F09 Info, F10 Info, F11 Info, F12 Min, F13 Min, F14 Min, F15 Min, F16 Min, F17 Info, F18 Info, F19 Min, F20 Min, F21 Min, F22 Min, F23 Info, F24 Info, F25 Info = 25 findings: Minor 16, Info 9.

Category charge: F16 and F18 are category 3 (manifest), F19 and F25 are category 2 (guardrails); the other 21 are category 1. If the orchestrator merges with CG01 and CM01 on shared causes (F19, F16, F18, F07), those lose their duplicates there.

Severity notes: nothing reached Major. The nearest candidates were F21 (canon Parts 23 and 37 using a non-authority as a rule source, held at Minor because the reference's own yield clause resolves the one rank conflict I could construct) and F19 (stale skill counts, held at Minor because no agent acts on the number). No Critical: no forbidden realm vocabulary in any of the three files (Grep of the ten terms: 0 hits each), no unauthorized script, no data-loss route, no Tier 0 breach.

Findings checked and dropped (no evidence of a fault): Part 21 Area 4.3 and 21.4 arithmetic; Part 21 Area 8 EA lines against Area 2.3 and the formula (a CCT-11 civilization with civilization-wide Divine Liquid is reachable at the Apex edge, for example CA 11, TA 11, EA 16, LA 11, SA 8 gives 12.5 - 1.0 = 11.5, which rounds down to CCT-11); Part 21 Rule 10.4.4 against Part 27 Area 2.2 (different consequence domains, physical against systemic); Part 8 Tier 8 "Dyson-scale" against Area 2.2's TA-8 label (Part 8 Section 3.9 says the same); Part 14 Area 5.2 against Area 8 CCT-8 "communication lag" (Part 14 gives Tier 8 pre-FTL lag in years and FTL comms only at 1-5 light-years); Part 22 Area 6 FPT and SCL ranges (P22-4 says the Area's own Scale table governs); Part 22 Area 11.3.2 vault table (Part 12 Area 9.1 says take the higher).
