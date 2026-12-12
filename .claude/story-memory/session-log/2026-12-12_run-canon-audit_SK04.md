# /run-canon-audit 2026-12-12: instance SK04 log

- Instance: SK04
- Lane: CCIA and ALCA rule-facing (read-only skill instance, protocol section A)
- Category: 1 (Skills)
- Date: 2026-12-12
- File group (each `SKILL.md` read in full; manifest rows in `canon-manifest/skill-index.json`):
  - `skills/technology-growth-law/SKILL.md` (Part 9), manifest lines 1297 to 1480
  - `skills/technology-science-law/SKILL.md` (Part 10), manifest lines 1481 to 1664
  - `skills/technology-weapon-law/SKILL.md` (Part 33), manifest lines 6206 to 6403
- Read-only: this log is the only file written.

## Progress

Guardrails read first: `_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`,
`authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`,
`authority/guardrail-prohibited-creative-acts.md`; targeted: `authority/guardrail-authority-tier-system.md` (full).

### FILE 1 of 3: `skills/technology-growth-law/SKILL.md` (Part 9)

READ IN FULL: E:\Code\saga-repo\.claude\skills\technology-growth-law\SKILL.md (976 lines)

Structure confirmed: frontmatter `name: technology-growth-law` = folder; H1 "Technology Growth Law" = manifest title; Areas 1 to 16 present and
sequential, sub-Areas sequential, no duplicate Rule numbers (Rules 5.4.1, 5.4.2, 11.1.1, 11.1.2, 11.2.1 to 11.2.3, 11.3.1, 11.3.2, 12.1.1, 13.1.1,
15.3.1); Appendix A.1 to A.5 and Appendix B present; "16 Areas" in description, Overview and Appendix B agrees with the 16 headings. The file
holds no version, date, amendment or "Canon v10.0" text, so AL-3 has nothing in the file to disagree with.

AL-6 (forbidden realm vocabulary): Grep of all ten forbidden terms plus "Nascent" over the whole file: no hit.

AL-9 for Part 9 (manifest `skill-index.json` lines 1297 to 1480): `skill_id`, `part` 9, `title`, `output_path` (file exists), `area_count` 16 all
agree. All 16 Area numbers, titles and anchors agree with the headings. The per-Area `line_count` values 39, 121, 61, 104, 54, 83, 102, 42, 40, 45, 41,
21, 20, 28, 52 equal the heading-to-heading spans exactly (Areas 1 to 15), and Area 16's 98 equals last line 976 minus its heading line 878, so
every `line_count` of Part 9 is exact (the Read tool shows one blank line after the last text line; ripgrep counts 976 lines). `related` edges: Area 1 carries 10 HARD edges to `cultivation-power-and-lifespan-law` Areas 1 to 10
(Part 3 has 21 Areas, so every target exists); Areas 2 to 16 carry `related: []` (finding recorded after the three files are read).
domain-map.json row for authority_part 9 reads "Technology Growth Law", tier 1, sub-domains match the Part. dependency-graph.json: Part 9 appears
only in the universal Part 1 edge (`dependent_part` 9, line 808); no edge names Part 9 as an authority and none ties Part 9 to Parts 8, 10, 31
(finding recorded after the three files are read).

