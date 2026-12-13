# /run-canon-audit 2026-12-13 (second run), instance SK13

- Instance: SK13
- Lane: CCIA and ALCA rule-facing (skill instance, section A of the base protocol)
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only; this is the only file written
- File group:
  - `.claude/skills/society-civilization-law/SKILL.md` (Part 21) and its manifest rows in `canon-manifest/skill-index.json`
  - `.claude/skills/society-faction-law/SKILL.md` (Part 22) and its manifest rows
  - `.claude/skills/reference-military-organization-and-rank/SKILL.md` (no Part) and its manifest row
- Extra question (first-run launch header): the standing of the reference skill, whether every count of skills and Parts allows for it, whether anything in it competes with a Part.
- skill-index.json is checked by targeted reads and Grep (title, anchor, line_count, a sample of `related` edges), per protocol change 3; this is not an unread-file finding.

## Guardrail reads

`guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-prohibited-creative-acts.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, base protocol and second-run protocol.

## Findings: Part 21, society-civilization-law

**SK13-F01** | Minor | cat 1 | `.claude/skills/society-civilization-law/SKILL.md:545` | STRUCTURAL: yes
Evidence: "SA-0 or SA-1 by definition; locked out of synergy categories". Against line 453 (Area 4.3 row): "Technology-dominant, cultivation-poor civilization | 4 | 11 | 10 | 10 | 3".
Wrong: the worked profile is a TS-Type (TA leads CA by 7) with SA 3, which Area 6.3 says cannot exist. Area 6.3 also defines the Type as one where cultivation "exists but is a minority practice".

**SK13-F02** | Minor | cat 1 | `society-civilization-law/SKILL.md:601` | STRUCTURAL: yes
Evidence: "LA-8 with CA-4, TA-5 means CCT is capped at CCT-6". Against line 1149 (Rule 18.2.1): "TA minimum 8 is required for LA-8."
Wrong: the LS-Type example uses a profile that Rule 18.2.1 (and line 1147) forbids.

**SK13-F03** | Minor | cat 1 | `society-civilization-law/SKILL.md:1208` | STRUCTURAL: yes
Evidence: "Use CTD: \"Stellar\" or \"CCT-7\"". Against line 1040 (N21-1): "Incorrect: \"The CCT-7 civilization...\"".
Wrong: the Common Errors table offers the CCT number unqualified as a correction; N21-1 bars it from narrative prose (Area 3.2 allows it only as Scholar Form in documents and records).

**SK13-F04** | Minor | cat 1 | `society-civilization-law/SKILL.md:935` | STRUCTURAL: yes
Evidence: "governance archetypes of Part 22 Area 22.1: a single sovereign, a council oligarchy, a federated council".
Wrong: Part 22 Area 22.1 (`society-faction-law` lines 1078 to 1087) has no "single sovereign" and no "federated council" archetype (it has Autocracy and Council Oligarchy; "Federated Union" is a government type in Part 22 Area 4.2).

**SK13-I01** | Info | cat 1 | `society-civilization-law/SKILL.md:278`
Evidence: "full planetary energy command, planetary-scale governance". Area 5 gives CCT-4 minimums LA-4 (continent) and EA-4 (national grid); the Area 5 note at line 497 explains only the technology offset.

Checks: all Area 4.3 examples and the Area 21.4 worked example recomputed and correct; phase bands and the 59 positions correct; Area 3.2.1 bands equal Part 31 Area 21.9; Area 15.1 table agrees with Part 31 Area 8; Area 10.4 agrees with Part 33 Areas 10.1 and 11.2 and Part 29 Area 6.2; Area numbering 1 to 22 has no gap. Cross-citations verified by heading or Grep for Parts 3, 8, 9, 10, 11, 13, 14, 20, 22, 25, 29, 31, 33, 41; all cited Areas exist. Forbidden realm vocabulary Grep: no hit.

READ IN FULL: .claude/skills/society-civilization-law/SKILL.md (1295 lines)

## Findings: Part 22, society-faction-law

**SK13-F05** | Minor | cat 1 | `.claude/skills/society-faction-law/SKILL.md:497` | STRUCTURAL: yes
Evidence: "Core (Grades 4–9) processing"; line 498 "Shard Grade 9 and Core (Grades 1–4)"; line 499 "Gem (Grades 8–9) and Shard"; line 500 "Gem (Grades 1–5)".
Wrong: the Area 8.3 alchemy ladder gives no rank for Gem Grades 6 and 7, and gives Core Grade 4 to two ranks.

**SK13-F06** | Minor | cat 1 | `society-faction-law/SKILL.md:201` | STRUCTURAL: yes
Evidence: "Cores (Grades 1 to 3), with access to Cores of Grade 4 and above"; line 202 (World Sect): "Cores (Grades 1 to 4)".
Wrong: the Empire Sect row reaches higher Core grades than the larger World Sect row.

**SK13-F07** | Minor | cat 1 | `society-faction-law/SKILL.md:1038` | STRUCTURAL: yes
Evidence: "more than one FPT row above ... without becoming effectively independent"; "three or more FPT rows above that row is functionally a state-within-a-state".
Wrong: two rows above is called "effectively independent", while the higher gap of three rows is the lesser state "not formally separated" (also line 1351). What applies at two rows cannot be told without guessing.

Checks: Area numbering 1 to 30 has no gap; 22 categories against each Area's overview and table (table governs, P22-4); sect table peaks against the FPT table and the Part 3 ladder agree; vault tier table agrees with Part 12 Area 9.1 realm bands for Common grades; 9.2 domain numbers agree with Part 8; travel claims agree with Part 15 Area 2 and Area 14. Cited Areas of Parts 3, 12, 13, 15, 16, 17, 21, 23, 24, 25, 26, 29, 31, 32, 40 exist. Forbidden realm vocabulary Grep: no hit.

**SK13-I02** | Info | cat 1 | `society-faction-law/SKILL.md:650`
Evidence: "The Tier for Grade 9 of that state, plus one Tier". Part 12 Area 9.1 (line 684) gives a Rare or higher specimen "the requirement of the next row down". The two give different vault tiers for Rare Gems, Shards and Power Crystals; Part 22 line 637 says to take the higher, so both can be followed.

READ IN FULL: .claude/skills/society-faction-law/SKILL.md (1410 lines)

## Findings: reference-military-organization-and-rank

**SK13-F08** | Minor | cat 1 | `.claude/skills/reference-military-organization-and-rank/SKILL.md:606` | STRUCTURAL: yes
Evidence: "the Captain of an air squadron sit at Unit Command, and a ledger that labels either at another tier is corrected".
Wrong: the file's standing is "canon only for unit sizes and rung words" (lines 9, 22). R10 rule 5 is a rank-to-command-tier rule, which belongs to Part 22 Area 5.4 and the ledgers. It does not contradict them today (Gale ledger §6.4 agrees).

**SK13-F09** | Minor | cat 1 | `reference-military-organization-and-rank/SKILL.md:509` | STRUCTURAL: yes
Evidence: "Midshipman · Sub-Lieutenant" in row OF-1; line 403 gives "(OF-D) | **Midshipman**".
Wrong: the same rank is placed at two NATO codes.

**SK13-F10** | Minor | cat 1 | `reference-military-organization-and-rank/SKILL.md:576` | STRUCTURAL: no
Evidence: "one NATO grade above an army Lieutenant (OF-1) and two above a Second Lieutenant".
Wrong: the file's own R8.1 puts both Lieutenant and Second Lieutenant at OF-1, so it is one NATO grade above both.

**SK13-I03** | Info | cat 1 | `reference-military-organization-and-rank/SKILL.md:203`
Evidence: "a British Major General is OF-7 while a US Major General is O-8/OF-7 as well". The sentence is garbled ("while ... as well"); the meaning can still be read.

Extra question: standing is stated the same way in `_index.md`, `guardrail-consolidated-skill-reading.md`, `guardrail-authority-tier-system.md`, the skill's own Overview and appendices, and Part 22 line 367. Skill and Part counts Grepped across `.claude` outside the session logs: 43 Parts, one reference skill, 44 folders everywhere found. Manifest row: `part: null`, `consolidated: false`, `reference_only: true`, `area_count: 0` (correct). R10's ledger pointers checked: every file and section number exists. Only F08 reaches beyond the standing. Forbidden realm vocabulary Grep: no hit.

READ IN FULL: .claude/skills/reference-military-organization-and-rank/SKILL.md (646 lines)

## AL-9 manifest and graph

- `skill-index.json`: skill_id, part, title, output_path and area_count of all three rows correct. Every Area title, anchor and line_count of Part 21 (22) and Part 22 (30) checked by targeted reads and Grep: all match. `related` edges sampled (Part 21 Area 1, Part 22 Area 30): every named skill and Area exists. No finding.
- `dependency-graph.json` (lines 339 to 392) and `domain-map.json` (Parts 21 and 22 rows): agree with the Parts. No finding.

**SK13-I04** | Info | cat 3 | `canon-manifest/skill-index.json:47400`
Evidence: the edges "Faction parent civilization context from Part 21" run to Part 21 Areas 1 to 10 only; Area 20 (the faction boundary) is not among those sampled.

## Totals

Critical 0, Major 0, Minor 10, Info 4. NOT READ: none of the three group files.
