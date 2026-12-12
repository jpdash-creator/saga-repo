# /run-canon-audit 2026-12-12: instance SK18 log

- Instance: SK18 (section A, skill instance)
- Lane: CCIA and ALCA rule-facing
- Category: 1 (Skills)
- Date: 2026-12-12
- Mode: read-only audit; this log is the only file written.
- File group (each SKILL.md read in full; manifest rows in `canon-manifest/skill-index.json`):
  - `.claude/skills/narration-novel-thematic-law/SKILL.md` (Part 36, Tier 0), manifest lines 6464 to 6663
  - `.claude/skills/ledger-schema-law/SKILL.md` (Part 37), manifest lines 6664 to 6784
- Extra checks set by the launch prompt:
  - Part 37: Ledger Folder Registry (Area 4) names exactly the 22 `ledger-*` folders on disk; every template Areas 2 and 3 promise is present; the thresholds it numbers agree with `guardrails/ledger/guardrail-ledger-schema-law.md`.
  - Part 36: Cardinal Sins (Area 2.2), Vitality Sins (Area 17.2) and the dimensions of Check #16 and Check #19 agree with `guardrails/quality/guardrail-tier0-narrative-quality.md`.

## RESULT SUMMARY

- Files read in full: 2 of 2. NOT READ: none.
- Counts: Critical 0 | Major 0 | Minor 11 | Info 6 (observations I-1 to I-6; none scored).
- Both extra checks pass: the Ledger Folder Registry names exactly the 22 folders on disk; all 23 templates promised by Areas 2 and 3 are present; the thresholds agree with the guardrail; the Check #16 and Check #19 dimensions and the Cardinal and Vitality Sins agree with the tier-0 guardrail except one label (SK18-F04).
- AL-6: no forbidden realm term in either file ("Nascent" at Part 37 lines 797 and 799 is the Part 21 civilization phase word, a plain adjective, not a realm name).
- Cross-Part citations: every numbered Rule, Law or Standard cited by either Part was looked up by Grep in the cited skill: Part 36 143 of 143 found; Part 37 about 105 of about 105 found. Area and section locators looked up as a spread: about 185 of about 200 for Part 36 and about 60 of about 65 for Part 37, all found. Where a claim was checkable the cited text says what is claimed.

## Guardrails and protocol read first

`temp/run-canon-audit-protocol.md`, `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`, `ledger/guardrail-ledger-schema-law.md`, `quality/guardrail-tier0-narrative-quality.md`, and the Gate 1 check list of `audit/guardrail-audit-gate-law.md` lines 20 to 131 (targeted, to verify check numbers).

## Disk facts taken by this instance

- `ledger-*` folders under `story-memory/` (Glob `**/_index.md`, plus a whole-tree Grep that excluded manuals, calibration and session-log): exactly 22, namely ledger-character-hero, -monster, -side, -villain; ledger-energy-relics-artifacts; ledger-manuals; ledger-named-items; ledger-named-moves; ledger-people-society-affiliation, -civilization, -faction; ledger-society-information; ledger-technology-growth, -scale, -science, -vehicle, -weapon; ledger-worlds-calendar, -distance, -kingdom-state, -location, -travel.
- Other story-memory content seen: `phase-section-part-chapter-area-specs/`, `cdl2-density-tracking/phase-1/section-1-aggregate.md`, `grep.exe.stackdump` (loose file), `session-log/` and `calibration/` (not read).
- Skill folders: the Part to skill table has Parts 2 to 33 and 35 to 45 (43 canon skills) plus `reference-military-organization-and-rank` (44 folders). skill-index.json holds parts 35 and 40 to 45 and no part 1 or 34.

---

## FILE 1: narration-novel-thematic-law/SKILL.md (Part 36)

READ IN FULL: .claude/skills/narration-novel-thematic-law/SKILL.md (1750 lines; read lines 1-1750 in seven chunks, last line 1750 is Rule 27.11.1)

### Checks made