Cross-Part citations verified by Grep or targeted read in the cited skill (all found and saying what is claimed unless a finding says otherwise):
Part 8 Rule 5.1.1 (One-Tier Tolerance, at most three domains), P8-2, P8-2.2, P8-2.3, P8-5 (P8-5.1 Operation Without Understanding), Areas 3.9 (FTL
Governance Note), 6.2, 6.3, 6.4, 8, 8.2, 10.1 (Naming Note agrees with Part 9 line 240), 10.2, 32 (Archetype 1), 36.2 (Step 3); Part 14 Areas 5.1, 5.2,
CMS Tiers 5, 7, 8, 10, 11, 12 and "Areas 1 to 17"; Part 15 Area 11 (11.1, 11.2), 14.4 and "Areas 1 to 20"; Part 11 Areas 13.3, 13.5; Part 21 Areas 7.2,
9, 10 and "Areas 1 to 22"; Part 22 Area 21.2 (FPT-8 to FPT-10 sit at Tier 8 to 11), STF, ACR; Part 23 Area 4.6, AFF-8, AFF-12; Part 24 Areas 2, 4.1
Category C, 11 (IA-1), 15 (AM-4, AM-5), 17.3, 18 (SD-2, SD-5); Part 25 Area 13 four phases and CPT-1 to CPT-5 names; Part 31 Rule 2.2.1, Areas 3, 3.1,
3.3, 4, 4.1, 4.2, 5, 6, 8, 12, Three Pillars; Part 32 Area 9.2 (CHV-B, CHV-C Level 7) and "Areas 1 to 17"; Part 3 Areas 4, 6.3; Part 7 Areas 5.2, 6;
Part 29 Rule 29.12.2.2; Part 28 Area 12 (Prohibited Act 2); commands C-10 `/run-canon-audit` and C-18 `/consequence-audit` in
`guardrail-command-law.md`; FC-1 to FC-16 in `guardrail-fcia.md`. About 70 distinct targets verified, 0 broken. Part 10 and Part 33 cites are
verified after those two files are read. Not verified (soft prose, no number or section named): Part 2 immersion mandate, Part 30 story-rhythm guidance,
Part 27, Part 4 soul cultivation (named only as "Part 4"), ledger-section routing in the Part 17, 18, 19 rows (Section 3 exists as "Power and
Capability Snapshot"; Part 17 has a "Power Growth" growth dimension).

Reverse check: every "Part 9 Area N" or "Part 9, Area N.N" citation made by the other skills of the repo (about 70) names an Area that exists.

FINDINGS, Part 9:

- **SK04-F01** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:9` | CCIA discrepancy / AL-3 stale count | STRUCTURAL: yes
  Quote: "Parts 2–27, 30–33, 35, 37–38 and 40 to 42 are Tier 1 per `.claude/guardrails/authority/guardrail-authority-tier-system.md`"
  The authority-tier guardrail (line 41) says Tier 1 is "Parts 2–27, 30–33, 35, 37–38 and 40 to 45"; Parts 43, 44 and 45 are missing from the Part
  9 header. The guardrail wins and the header steers nothing else, so Minor. Also at: `technology-scale-law/SKILL.md:9`,
  `narration-novel-macro-story-law/SKILL.md:9`, `ledger-schema-law/SKILL.md:22` (same "40 to 42" tail). `manual-and-weapon-style-law/SKILL.md:1411`
  records that the Authority Tier lines of Parts 2, 8, 9, 30 and 37 were left "to the amendment pass".

- **SK04-F02** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:560` | CCIA discrepancy (a number given two ways) | STRUCTURAL: yes
  Quote: "Effective partial institutional failure (D3 Partial); advancement across most domains slows by 50–70%"
  Line 541 gives D3 Partial as "Partial Institutional Failure (loss of 25–40% of institutional capacity): slows advancement by 30–50%", and line 563
  says D4 "follows the same deceleration mechanics as Institutional Collapse (D3)". Broad Technology Suppression is named D3 Partial but carries
  the slow-down of 50 to 70 percent, which is neither D3 Partial (30 to 50) nor D3 Major (halts). Taken at Minor: a guide-post number in a
  rarely used rule.

- **SK04-F03** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:768` | CCIA duplication with different wording | STRUCTURAL: yes
  Quote: "Part 9, Area 8.2 (Degradation Timeline Table) provides the specific mechanics governing both."
  (both = Part 8 P8-2.2 and P8-2.3). Area 16, line 888, routes them differently: "Part 9's Degradation Timeline Table (Area 8.2) ... P8-2.2 ...
  Part 9's Re-Advancement mechanics (Area 8.3) govern the recovery from Part 8's P8-2.3". An agent asked which Area of Part 9 governs legacy
  technology in a suppressed state (P8-2.3) gets Area 8.2 from one and Area 8.3 from the other. Part 8 line 40 sends only P8-2.2's degradation to
  Part 9 and says nothing of Part 9 for P8-2.3 (line 43).

- **SK04-F04** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:836` | CCIA ambiguity / coverage | STRUCTURAL: yes
  Quote: "Systematic Research (most common for stable civilizations), Crisis-Driven Innovation (civilizations with war history), Cross-Civilizational Transfer"
  Question 2 asks for "the primary growth mechanism" and lists Crisis-Driven Innovation, which is Acceleration Mechanism C (Area 6.4), and omits
  Experimental Accident, which is Primary Mechanism 2 (Area 2.2). Area 2 and the description say there are four primary mechanisms (Systematic
  Research, Experimental Accident, Cultivation-Assisted Discovery, Cross-Civilizational Transfer).

- **SK04-F05** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:464` | CCIA ambiguity (overlapping boundary) | STRUCTURAL: yes
  Quote: "reduces advancement timeline by 30–50% if the knowledge is within 1–2 tiers" ... "Reduces by 15–25% if 2–3 tiers above"
  Knowledge exactly two tiers above the receiver's understanding falls in both bands, so the figure cannot be chosen without guessing. Area 2.4
  (line 165) uses "within 1–2 tiers" for the same gap.

- **SK04-F06** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:608` | CCIA discrepancy (table row, number given two ways) | STRUCTURAL: yes
  Quote: "Near-immediate (operational failure within years to decades) | 1–3 generations even with full maintenance attempt"
  Same table, line 607: "3 tiers above | Rapid (50–60% capacity loss per generation) | 1–2 generations regardless of maintenance attempt". The worst gap
  (4+) therefore lasts as long as or longer than the milder gap (3), and its two cells disagree ("years to decades" against 25 to 90 years at 25 to 30 years
  a generation, line 359).

- **SK04-F07** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:11` | CCIA relationship accuracy / coverage | STRUCTURAL: yes
  Quote: "Governing Canon Parts Cross-Reference: Parts 2, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18 ..."
  The header lists 26 Parts (2, 3, 4, 5, 7, 8, 10, 11, 12, 14, 15, 17, 18, 19, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33) including Part 4; the Area 16 dependency table (lines 880 to 908) has 25 Part rows and none for Part 4 (Grep
  "Canon-Part 4": 0 hits). Part 4 is relied on in Area 6.6 (line 478, soul cultivation).

Information (not findings): (a) the description and Overview do not mention Area 5.4 (Rules 5.4.1, 5.4.2) or Area 15.3 (Rule 15.3.1), which the body holds;
(b) cultivation research productivity is credited three times that Area 6.1 multiplies (Area 6.2 synergy amplification 10 to 15 percent, Area 6.6
Mechanism E, Area 10.1 item 3 at 15 to 25 percent) and the text never says whether they are independent; (c) Area 10.3 sends "the synergy side" of the
CPM Growth Cycle to Part 31 Area 8, which is only the Civilization Tier Synergy Access Table (Part 31 line 1288 itself sends the cycle mechanics back
to Part 9 Area 10.3); (d) Scenario A (line 854) applies the Area 8.3 re-advancement figures to a civilization that has found ruins and has not itself regressed.

### FILE 2 of 3: `skills/technology-science-law/SKILL.md` (Part 10)

READ IN FULL: E:\Code\saga-repo\.claude\skills\technology-science-law\SKILL.md (918 lines)

Structure confirmed: frontmatter `name: technology-science-law` = folder; H1 "Technology and Science Law" = manifest title and domain-map entry; Areas 1 to 16
present and sequential (16 in description, Overview, Appendix B); sub-sections sequential (Area 4 has 4.2 to 4.15 = 14 domain tables; Area 8 uses
"Rule 8.1.1 to 8.1.6" headings with no 8.1 heading, harmless); master table has 14 entries covering 19 tier boundaries as the description says; Area 5, 6,
10 to 14, 16 carry inline Area-specific Cross-References tables and Appendix A names the other eight Areas (1, 2, 3, 4, 7, 8, 9, 15): the partition is whole.
The Authority Tier line (line 9) names no Part range, so it cannot go stale. No version, date or amendment text in the file (AL-3: nothing to disagree).
Worked example in Rule 8.1.6 counted at 100 words, "about 100 words" is right.

AL-6: Grep of the ten forbidden terms plus "Nascent", run on each of the three files by explicit path (control: "Nascent" found once in Part 3): no hit.

AL-9 for Part 10 (manifest lines 1481 to 1664): `skill_id`, `part` 10, `title`, `output_path` (exists), `area_count` 16 agree; all 16 Area numbers, titles
and anchors agree; `line_count` equals the heading-to-heading span for Areas 1 to 15 (61, 50, 63, 178, 70, 59, 57, 48, 26, 46, 38, 31, 35, 31, 37) and
is 61 for Area 16, which equals last line 918 minus its heading line 857, so every `line_count` of Part 10 is exact. `related`: Area 1 carries 10 HARD edges to
`cultivation-power-and-lifespan-law` Areas 1 to 10 (all exist), Areas 2 to 16 carry `related: []`. domain-map row for authority_part 10 agrees with the Part.

Cross-Part citations verified (about 74 distinct targets, all found): Part 8 P8-2.1, P8-5.1, P8-5.2, Areas 2, 3, 3.9 (governance note agrees with Area 5.4),
10 Category 1, 15.2.5, 15.3.2, 15.5.3, 15.9.1, and the Part 8 ladder names used as Area 4 headings (21 names checked, e.g. Type 7 Level 5 "Fission Core",
Level 8 "Dyson Harvest", Level 13 "Exotic Bloom"); Part 9 Areas 2.1 to 2.4, 3.2, 4.1.1, 4.2, 4.3, 5, 5.2, 6.1, 6.3 to 6.6, 7, 8, 8.2, 9, 9.2 (all exist, and the 40 to 70
percent figure at line 134 equals Part 9 Area 6.3); Part 31 Area 3.5; Part 3 Area 4; Part 13 Areas 9, 11, 12, 15.1, Stable Rift, Ruins World, "Areas 1 to 27"
(27 found); Part 21 Area 8 and "Areas 1 to 22"; Part 22 Areas 7, 9.2, "Areas 1 to 30" (30 found), CS-F; Part 25 Area 13, CPC classes, "Areas 1 to 29" (29 found);
Part 23 Area 4.6, AFF-3, AFF-4, AFF-5, AFF-9; Part 24 Areas 2, 4.1 Category C, 6 (Doctrine Alpha), 17.3, IA-1, IA-2; Part 32 Areas 8 and 9, P-III drive names,
P-V Existence Transit Engine; Part 15 Area 14 and Section 11; Part 14 P14-FTL-1 to P14-FTL-4, Area 5.1; Part 12 Area 3.1; Part 11 Area 13.3; Part 4 Areas 2 and 3; Part 29
Rule 29.12.2.1; Part 19 Rule 19.9.3.2; Part 28 P28-7; ledger-schema-law Section 1 "Identity Baseline", Section 3 "Power and Capability Snapshot", Section 10
"Canon Events Log"; commands C-10; FC-1 to FC-3 in `guardrail-fcia.md`. Part 9 cites to Part 10 (Area 7.2 soul-sense table, Area 3, 4, 5, 6, P10-1, P10-5, P10-6, P10-10,
"Areas 1 to 16") checked in the same pass: all found. Part 9's reference to "Part 10 Area 13's integration advantage multipliers by domain" (Part 9 line 806) points at
Part 10 Area 13, whose text (13.2) gives no multipliers and sends "the specific acceleration percentages" to Part 9 (see SK04-F14 and SK04-F11).

FINDINGS, Part 10:

- **SK04-F08** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:888` | CCIA discrepancy (rule stated twice, authorization list) | STRUCTURAL: yes
  Quote: "Part 28 Tier 2 Authorization is required before DC-2 Digital Consciousness systems or S3+ Superintelligent AI appear as direct narrative participants"
  Three places disagree. Line 877 (the other Part 28 row of the same table) lists only "S5 AI classification, DC-2 consciousness transfer, CI Technology Level 20" among AI items.
  Part 28's own Tier 2 list for Part 10 (`narration-novel-creative-flexibility-law/SKILL.md:554-555`) reads "Narrative deployment of DC-2 digital consciousness systems" and "S3+ AI
  sentience at exceptional ontological boundary cases", not every S3+ AI. Part 10 itself narrates the S2 to S3 crossing with no authorization (Rule 8.1.4, line 583; Scenario C, line 850)
  and gives S4 "Part 4 soul properties: none by default" (line 469). S3 is "True AGI", not "Superintelligent" (line 465). Area 16 therefore carries two Part 28 rows (lines 877 and 888).
  Taken at Minor: the Tier 0 Part 28 list governs and the error is on the cautious side.

- **SK04-F09** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:455` | CCIA relationship accuracy (cited Part does not say what is claimed) | STRUCTURAL: yes
  Quote: "Part 4 determines WHAT the threshold between cultivation-equivalent soul phenomena and non-cultivation-equivalent consciousness phenomena IS."
  Also at lines 466 ("Part 4's determination: without cultivation foundation, S3 AI has phenomenological consciousness"), 482 ("whether this is theoretically possible is a Part 4 determination"),
  731 ("Part 4 governs whether the cultivation soul transfers with cognitive patterns"), 865. Grep of `skills/cultivation-affinity-heart-and-soul-law/SKILL.md`, case-insensitive,
  for AI, machine, robot, synthetic, artificial, digital, upload and "Part 10": 0 hits. Part 4 holds no determination about AI, copies or transfer, so the resolutions that Part 10
  credits to Part 4 exist only in Part 10 (it calls them "the canonical resolution", line 466). An agent that goes to Part 4 for them finds none, and the consolidated-skill rule says
  to report a missing rule rather than invent one. Taken at Minor: the rule text is complete in Part 10 and nothing contradicts it.

- **SK04-F10** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:589` | CCIA discrepancy (cross-Part) | STRUCTURAL: yes
  Quote: "The only exception: Cross-Civilizational Transfer (Part 9, Area 2.4 Type 4a and 4b)."
  Part 9 Area 2.4 has five forms, 4a to 4e; 4c (personnel), 4d (ruin inheritance, "physical technology (subject to degradation rules per 4a)") and 4e (forced transfer, "the same governance as
  voluntary transfer") also let a civilization hold technology above its science, and Part 9 Scenario A (line 854) deploys ruin technology at once. Part 8 Area 36.2 Step 3 names "technology
  transfer, ancient ruin". Read literally, "only ... 4a and 4b" bars ruin-found technology in a scene.

- **SK04-F11** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:426` | CCIA domain ownership / duplication across Parts | STRUCTURAL: yes
  Quote: "This observational contribution can reduce the anomaly-detection phase timeline by up to 30%."
  Also at line 428 ("accelerated the theoretical framework phase by up to 20%"), line 430 ("up to 40% reduction in the FTL prerequisite timeline") and line 534 ("up to 15% reduction in timeline").
  Part 10 says the opposite of this at line 770 ("The specific acceleration percentages are Part 9 (timing) governance") and line 652 (cultivation timing is Part 9), and Part 9 line 806 says "Part 9 governs the
  acceleration percentage and mechanism; Part 10 governs the scientific data quality". Part 9 Area 6.6 lists six domains and none is Transportation or Space, so the FTL figures are held only
  in Part 10. Part 9 line 806 also cites "Part 10 Area 13's integration advantage multipliers by domain", and Part 10 Area 13 contains no multipliers.

- **SK04-F12** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:341` | CCIA ambiguity (who is the joint governor) | STRUCTURAL: yes
  Quote: "inherently joint between technology science (this Part) and cultivation science (Part 3)"
  The Level 8, 11, 15 and 20 entries of the same Area name Part 4 (lines 345, 347, 349, 351) and Area 12 line 733 says "Part 4 governs the cultivation-science side". An agent writing CI Technology science is
  told two different partner Parts.

- **SK04-F13** | Minor | Cat 1 | `skills/technology-science-law/SKILL.md:521` | CCIA coverage gap / ambiguity | STRUCTURAL: yes
  Quote: "Core Formation practitioners: soul sense resolves at subatomic scale"
  The Observational Resolution list gives Mortal Tier 1-2, Xiantian (a Major Realm), "Core Formation" (the first of the three Core Realms of Part 3 Area 1.4, line 220) and Divine Realm (a Major Realm).
  Core Assimilation and Core Solidification have no entry, so their resolution has to be guessed. Part 9 line 132 uses "Core-realm".

Information (not findings): (a) "Layer 3-4" and similar ranges are never defined as "either" or "both", and line 104 says Layer 4 "first appears as a requirement at Tier 6 to 7" while Tier 4 to 5 (line 156) and
Tier 5 to 6 (line 159) carry "Layer 3-4" entries; (b) the Part's name appears as "Technology and Science Law" (H1, manifest, domain-map), "Technology Science Law" (lines 27, 71, 512 and in Parts 8 and 9) and "Science
Law" (Part 9 Area 14 title); (c) line 482 "no civilization below Tier 15 Medical" mixes tier and domain-level vocabulary; (d) the ACR examples at line 876 ("Research Academies, Knowledge Institutes, Science Councils,
Scientific Foundations") are not the classification names of Part 22 Area 7.2 (Scientific Research Institutes, Soul Science Institutes and so on); (e) Part 10 never mentions Part 33
(Grep "Part 33": 0 hits) although Part 33 Area 8.2 reads Part 10 Area 4.9 and its Area 17 lists Part 10; Part 10's header and Area 16 table name the sibling Part 32 and Part 5 only; (f) Part 4's own
Cross-Part table has no Part 10 row (Grep "Part 10" in the Part 4 skill: 0 hits), so the "joint authority" Part 10 line 865 declares is not acknowledged on the Part 4 side.

### FILE 3 of 3: `skills/technology-weapon-law/SKILL.md` (Part 33)

READ IN FULL: E:\Code\saga-repo\.claude\skills\technology-weapon-law\SKILL.md (871 lines)

Structure confirmed: frontmatter `name: technology-weapon-law` = folder; H1 "Technology Weapon Law" = manifest title; Areas 1 to 18 present and sequential (18 in Overview,
Appendix A, Appendix B and manifest); Area 16 uses N33-1 to N33-8, Area 2 has 2.1 to 2.9 (2.9 the Tier 3 Handling Sheet); rule numbers 33.2.1, 33.2.2, 33.4.1, 33.6.1 to 33.6.5, 33.7.1 to 33.7.4,
33.9.1 to 33.9.3, 33.10.1 to 33.10.5, 33.11.1, 33.11.2, 33.12.1, 33.12.2, 33.13.1, 33.14.1, 33.14.2 are unique and each sits in the Area its number names. Description counts agree with the body:
five paradigm bands, seven WS classes, eight configuration codes, six tier bands, seven weapon types, 58 named sub-types (counted: 11 + 10 + 10 + 8 + 6 + 6 + 7 = 58, the figure Area 17 gives), six WU
classes, five DV vectors, eight WE classes, four AT tiers, three WM tiers, seven P tiers. The Authority Tier line names no Part range. No version or date text in the file. Worked example in N33-3
counted at 122 words, "about 120 words" is right, and it agrees with the Tier 3 Fight Table and Table 4.1. The Handling Sheet outcome columns agree with the Rule 33.6.2 Fight Table row by row.

AL-6: no forbidden term (explicit-path Grep, see Part 9 note).

AL-9 for Part 33 (manifest lines 6206 to 6403): `skill_id`, `part` 33, `title`, `output_path` (exists), `area_count` 18 agree; all 18 Area numbers, titles and anchors agree. `line_count` agrees for Areas 1 and 3 to 17
(68, 42, 29, 38, 51, 46, 38, 51, 32, 35, 19, 26, 35, 27, 44, 35) and does not for Area 2 (manifest 182, heading span 277 minus 93 = 184) and Area 18 (manifest 45, last line 871 minus heading 825 = 46); the
differences, 2 and 1, equal the Part 42 pointer text now in the file (lines 272 to 273 in 2.9 and line 857 in 18.2). `related`: Area 1 carries 10 HARD edges to `cultivation-combat-and-fight-law` Areas 1 to 10
(Part 5 has 16 Areas; the source text "Weapon discharge in combat triggers Part 33 Rule 33.11.1" is accurate, Rule 33.11.1 exists); Areas 2 to 18 carry `related: []` although Appendix A says the row applies to all 18 Areas.
domain-map row for authority_part 33 ("Weapon Law", tier 1) agrees. dependency-graph.json holds 11 edges naming Part 33 (5 to 33, 8 to 33, 31 to 33, 37 to 33, 42 to 33, 44 to 33 as authority; 33 to 1, 5, 8, 14, 42 as dependent); every
cited rule or Area exists (Rule 33.11.1; Part 33 Area 2.9 and 18.2 Part 42 pointers; Part 37 Area 2.9 weapon schema). The edge `dependent_part` 8, `authority_part` 33 "Type 8 domain levels are weapon tier source" runs the wrong way
(Part 8 is the source, and the edge 33 to 8 at line 576 says so; see SK04-F21).

Cross-Part citations verified (about 64 distinct targets, all found): Part 32 Area 1.1 (five bands), SC-I to SC-VII names and sizes, config codes MIL, MIL-CAP, PAT, FRT, PAS, EXP, COL, DUL-H, Area 7 (CHV), Areas 8 and 9; Part 15 Area 8.1;
Part 8 Type 8 domain and Force Category table (every row of Table 4.1 agrees with Part 8 Area 8.2 for Tiers 1 to 20), Areas 5.3 (Peak Domain), 6.4 (CI Level 11 for Divine Liquid), 8.3, Rule 15.8.4, P8-2, P8-5.3; Part 9 Areas 4.1.1 and 8.2;
Part 10 Area 4.9 (Military Science blocks at Levels 5, 8, 9, 20; none at 11 and 15, as Part 33 line 507 and 508 say); Part 11 Areas 2.1 to 2.5, 4.3, 9.4, 13.3, 13.4; Part 14 Area 5.3 (weapon range table); Part 3 Areas 17.3 and 20; Part 5 Area 4 (CR-3), 5.1, 7.6, 7.7
(Combined Force: "the Chapter Spec decides"), Rule 5.4.2, escalation tiers E1 to E7 and their names; Part 16 Areas 3.3 and 4 (Weapon Systems Commander, Combat Soldier (Tech)); Part 17 Rule 17.10.3.1; Part 19 Rival Credibility Law; Part 21 Three-Tier Gap
Rule; Part 27 CSS-1 to CSS-10; Part 28 Area 9.2 (the "From Part 33" list names WS-VII and Absolute Prohibition weapons, as Area 17 says) and P28-7; Part 29 Rule 29.7.1.4; Part 30 Area 1 Phase 1 ceiling (Tier 3, Tier 6 under the Firmament Lock, line 110);
Part 31 Area 21.11 ("CS%/TS% for Weapons"); Part 42 Area 9 and its Handling Sheet relation; ledger-schema-law Sections 2, 3, 8, 10 and the folder `ledger-technology-weapon`; C-10, C-18; FC-2, FC-10, FC-13 (FC-1 to FC-16 exist), AL-2, AL-4.
The Part 9 row for Part 33 (Part 9 line 901) was checked against Part 33 Areas 3.3, 8.3, 14.3, 2.2 and 2.4: Tier 5 TB-Gamma floor, IW-Band milestone, WS-VI Tier 8 floor, Star-Lance Tier 8 to 9, Event Spike Tier 10: all agree.

FINDINGS, Part 33:

- **SK04-F15** | Minor | Cat 1 | `skills/technology-weapon-law/SKILL.md:431` | CCIA discrepancy (two rules that cannot both be followed) | STRUCTURAL: yes
  Quote: "At +2 tiers (only possible for extraordinary cultivators): 65% catastrophic failure probability per discharge."
  Rule 33.6.3 (line 429) sets the ceiling: "A cultivator may augment a technology weapon's output up to a maximum of +1 weapon tier equivalent". Rule 33.6.4 then prices +2 tiers as possible. An agent cannot tell whether +2 is
  barred or allowed at a price.

- **SK04-F16** | Minor | Cat 1 | `skills/technology-weapon-law/SKILL.md:668` | CCIA discrepancy (one weapon class in two categories with opposite status) | STRUCTURAL: yes
  Quote: "Stellar Igniter class (T-BURST Tier 9–10) — weapons specifically designed to trigger stellar collapse, deployed without evacuation protocol in inhabited systems."
  Line 662 says every item of the list is a war crime "regardless of context" in "production, storage, trade, or deployment", and Rule 33.13.1 (line 670) answers "evidence of production, storage, or use" with a civilization-level response; line 678 lists
  "T-BURST Stellar Igniter class" again as Restricted, "permissible only with civilization authorization and mandatory affected-party notification protocol". The qualifier in item 5 narrows the prohibition to one mode of deployment,
  which the intro and Rule 33.13.1 do not say. Also T-PSI: 13.2 item 1 (line 676) restricts "T-PSI weapons above WS-I" as a class while 13.1 items 1 and 3 prohibit two T-PSI weapons outright.

- **SK04-F17** | Minor | Cat 1 | `skills/technology-weapon-law/SKILL.md:842` | CCIA discrepancy (ownership stated two ways) | STRUCTURAL: yes
  Quote: "Weapon Prestige Scale (P-I through P-VII)." (item 12 of "Part 33's exclusive governance domain — no other Part governs these aspects", lines 829 and 842)
  Line 732 says the scale is a "Part 25 / Part 33 joint prestige framework", line 811 says "weapon prestige scale is joint", and line 855 sends "Weapon cultural meaning and prestige narratives" to Part 25. An agent
  cannot tell whether Part 25 may rule on the scale.

- **SK04-F18** | Minor | Cat 1 | `skills/technology-weapon-law/SKILL.md:11` | CCIA relationship accuracy / coverage | STRUCTURAL: yes
  Quote: "Governing Canon Parts Cross-Reference: Parts 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 25, 26 ..."
  The header (26 Parts) and the Area 17 master table (26 Part rows) omit Part 30 and Part 42, which the body relies on: line 306 sends the Phase 1 tier ceiling to "Part 30 Area 1", and lines 273 and 857 ("the Part 33 class of each
  missile, powder and siege type is read from Part 42 Area 9") bind Part 42. Part 42 depends on Part 33 as a HARD edge in dependency-graph.json (line 1913 region).

Information (not findings): (a) "Fission Core" names a Tier 4 T-BURST sub-type here (line 168) and the Type 7 Level 5 ladder name in Part 8 (Part 8 line 277, used by Part 10 line 283); (b) the prestige tier codes P-I to P-VII (Area 15.2) share "P-III" and
"P-V" with the Part 32 propulsion classes (Part 32 lines 543 to 565, quoted in Part 10 line 883); (c) Area 1.4 says six tier bands "correspond to the five paradigm bands with TW-Band split into two sub-bands", while the table also has a TW/OW transition
band (TB-Gamma) and one band for two paradigm bands (TB-Zeta); (d) Table 4.1 Highest Cultivation Defense cells "Warrior+" and "Ruler+" (lines 329, 330) use an undefined "+" against line 342's definition ("the top of the group the weapon still wounds"), and the Tier 6 to 8
Threshold cells state a WS limit where line 342 says the column names a realm; Rule 33.6.2 settles Tier 3 for the writer; (e) Part 10 does not list Part 33 (see Part 10 note).

## GROUP-LEVEL FINDINGS (AL-9 and cross-skill; charged where shown)

- **SK04-F14** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:806` | CCIA relationship accuracy (cited item not in the cited Area) | STRUCTURAL: yes
  Quote: "calibrated against Part 10 Area 7's Soul Sense Resolution table by realm and Part 10 Area 13's integration advantage multipliers by domain"
  Part 10 Area 7.2 does hold the by-realm table ("Observational Resolution by Realm"). Part 10 Area 13 (lines 754 to 787) holds no multipliers: 13.2 lists three advantages in words and says "The specific acceleration percentages are Part 9 (timing) governance"
  (line 770). The Area exists; the item the sentence names does not. Related to SK04-F11.

- **SK04-F19** | Minor | Cat 3 (manifest) with Cat 1 text | `canon-manifest/skill-index.json:1379` (and 1563, 6288) | AL-9 manifest accuracy | STRUCTURAL: yes
  Quote: Part 9 line 916: "This table applies to Areas 1, 2, 3, 4, 6, 9, 10, 11, 12, 13, 14 and 16."; manifest Area 2 of Part 9: `"related": []`
  The skills attach the Part 3 cross-reference block to many Areas: Part 9 Appendix A.1 to 12 Areas and A.2 to A.5 (Areas 5, 7, 8, 15) with HARD and SOFT edges; Part 10 Appendix A to Areas 1, 2, 3, 4, 7, 8, 9, 15 and inline Area-specific tables
  to Areas 5, 6, 10 to 14, 16 (six HARD edges: Area 5 to Part 3 Areas 1, 4, 9; Area 13 to Area 1; Area 16 to Areas 1, 4); Part 33 Appendix A to all 18 Areas. The manifest carries each Part's shared block on Area 1 only (10 HARD edges each, all targets exist)
  and `related: []` on every other Area, and none of the Area-specific edges. The `source` strings on those edges do not fit the Parts: Part 9's "Cultivation realm progression requires soul system definitions" is the topic of the Part 3 to Part 4 edge
  (`dependency-graph.json` lines 23 to 29) and Part 9 never mentions soul systems from Part 3; Part 10's "Realm progression interacts with body cultivation tiers" occurs only in Appendix A and the manifest (Part 10 never discusses body cultivation); Part 33's
  string is accurate. Area-level routing from these Parts therefore shows one Part 3 block and no Area-specific dependency.

- **SK04-F20** | Minor | Cat 3 (manifest currency) | `canon-manifest/skill-index.json:6287` (and 6399) | AL-9 manifest accuracy, CCIA dimension 7 | STRUCTURAL: yes
  Quote: `"line_count": 182` (Part 33 Area 2) and `"line_count": 45` (Part 33 Area 18)
  Current Part 33 spans are 184 (lines 93 to 276) and 46 (lines 825 to 871). The two and one extra lines are the Part 42 pointer text added at 2.9 (lines 272 to 273) and 18.2 item 10 (line 857), so the manifest row was not refreshed after that
  amendment pass. Parts 9 and 10 are exact on all 32 of their `line_count` values.

- **SK04-F21** | Minor | Cat 3 (also CM01) | `canon-manifest/dependency-graph.json:808` | AL-9 / CCIA relationship accuracy and knowledge-graph readiness | STRUCTURAL: yes
  Quote: `"dependent_part": 9, "authority_part": 1` (the only entries naming Part 9; Part 10's is line 815)
  The graph holds no edge with `authority_part` 9 or 10 and no edge between Parts 9, 10 and 8, 31, 11, 21, 22, 25, although Part 9's Area 16 lists 25 dependency rows and Part 10's Area 16 lists 26, both calling the 9-10 link "Bidirectional" and "Active". A Gate-1 cross-Part edge
  read of a technology-growth or science Area would find nothing to route to. Part 33's edge `dependent_part` 8, `authority_part` 33 (line 121 to 127, "Type 8 domain levels are weapon tier source") is the reverse of the true direction (Part 33 depends on Part 8, which
  the edge at line 576 to 581 already records).

- **SK04-F22** | Minor | Cat 1 | `skills/technology-growth-law/SKILL.md:883` | CCIA stale wording | STRUCTURAL: yes
  Quote: "[RUN CANON AUDIT] (C-10) manually invokes the FCIA."
  The same Gate-audit row sits in 17 skills; in my group at Part 9 line 883, Part 10 line 862 and Part 33 line 795. `commands/run-canon-audit.md` (description, lines 37 to 44) and `guardrail-canon-scorecard.md` say C-10 runs CCIA, FCIA, ALCA Mode B and the
  harness lanes and ends in a scorecard, so naming the FCIA alone is out of date. Also at (the other 14): `narration-novel-creative-flexibility-law`, `narration-dialogue-and-social-interaction-law`, `cultivation-move-taxonomy-law`, `technology-scale-law`,
  `cultivation-power-and-lifespan-law`, `cultivation-affinity-heart-and-soul-law`, `energy-relics-and-artifacts-law`, `technology-vehicle-law`, `cultivation-fusion-law`, `character-psychological-law`, `character-ideology-law`, `character-consequence-law`,
  `synergy-cultivation-technology-law`, `energy-substance-law`.

FOR ANOTHER INSTANCE:
- CG01: `guardrails/authority/guardrail-consolidated-skill-reading.md` says "There are 43 of them" (line 12), "not counted among the 42" (line 47), and "The canon skill layer is 39 files and nothing else" (line 67, heading "no layer beneath the 39" at line 65), and the `_index.md` row for that file says "42 in total"; the Part to skill table in the guardrail lists 43 Parts (2 to 33 and 35 to 45) and `_index.md` Counts says 43.
- CM01: the dependency-graph points under SK04-F21 (Part 9 and 10 appear only in the universal Part 1 edge; the Part 8 to 33 edge runs the wrong way).

## SUMMARY (SK04)

Files read in full: 3 of 3 (technology-growth-law 976 lines, technology-science-law 918 lines, technology-weapon-law 871 lines). NOT READ: none.
Findings: Critical 0, Major 0, Minor 22 (SK04-F01 to SK04-F22), Info: the information lists above (not scored).
Every finding is STRUCTURAL: yes (each fix edits a skill or the manifest). No forbidden realm vocabulary in any of the three files (AL-6 clean). No Part 9, 10 or 33 cite points at an Area or Rule that does not exist.
Cross-Part targets verified: about 70 (Part 9) + 74 (Part 10) + 64 (Part 33), 0 broken; the unverified residue is soft prose with no section or number named (see each file).