- Frontmatter: `name: narration-novel-thematic-law` equals the folder name. The description matches what the Part governs (27 Areas, Eight Cardinal Sins, Four Vitality Sins, Check #16 across 16-A to 16-K and 16-DP, Check #19). OK.
- Area numbering: Areas 1 to 27 present once each, in order (Grep of `^## Area`). Rule numbering inside Areas 6, 11, 18 to 27 has no gap and no duplicate. Subsection numbering 15.1 to 15.7, 16.1 to 16.6, 17.1 to 17.5, 18.1 to 18.4, 19.1 to 19.7, 20.1 to 20.7, 21.1 to 21.5, 22.1 to 22.4, 23.1 to 23.4, 24.1 to 24.4, 25.1 to 25.4, 26.1 to 26.6, 27.1 to 27.11: no gap.
- AL-9 manifest rows (skill-index.json 6464-6663): `skill_id`, `part` 36, `domain`, `title`, `output_path` (file exists), `area_count` 27 agree. All 27 Area numbers, titles and anchors agree with the headings. `line_count` (not on the protocol's compare list, checked as an extra) agrees for 26 of 27 Areas, computed as next heading line minus this heading line; Area 18 is 147 in the manifest and 150 on disk (headings at 1008 and 1158): finding SK18-F05. All 27 `related` arrays are empty.
- dependency-graph.json: the file names Parts by number (`authority_part`, `dependent_part`), not by skill id, so a Grep for the skill ids finds nothing. 14 edges involve Part 36 (lines 1026, 1068, 1207, 1229, 1250, 1257, 1263, 1270, 1277, 1284, 1291, 1298, 1305, 1781); each was read and agrees with the body (Area 13.4 and 15.5 for Part 38; Area 18 and Part 39 Layers L02, L07, L03; Areas 22, 23, 24, 25, 27.6; Rules 23.2.5 and 26.4.4; Areas 2.4, 14.1, 14.3, 16.6, 17.5(b) and 18 cited by Parts 28 and 29). domain-map.json lines 213-217: Part 36, `authority_tier` 0, sub_domains agree with the body.
- AL-6: Grep of the ten forbidden terms and "Nascent" over the file: no hit.
- Cross-Part citations: every numbered Rule, Law or Standard cited was looked up in the cited skill by Grep: 143 of 143 exist (Part 2: P2-Area-1, 1a, 2 to 7, Rules 2.3.3, 3.3, 3.3.4, 3.3.5, 4.3, 6.3.5, P2-4; Part 38: Rules 1.3.2, 2.2.1, 2.3.4, 2.3.5a/b/d, 2.4.2 to 2.4.6, 2.4.8, 2.4.10, 2.4.11, 3.6.1, 3.7.1, 3.7.2, 6.1.1, 6.1.4, 9.5.4, 10.3.3, 10.3.4, 11.3.2; Part 28: P28-10, N28-5 and N28-12 to N28-17, Rules 12.3.1 to 12.3.4, DP-1 to DP-10; Part 29: P29-6, P29-9, Rules 29.2.1.1/1b/1c/7/7a, 29.4.1.2/3, 29.4.4.1/1a/2/3/4, 29.12.2.1, 29.18.2.1, 29.18.3.1-7, 29.19.3.1-8; Part 39: Rules 39.3.3.4, 39.6.1.1, 39.11.1.1, 39.16.1.1, 39.21.1.1/2, 39.27.1.1, N39-5/7/8/12; Part 3: Rules 1.7.1 to 1.7.3; Part 30: P30-3/4/6/7/8/9/11/14, P30-L4/L5/L8/L9; Part 13: N13-1, Rules 27.3.1 to 27.3.5; Part 16: Rule 18.18.4.1, N16-14; Part 17: Rules 17.1.6.3, 17.8.6.1 to 17.8.6.8; Part 18: Rule 18.9.1.1, N18-4; Part 19: Rule 19.9.3.3; Part 24: N24-1/2/8; Part 25: N25-1/5/6). Content was read for Part 38 Rules 2.4.3 to 2.4.10 and 3.6.1, Part 28 N28-15, Part 29 Rules 29.4.4.2 to 29.4.4.4 and 29.12.2.1, Part 5 E3: the claims made by Part 36 hold (closer window of about one in three and 25% rate; epigram guide of about one; friction guide of three; E3 begins above 50 fighters). Area and section locators were also looked up by Grep: about 185 of about 200 exist with a title that fits the claim (Parts 2 to 6, 8 to 15, 17 to 20, 22 to 29, 30 to 33, 35, 39, 41). Not looked up: Part 16 Areas 13 and 16, Part 17 and 18 section 1.3 and 1.6, Part 21 beyond the Areas named, Part 31 Area 17 detail.
- Commands and files named by Part 36 exist: `/revise-area`, `/chapter-spec`, `/next-area`, `/consequence-audit`; guardrails `guardrail-authority-tier-system.md`, `guardrail-command-law.md` (the `[CANON AMENDMENT]` and `[REDRAFT AREA]` tokens present; "canon-compliance questions, which must be resolved, not skipped" at line 44 backs Area 14.3(d)), `guardrail-fcia.md` (Reader-Reveal Timing Law present), `guardrail-threshold-consultation.md`, `guardrail-plain-language.md`.
- Check numbers used in the Area 15.5 lookup (G1-#3 to #22) agree with the gate law's list of the 24 checks (gate law lines 23-60).
- Check #16 dimensions against `guardrail-tier0-narrative-quality.md` lines 34-47: the twelve dimensions and their order agree (16-A to 16-K plus 16-DP); the set that never FAILs (16-A, 16-C, 16-D except its content limit, 16-E, 16-F, 16-H, 16-K, 16-DP) agrees; 16-G and 16-I can FAIL Check #16 and Check #19, 16-J Read 1 blocks, 16-H fails neither: agrees. One label differs: finding SK18-F04.
- Check #19 against the guardrail lines 51-63: elements 19-1 to 19-5, counts over the Area, the qualitative half 16-G/16-H/16-I, the three-beat Friction Floor norm (Canon Amendment 2026-10-08) agree.
- Principles P36-1 to P36-4 agree word for word with the guardrail's list. The Eight Cardinal Sins (Area 2.2, sins 1 to 8) and the Four Vitality Sins (Area 17.2) are named in the skill's frontmatter, Area 15.1 and Area 17.1. No guardrail, agent or manifest file enumerates them (Grep of guardrails, agents and canon-manifest), so nothing there can disagree with them.
- Numbers stated twice agree: "two consecutive paragraphs" (3.1) and "a run past two" (16-B); "run of three" (4.3, 16-C); Area size 1,280 to 2,400 (2.4) with the gate law and Part 2 Rule P2-Area-7; "Eight checks follow Check #16" (16.1) with 24 checks.
- Residue scan: no TODO, FIXME, placeholder or merge marker in the file.

### Findings

**SK18-F01 | Minor | Category 1 | .claude/skills/narration-novel-thematic-law/SKILL.md:990 | STRUCTURAL: yes**
Evidence: "(3) re-issue Gate 1 with the revised prose and a clean **22**-check audit result" (line 990, two sentences after "(2) re-run the full **24**-check audit").
Stale Gate 1 check count. The Part says the Gate 1 sequence is 22 checks in three places while it says 24 elsewhere and the gate law says 24.
- also at line 854 (16.6): "the gate stays a 22-check sequence"; also at line 1372 (Rule 22.4.2): "An element that is absent auto-passes, and the 22 checks stay 22."
- Contrast line 679 (16.1: Checks #17 to #24 follow Check #16), lines 826 and 827 (16.4: "Re-run the full **24**-check audit") and `guardrails/audit/guardrail-audit-gate-law.md:23` ("a 24-check mandatory sequence").
Severity is Minor, not Major: the sentence group at line 990 itself names 24 in step (2) and defers to the gate law for the count, so an agent is unlikely to drop Checks #23 and #24; the stale number steers little. The same pattern of stale "stays N" statements sits in the gate law (see FOR ANOTHER INSTANCE).

**SK18-F02 | Minor | Category 1 | .claude/skills/narration-novel-thematic-law/SKILL.md:11 | STRUCTURAL: yes**
Evidence: "**Canon:** v10.0 · **Last Updated:** 2026-10-05" while the body carries "(plain vocabulary, 2026-10-06)" (lines 266, 477, 1045).
The Part's own metadata was not refreshed for the amendments after 2026-10-05.
- The body also carries "Canon Amendment 2026-10-08" (lines 730, 784, 963), "as amended 2026-10-16" (line 947), and Checks #23 and #24 (Parts 44 and 45, Canon Amendments 2026-10-17 and 2026-10-19) at line 679.
- also at line 12: "Governing Canon Parts Cross-Reference: Parts 2, 3, ... 39, 40, 41" ends at Part 41 while line 679 cites Parts 44 and 45; also at line 18: "all other Parts (2 to 33 and 35)".
- also at line 618 (Novel Elements Lookup row 4, Fights): the Canon column "P5; P6; P3 A7, A17; P33" and the Test column "G1-#7, #8, #16-D, #20; Combat; Named Moves & Techniques" lack Parts 44 and 45 and Checks #23 and #24, which the gate law (line 60) runs on every fight Area. The lookup adds no rule, so nothing is blocked; the row is incomplete.
One root cause: Part 36 was last refreshed before Parts 44 and 45 were registered.

**SK18-F03 | Minor | Category 1 | .claude/skills/narration-novel-thematic-law/SKILL.md:134 | STRUCTURAL: yes**
Evidence: Area 2.4 table, column "Read on the Area under audit alone": "Dimensions 16-D, 16-E and 16-F".
A table and its text disagree about where Dimension 16-D is read. The paragraph under the table (line 136) says an overlay is met "on those Areas read in order" when the scene type continues; 16-D's own result set includes "OPEN — [scene type or element] continues into the next Area; judged at the scene's last Area" (line 715); and 16.3 lists 16-D among the dimensions reported OPEN before the scene's last Area (line 806: "16-A, 16-D and 16-I"). Severity Minor: a 16-D craft finding never FAILs, and the later text is the more specific.

**SK18-F04 | Minor | Category 2 (owner: the guardrail; raised here because the launch prompt set the cross-check) | .claude/guardrails/quality/guardrail-tier0-narrative-quality.md:37 | STRUCTURAL: yes**
Evidence: "16-G Voice Signature" (line 37); line 55 "Part 29 Area 4's Voice Signature".
A dimension and a rule are named differently in the guardrail and in the skills. Part 36 names them "Dimension 16-G — Own-Signature Test" (line 729) and "19-3 | Own-Signature Test" (line 961), and Part 29 Rule 29.4.4.2 is "Own-Signature Test (countable)". No skill contains the phrase "Voice Signature" (Grep of all skills). The gate law says "voice-signature" for the same rule (`guardrails/audit/guardrail-audit-gate-law.md:45`). Same meaning, three labels; the skills are the source and the guardrail is the one that departs. also at `guardrail-audit-gate-law.md:45`.

### Observations (Info, not scored)

- I-1: Part 29 Rules 29.4.4.1 and 29.4.4.2 say a speaker whose lines contradict their recorded signatures "is reported for the author's ruling" (Part 29 lines 249 and 267) while Part 36 16-G says the dimension FAILs (line 730). Part 29 line 275 and Part 36 17.5 present these as two halves of one check (the countable half informs, the qualitative half FAILs), and the gate law and the tier-0 guardrail follow Part 36, so it reads as designed. Noted because the same lines are judged twice with two severities.
- I-2: Part 36 carries no whole-Chapter reading note (Canon Amendment 2026-10-07, `/create-chapter`): its Areas 2.4, 16.2 and 16.6 speak of stored Area files and "the scene's last Area". The gate law's Whole-Chapter Gate 1 section carries the adaptation, so nothing conflicts.
- I-3: All 27 `related` arrays for Part 36 in skill-index.json are empty (612 arrays are empty manifest-wide); the dependency graph carries the edges.

---

## FILE 2: ledger-schema-law/SKILL.md (Part 37)

READ IN FULL: .claude/skills/ledger-schema-law/SKILL.md (2396 lines; read lines 1-2396 in twelve chunks, last line 2396 is the Appendix B quote)

### Checks made

- Frontmatter: `name: ledger-schema-law` equals the folder name; description matches the Part (seven Areas, twenty-three templates, 22 folders, four-step amendment protocol, dependency table). OK. The header carries no `Canon:` or `Last Updated:` line, so there is no version date to compare.
- Area numbering: Areas 1 to 7 once each, then Appendix A (A.1 to A.5) and Appendix B, all present as the Overview promises. Thresholds in Area 1: C-1, C-2, C-3, M-1, M-2, M-3, L-1, L-2, F-1, V-1, O-1 to O-6, D-1, no duplicate and no gap in any series.
- Templates promised (launch prompt check): Area 2 promises eleven, 2.1 Side Character (line 114), 2.2 Villain (384), 2.3 Hero (406), 2.4 Location (442), 2.5 Kingdom-State (537), 2.6 Faction (669), 2.7 Civilization (763), 2.8 Relics and Artifacts (884), 2.9 Technology-Weapon (978), 2.10 Technology-Vehicle (1049), 2.11 Abbreviated Registry Entry (1120). Area 3 promises twelve, 3.1 Travel (1228), 3.2 Distance (1306), 3.3 Affiliation Agreement (1380), 3.4 Information (1468), 3.5 Technology-Scale (1547), 3.6 Technology-Growth (1626), 3.7 Technology-Science (1703), 3.8 Named-Item Register (1783), 3.9 Named-Move Register (1817), 3.10 Monster (1850), 3.11 Calendar (2072), 3.12 Manual (2195). All 23 present; the protocol's template line table matches these headings. Each entity template carries a Lore block (Part 28 Area 17) and an Events Log; the Kingdom-State, Faction, Location and Civilization templates carry the Collective Behavior Code note or addendum as the guardrail says.
- Ledger Folder Registry (Area 4, lines 2224-2251): 22 rows, each `Active`; totals "22 / 0 / 22". Compared with the 22 `ledger-*` folders on disk: identical sets, none missing, none extra. The ordinals (eighteenth named-items, nineteenth named-moves, twentieth monster, twenty-first calendar, twenty-second manuals) match the table order and `domain-map.json` line 228. The Area 3 table (lines 1206-1219) names the same 12 folders for Area 3 and Area 2 names the other 10. The Area 3.8 Types vocabulary is 14 names, as the guardrail says.
- Thresholds against `guardrail-ledger-schema-law.md`: C-1, C-2, C-3, M-1 to M-3, O-4, O-5, O-6 and D-1 are numbered and described the same way in both (Tier C and D routing, the C-2 non-sentient-monster clause, Hero ledger manual only, Named Move not a named item, Manual Ledger CSV, calendar rows made at Gate 2). The guardrail's "22 active ledger types, ten in Area 2 and twelve in Area 3" and "Tier D table = six columns plus four" agree with Part 37. domain-map.json line 228 lists the same thresholds. One count differs in kind: finding SK18-F07 (thirteen-section).
- AL-9 manifest rows (skill-index.json 6664-6784): `skill_id`, `part` 37, `domain`, `title`, `output_path` (file exists), `area_count` 7 agree; Area numbers, titles and anchors agree for all 7. `line_count` differs for 5 of 7 Areas (finding SK18-F05). The ten `related` edges of Area 1 name Part 3 Areas 1 to 10, which exist, but conflict with Appendix A (finding SK18-F06).
- dependency-graph.json: about 53 edges involve Part 37 (dependent: lines 598-745, 1179, 1361, 1375, 1564, 1571, 1620, 1788, 2012; authority: lines 753, 1033, 1348, 1355, 1369, 1558, 1691, 1922, 2027, 2139). Each topic was read. They agree with the body: Area 3.8 and O-4 with Part 28 Rule 20.8, Area 3.9 and O-5 with Part 6 Rule 6.5, Area 3.10 and M-1 to M-3 with Part 40, Area 3.11 and D-1 with Part 41 Area 9, Area 3.12 and O-6 with Part 42, Area 21.3 to 21.12 of Part 31 exist. The edges to "Part 1" (lines 597-603 and 752-756) name a Part with no skill: see FOR ANOTHER INSTANCE. The Part 43 edge (line 2026) has no counterpart in Area 7: finding SK18-F09. domain-map.json lines 225-229: tier 1 and sub_domains agree.
- AL-6: Grep of the ten forbidden terms and "Nascent": two hits for "Nascent" at lines 797 and 799, both the Part 21 civilization phase word ("Nascent / Established / Apex"; Part 21 Area 3.3 heading "CTD Phases: Nascent, Established, and Apex"), a plain adjective and not a realm name: not a hit.
- Cross-Part citations: every numbered Rule, Law or Standard cited was looked up in the cited skill by Grep: about 105 of about 105 exist (Part 19: 19.6.1.1, 19.1.2.3 to 19.1.2.7, 19.9.2.1; Part 39: 39.4.3.1, 39.4.3.2a, 39.4.3.4, 39.18.1.2, 39.23.1.1, 39.30.1.1, 39.34.1.3, 39.35.1.3, 39.41.5.2, P39-10, N39-12, N39-13; Part 40: 40.1.1.1/2, 40.2.1.1, 40.2.2.1, 40.3.4.2, 40.4.1.1/3, 40.6.1.4, 40.6.2.3, 40.7.3.1/2, 40.8.1.2, 40.8.4.1, 40.11.4.1, 40.11.5.1, 40.11.6.1, 40.12.2.1, 40.12.3.1, 40.13.1.1, 40.13.2.2; Part 43: 43.4.2.1, 43.4.3.1, 43.6.1.1, 43.6.2.1; Part 42: 42.10.1.1, 42.10.2.1, 42.10.3.1, 42.10.4.3, 42.10.5.6, 42.10.8.1, 42.10.9.1, 42.12.2.3, 42.12.5.1, 42.16.3.3, 42.16.7.1; Part 41: 41.1.3.4, 41.2.2.3, 41.3.2.1, 41.5.4.1, 41.8.1.2, 41.9.3.1, 41.9.4.3, 41.9.5.2; Part 18: 18.6.3.2, 18.6.3.3; Part 28: 20.8.1, 20.8.2, 20.8.7; Part 12: 2.2.3; Part 11: 4.5.1 to 4.5.6; Part 6: 6.5.1, 6.5.1a, 6.5.2, 6.5.3, 6.5.6, sections 6.2 and 6.4, 12.3.5; Part 2: 3.2.1; Part 29: 29.4.1.2, 29.4.4.1; Part 16: 16.16.2.1/2, 16.16.3.3, 16.16.4.2, 18.18.4.1 to 18.18.4.4, 18.18.6.1, 18.18.7.1 to 18.18.7.3; Part 17: 17.7.1.1; Part 20: 20.3.7.5; Part 22: 22.2.1, 19.3.1; Part 23: 4.7.1; Part 25: 29.3.6; Part 36: 27.6.2; Part 38: 1.3.1, 1.3.2, 1.4.1, 1.4.2, 3.6.1). Area locators looked up: about 60 of about 65 (Parts 3, 4, 11, 13, 16, 17, 18, 19, 20, 21, 22, 31, 39, 40, 41). Not looked up: Part 13 Area 2.2, Part 14 and 15 Area 13, Part 24 Area 4.1.
- Paths named by Part 37 exist: `character-kits.csv`, `characters.csv`, `eligibility-rules.md`, `_design-cultivation-axis.md` and `cultivation/affinities.csv` under `ledger-manuals/`; `canon-manifest/ledger-architecture-map.json`; guardrails `guardrail-ledger-schema-law.md`, `guardrail-authority-tier-system.md`, `guardrail-session-log-not-canon.md`, `guardrail-ledger-update-law.md`, `guardrail-alca.md`, `guardrail-audit-gate-law.md`, `guardrail-plain-language.md`, `guardrail-command-law.md`; commands `/force-ledger-audit` (C-38 in the command law table line 168), `/new-character`, `/update-ledger`, `/reset-story`, `/reset-ledgers`, `/hard-reset`; the non-canon skill `reference-military-organization-and-rank`.
- Residue scan: no TODO, FIXME, placeholder or merge marker in the file. There is no "closing audit note" in this Part or in Part 36.

### Findings

**SK18-F05 | Minor | Category 3 (owner: the manifest) | .claude/canon-manifest/skill-index.json:6677 | STRUCTURAL: yes**
Evidence: `"line_count": 77` for Part 37 Area 1 (heading at skill line 32, next heading at 112, so 80 lines).
The `line_count` field is stale for 6 of the 34 Areas of the two Parts; the other 28 agree exactly, which fixes the counting method. Part 37: Area 1 manifest 77, disk 80 (line 6677); Area 2 manifest 1071, disk 1090 (line 6745); Area 3 manifest 981, disk 1018 (line 6752); Area 4 manifest 49, disk 52 (line 6759); Area 7 manifest 85, disk 86 (line 6780); Areas 5 (28) and 6 (10) agree. Part 36: Area 18 manifest 147, disk 150 (line 6596; headings at 1008 and 1158). The skills grew after the manifest was last generated (63 lines in Part 37, 3 in Part 36). `line_count` is not on the protocol's compare list; it is reported because the consolidated-skill-reading guardrail says each Area entry carries it. also: Part 36 Area 18 at line 6596.

**SK18-F06 | Minor | Category 3 (owner: the manifest) | .claude/canon-manifest/skill-index.json:6678 | STRUCTURAL: yes**
Evidence: Area 1 `related` holds ten edges `"consolidated": "cultivation-power-and-lifespan-law" ... "relation": "HARD"` (Areas 1 to 10); Areas 2, 5 and 7 have `"related": []`.
The manifest and the skill disagree about which Area carries the HARD relation to Part 3. Part 37 Appendix A.1 (line 2362-2366) says the shared HARD table, "cultivation-power-and-lifespan-law §Areas 1 to 10 | HARD | Character schema templates include the Cultivation Realm field", belongs to Areas 2, 5 and 7, and Appendix A.2 (line 2368-2372) says Area 1 has only a SOFT relation: "No Area-level dependency". The manifest has it the other way round.

**SK18-F07 | Minor | Category 1 | .claude/skills/ledger-schema-law/SKILL.md:120 | STRUCTURAL: yes**
Evidence: "Area 2.1 carries thirteen sections: Sections 1 to 10, Section 11 ... Section 12 ... and Section 13" while the template block of the same Area ends with "## Section 14 — Evolution Entries (L)" (line 370).
A section count is given two ways. The character templates are called thirteen-section in 8 places of this Part (also at lines 120 (three times), 393, 414, 1221, 1857, 2265) but Section 14, Evolution Entries (Part 43, added 2026-10-06), is "present and required" in the Villain (line 402), Hero (line 438), Monster (line 2048) and Side Character (line 370) templates, and every hero ledger on disk has a Section 14 (Grep of `ledger-character-hero`). also at `guardrails/ledger/guardrail-ledger-schema-law.md:91 and 94` ("Character ledgers are thirteen-section"), which never mentions Section 14, and at `canon-manifest/ledger-architecture-map.json:139`. Severity is Minor, not Major: the template block shows Section 14 and the ledgers on disk carry it, so "thirteen-section" works as a legacy name and steers nothing in practice. The guardrail outranks the skill on a conflict (guardrails/_index.md), so a literal reader of the guardrail alone would omit Section 14.

**SK18-F08 | Minor | Category 1 | .claude/skills/ledger-schema-law/SKILL.md:11 | STRUCTURAL: yes**
Evidence: "**Governing Canon Parts Cross-Reference:** Parts 3, 4, ... 33, 34, 35, 36, 38, 39, 40, 41, 42".
The Part's Part-range statements are stale or wrong; one root cause, not refreshed after Parts 43 to 45 were registered.
- Line 11 lists Part 34, which does not exist (the Part to skill table jumps from 33 to 35; skill-index.json has no part 34; this is the only skill that writes ", 34, 35"), and stops at Part 42.
- also at line 12: "Parts 38–42"; also at line 104 (Area 1.6 step 1): "Cross-reference Parts 1–41 to identify the governing Part for this entity type", but the Parts run 2 to 33 and 35 to 45, with no Part 1 skill; also at line 1202 and in the manifest title: "Additional Ledger Types from Parts 1–37 Review" (a historical title).
- also at line 22: a quotation of `guardrail-authority-tier-system.md`: "Tier 1 — Domain Authority: Parts 2–27, 30–33, 35, 37–38 and 40 to 42", while that guardrail line 41 now reads "... and 40 to 45".

**SK18-F09 | Minor | Category 1 | .claude/skills/ledger-schema-law/SKILL.md:2312 | STRUCTURAL: yes**
Evidence: Area 7 "Cross-Part Dependency Table" (lines 2312-2354) has rows for most Parts from 3 to 33, for Parts 38, 39, 40, 41 and 42, and for Part 18 Area 6.3, but no row for Part 43, while Part 43's own table says "| Canon-Part 37 | Part 43 → Part 37 | Section 14, Evolution Entries, is added to the character ledger schema. |" (`character-evolution-law/SKILL.md:192`, HARD at line 206) and `dependency-graph.json:2026-2029` records the edge as HARD.
The dependency Part 37 itself relies on (Section 14 in four templates, lines 370, 402, 438, 2048) is missing from the table that claims to enumerate every Part feeding the schema.

**SK18-F10 | Minor | Category 1 | .claude/skills/ledger-schema-law/SKILL.md:419 | STRUCTURAL: yes**
Evidence: Area 2.3 "Soul Rung (Part 4), Meridian Root (Part 4), Heart Level (Part 4)" against Area 3.10 line 1899 "**Meridian Root (Part 3 Area 5):**".
One field is given two owners inside the Part. Part 3 Area 5 (Cultivation Talent) defines Meridian Root, and Part 4 itself cites "Meridian Root (Canon-Part 3, Area 5)" (`cultivation-affinity-heart-and-soul-law/SKILL.md:516`). The hero template's "(Part 4)" label departs from the owner; also in the dependency graph edge at line 611-615 ("Meridian Root ... (Part 4)").

**SK18-F11 | Minor | Category 1 | .claude/skills/ledger-schema-law/SKILL.md (no line; absence) | STRUCTURAL: yes**
Evidence: `guardrails/audit/guardrail-alca.md:43` "a ledger's required 'Forbidden Realm Vocabulary' statement" and `guardrails/authority/guardrail-prohibited-creative-acts.md:41` "the required 'Forbidden Realm Vocabulary' statement in a ledger".
Two guardrails exempt the terms inside "the required 'Forbidden Realm Vocabulary' statement in a ledger", but no template of Part 37, the schema authority, requires such a statement (Grep of Part 37 for "Forbidden Realm": 0 hits) and no character ledger carries one (0 hits in `ledger-character-*`); one location file does (`ledger-worlds-location/sol-star-system.md`, 3 hits). The exemption points at a requirement that no schema states. Severity Minor: the exemption only covers where the terms may be named; nothing is steered. also at the two guardrail lines.

### Observations (Info, not scored)

- I-4: Part 37 Area 3.3 (line 1387) says "the seven numbered sections below are the layout of the agreement files; an agreement file takes Section 8 when next touched" while the template below shows eight sections, Section 8 being the Lore block. The sentence reads as describing existing files, so it is not reported as a finding.
- I-6: Part 37 names "Registry A" at lines 1180, 1188 and 1195 but defines only Registry B and Registry C; Registry A ("Named Affiliation Agreements") is defined in `ledger-people-society-affiliation/_index.md:47` and in no skill. A reader can infer it is the agreement table of Area 3.3, so it is not scored.
- I-5: Area 2.11's villain registries (line 1172) call the "Moved from the Monster Ledger" table "A fourth table" after naming a Tier A and B table, a Tier not yet mapped table, a Tier C table and a Tier D table (five tables); the ordinal is loose, the tables are all named.

---

## FOR ANOTHER INSTANCE

- CG01 (guardrails): `guardrails/audit/guardrail-audit-gate-law.md:25` says "the count stays 22" (inside the Check #4 text) and `:125` says "The count of checks is 23", while line 23 and the rest say 24 (same stale-count pattern as SK18-F01).
- CG01 (guardrails): `guardrails/authority/guardrail-consolidated-skill-reading.md:65-67` says "There is no layer beneath the 39 ... The canon skill layer is 39 files and nothing else" while line 12 of the same file says "There are 43 of them"; `guardrails/_index.md:95` says "42 in total" while `_index.md:86` says "43 skills in all"; disk has 44 skill folders (43 canon plus `reference-military-organization-and-rank`).
- CM01 (manifest): `canon-manifest/dependency-graph.json` has 40 fields naming "Part 1" (including Part 37 edges at lines 597-603 and 752-756, "Part 1 Area 5.4/5.5") while no Part 1 skill exists (the Part to skill table starts at 2); `canon-manifest/ledger-architecture-map.json:139` carries "thirteen-section" (see SK18-F07).
- SK instance holding Part 39: `skills/character-behavioral-synthesis-law/SKILL.md:11` "Last Updated 2026-10-05" while the body carries dates 2026-10-06 and 2026-10-16 (lines 83, 1821, 6164, 6201): the same stale-header pattern as SK18-F02.
- HA (agents): `agents/continuity-checker.md:499-507` limits the Section-wide search for 16-J Read 2 item (l) to "the last Area of a Chapter" while `guardrails/audit/guardrail-audit-gate-law.md:74` and Part 36 16-J item (l) (line 761) say it is made at each Area.
- Ledger/tools instance: `.claude/story-memory/grep.exe.stackdump` is a loose file in the `story-memory/` root (Minor stray file); `.claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md` exists although the story is unwritten (the folder is named by commands and agents, so it is lawful, but the file is not in the protocol's inventory and should be checked for clean-slate residue).

## NOT READ

None. Both files were read from first line to last.
