# /run-canon-audit 2026-12-12: instance SK17 log

- Instance: SK17
- Lane: CCIA and ALCA rule-facing (section A, skill instance)
- Category: 1 (Skills)
- Date: 2026-12-12
- Mode: read-only (the only file written is this log)
- File group:
  - `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (Part 29, Tier 0); manifest rows `canon-manifest/skill-index.json` lines 5523 to 5727
  - `.claude/skills/narration-novel-book-structure-law/SKILL.md` (Part 2); manifest rows `canon-manifest/skill-index.json` lines 2 to 143
- Special checks asked by the launch prompt:
  - Part 2 numbers (1,600 / 1,800 / 2,000 targets; 1,280 to 2,400; 55% to 60%; 72%; 0.55 T to 0.72 T) against `guardrails/_index.md` and `guardrails/audit/guardrail-audit-gate-law.md`
  - Part 29 contraction bar (Rule 29.2.1.1c), Cultivation Visibility (Rule 29.12.1.3) and the Level-Once amendment against `guardrails/quality/guardrail-plain-language.md` and `guardrail-level-once.md`
- Lane reads done first (all in full): `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`, `temp/run-canon-audit-protocol.md`; and, for the Part 29 comparison, `quality/guardrail-level-once.md` and `quality/guardrail-plain-language.md` in full.

## Progress

- Part 2 (`narration-novel-book-structure-law`): READ IN FULL, audited, logged.
- Part 29 (`narration-dialogue-and-social-interaction-law`): READ IN FULL, audited, logged.
- NOT READ: none.

## Totals

Critical 0 | Major 1 (F11) | Minor 9 (F01, F02, F03, F04, F09, F10, F12, F13, F14) | Info 9 (F05, F06, F07, F08, F15, F16, F17, F18, F19)

---

## PART 2: narration-novel-book-structure-law

READ IN FULL: `.claude/skills/narration-novel-book-structure-law/SKILL.md` (1507 lines)
Manifest rows compared: `canon-manifest/skill-index.json` lines 2 to 143.

### Checks run and results (Part 2)

- Frontmatter `name` equals folder name (`narration-novel-book-structure-law`): PASS. Description matches what the Part governs (ten Areas, Area size, carry-over, pacing, Conversation, Combat, POV, output files, whole-Chapter build, indicator, scope protocol, export): PASS.
- AL-9 manifest accuracy: `skill_id`, `part` 2, `domain` narration, `title` "Novel Book Structure Law" (equals the H1), `output_path`, `area_count` 10 equal the skill (10 `## Area N` headings, lines 26, 358, 417, 479, 512, 643, 910, 1129, 1178, 1332). All ten Area titles and anchors agree with the headings. Each `related` edge in the Part's rows names `cultivation-power-and-lifespan-law` Areas 1 to 10, and all ten exist (Part 3 has 21 Areas: 21 `## Area` headings, manifest `area_count` 21). Every inbound edge naming Part 2 elsewhere in the index (lines 160-215, 472-527, 12956, 13108-13127, 13206, 13304, 13774) names Area 1 to 10 only: PASS. `line_count` differs for Area 6 and Area 10 (see SK17-F07).
- `dependency-graph.json` and `domain-map.json` carry no skill ids; they key by Part number. `domain-map.json` Part 2: "Novel Book Structure", tier 1, sub_domains give 1,600/1,800/2,000 and 1,280 to 2,400: agrees with the skill header "Authority Tier: 1". Dependency graph rows for Part 2 as dependent: Parts 3 (SOFT), 5 (HARD), 1 (universal), 38 (HARD), 41 (HARD); as authority: Parts 38, 39, 28, 29, 36, 35, 41, 42. See SK17-F04 for the edges the Part states and the graph lacks.
- Numbers requested by the launch prompt, all PASS, no disagreement:
  - Targets 1,600 / 1,800 / 2,000 and range 1,280 to 2,400: Part 2 Rule P2-Area-7 (line 225; arithmetic 1,600 x 0.8 = 1,280, 1,600 x 1.2 = 1,920; 1,800 gives 1,440 to 2,160; 2,000 gives 1,600 to 2,400) agrees with `guardrails/_index.md` lines 24-26 and with `guardrail-audit-gate-law.md` lines 27, 33, 209. The gate law never states the three targets, only the range; no conflict.
  - Whole-Chapter word band: Part 2 Rule 6.3.4a item 6 (line 789; 55% to 60%, stretch only where the spec names `Budget stretch:` up to 72%, none below 55%, total 0.55 T to 0.72 T, T = 8,000 gives 4,400 to 5,760: arithmetic correct) agrees with `guardrails/_index.md` lines 30-32, `guardrail-audit-gate-law.md` lines 320-327, and `tools/chapter_builder.py` lines 287-289 and 405 (`WHOLE_MIN = 0.55`, `WHOLE_MAX = 0.60`, `WHOLE_STRETCH_MAX = 0.72`).
  - Condensed Chapter ratio 50% to 60% of the Areas' characters (Part 2 lines 582, 1337, 1458) agrees with `chapter_builder.py` lines 81-82 (`MIN_RATIO 0.50`, `MAX_RATIO 0.60`) and `commands/chapter-builder.md` line 2.
  - Word-count method: Part 2 line 225 cites "the method of Part 35 Area 4.5"; Part 35 Area 4.5 item 2 (`narration-content-density-law` line 507) states it (whitespace-delimited token count, date line, rules and HTML comments left out): citation valid.
- Cross-Part citation verification (Relationship accuracy), by Grep or targeted read in the cited file. About 60 distinct cites; all verified and all say what is claimed:
  - Part 38: Rules 2.4.6 (Continuation, line 400), 2.4.7 (Viewpoint is per Area, line 403), 2.3.5a/b/d, 10.3.1 (Epigraph line is the Section Spec's, line 428), 9.4.5, 9.7.3, 9.5.1 to 9.5.3, 1.3.2, 6.1.1 to 6.1.4, 38.3 (line 91), 38.5 (lines 190, 622), 38.10 to 38.13, Area 4 carve-outs (line 586).
  - Part 41: Area 5 The Date Line (217), Area 6 Dating Rules and the Check (274), Area 4 Phase Day Conversion (182), Area 2 (73), Area 3 (128).
  - Part 28: Area 4 with 4.2, 4.5, 4.6; Area 12.3; Area 15 with 15.4 and 15.5; Area 18 with Rules 18.3.2, 18.3.3, 18.3.4 and 18.7; Area 19 with Rule 19.4; Rules 20.8.2 (item (c) at line 1613 is the roman break inside speech, as cited), 20.8.5, 20.8.7, 20.9.
  - Part 36: Area 26 "Chapter and Area Openings, Closings, Hooks and Recaps" (line 1517); Area 9.3 sensory anchor (line 403).
  - Part 35: Area 4 and Area 4.5, the four Universal Anchor Floors; Part 30: Phase "The Roots of Becoming", Section "Azure Sky and Gale", "8 Sections", Section 1.3.1, `Epigraph:` line; Part 3: Area 1, Area 3.3 Heavenly Scale (line 731), Area 9 Affinity and Cultivation (line 1495); Part 12: Rule 2.2.3 (line 163).
  - Commands named in Part 2 all exist in `commands/` (checked all 33 named): `/start-story`, `/next-area`, `/next-chapter`, `/next-part`, `/next-section`, `/next-phase`, `/revise-area`, `/redraft-area`, `/redraft-chapter`, `/chapter-builder`, `/create-chapter`, `/revise-chapter`, the four `/compile-*`, `/create-image-phase`, `/create-image-section`, `/reset-chapter`, `/reset-phase`, `/reset-story`, `/hard-reset`, `/rewind-to`, `/restore-archive`, `/status`, `/preview-chapter`, `/force-ledger-audit`, `/area-history`, `/chapter-summary`, `/find`, `/load-canon`, `/consequence-audit`, `/ideology-audit`, `/run-canon-audit`; `/export-chapter` is named only as retired and has no file, as stated. Command-law tokens `[CHAPTER BUILDER]`, `[CREATE CHAPTER]`, `[REVISE CHAPTER]` exist (`guardrail-command-law.md` lines 154, 172, 173).
  - Tools named: `area_docx_creator.py` (functions `get_phase_icon_path`, `_parse_inline_formatting`, `check`, `assemble_phase_docx`, `assemble_novel_docx` all present; `assemble_chapter_docx` absent as the text says it was removed), `area_md_creator.py`, `chapter_builder.py` (`measure`, `--mode`, `--overwrite`), `saga_image_creator.py`, and the epigraph flags `--phase-epigraph`, `--section-epigraph`, `--epigraph`: all present.
- Coverage and numbering: Rule ids P2-Area-1, 1a, 2, 3, 4, 5, 6, 7 complete; P2-Pacing-1 to 3 complete; Rule 6.3.4a lists "Eleven things" and has eleven items; Appendix A (A.1 to A.3) and Appendix B present as the Overview promises. Gaps: see SK17-F06.
- AL-3: header "Version: Canon v10.0 - Last Updated 2026-10-31"; the latest dated amendment in the text is 2026-10-31 (Level-Once pointer, line 435). No closing audit note exists in this file. Consistent.
- AL-6 forbidden realm vocabulary: Grep of all ten terms, case-insensitive, over the file: no hit.
- Level-Once and contraction cross-check inside Part 2: Rule 3.2.1a (line 435) defers to Part 29 Rule 29.12.1.3 and names the Level-Once Rule; Rule 2.3.7 (line 413) says contractions are barred in narration and dialogue (Canon Amendment 2026-10-16) and that Part 29 Rule 29.2.1.1c owns the lists. Formatting samples in Rules 2.2.2, 7.2.5, 7.2.6 contain no contraction and no em-dash in Area-body text.

### Findings, Part 2

**SK17-F01** | Minor | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:1138`
Evidence: "Both blocks are emitted as a single post-Area output (Block A and Block B of the gate law)."
What is wrong: Rule 8.1.1 names Component 1 (Narrative Position Block) and Component 2 (CDL-2 Category Block) as Block A and Block B. The gate law (`guardrails/audit/guardrail-audit-gate-law.md:158-161`) makes Block A the Completeness Indicator that holds the tier hierarchy counts AND the CDL-2 block, and Block B the Tier Scope Brackets; Part 35 (`narration-content-density-law` line 578) says the CDL-2 block appends to Block A; Part 2's own Rule 9.10.1 (line 1274) says "its Block B carries the Tier Scope Bracket lines". Rule 8.1.1 and Rule 9.10.1 cannot both be followed. Minor, not Major, because the gate law states the layout explicitly and wins by the escalation rule.
STRUCTURAL: yes

**SK17-F02** | Minor | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:524`
Evidence: "Every time an Area passes the Post-Output Audit of the gate law, its Two-Gate sequence runs"
What is wrong: legacy names for the two gate audits survive in the skills; the gate law names them "Gate 1 - Post-Draft Audit" (`guardrail-audit-gate-law.md:23`) and "Gate 2 - Post-Write Audit" and uses no other name. Part 2 calls the Gate 1 audit "Post-Output Audit" (lines 524, 654, 836, 845, 854, 875), a name found nowhere else in canon. Part 29 uses "Audit Pass 1" and "Audit Pass 2" (lines 73, 75) and "Pre-Output Audit (Pass 1)" (line 1217), so Gate 1 carries three different names across the two Parts. The cited audit cannot be found in the cited law by name.
also at: Part 29 SKILL.md lines 73, 75, 1217. Outside my group (for their instances): `narration-novel-creative-flexibility-law` lines 796, 799, 995, 1362, 1464, 1467, 1495 and `cultivation-move-taxonomy-law` line 1016 ("Audit Pass 1", "Audit Pass 2").
STRUCTURAL: yes

**SK17-F03** | Minor | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:620`
Evidence: "After creation, the file pair is modified **only** by the following operations:"
What is wrong: the closed list (lines 621-626) names `/revise-area`, `/redraft-area`, `/redraft-chapter`, `/reset-chapter` / `/reset-phase` / `/reset-story`, `/rewind-to`, `/restore-archive`. It omits `/hard-reset` (which Rule 5.3.2a line 628 and Rule 5.3.5 line 639 name as deleting written files) and `/clean-slate` (Command C-44, `guardrails/commands/guardrail-command-law.md:174`; `commands/clean-slate.md:16` lists "Written Areas and Chapter files" as cleared). No skill names `/clean-slate`. Rule 5.1.3 (line 533) says no other Part may define output file behaviour, so a command that removes the files is outside the closed list. Minor: the commands themselves are authoritative and an agent will not be misled into acting, but the closed list is stale.
STRUCTURAL: yes

**SK17-F04** | Minor | cat 3 (manifest edges; found under AL-9; the Parts state the relationship, the manifest lacks it) | `.claude/canon-manifest/skill-index.json:86-92`
Evidence: `"title": "Combat and Move Rules", ... "related": []` (Part 2 Area 3, lines 86-92); Part 2 Rule 3.3.6 (skill line 474): "All combat in an Area must satisfy the requirements of **Canon-Part 5"
What is wrong: Part 2's rows carry `related` edges only on Area 1 (to Part 3 Areas 1 to 10); Areas 2 to 10 hold `[]`. Yet (a) `dependency-graph.json:9-15` records Part 2 to Part 5 as HARD ("Combat prose structure requires Part 5 combat resolution rules") with no matching skill-index edge on Area 3; (b) Rule 2.3.6 (line 409) is titled "Dependency on Part 29" and Rule 3.3.6 "Dependency on Part 5 and Part 6" and names Part 27, but the graph has no edge from Part 2 to Parts 6, 27 or 29; (c) the header (line 11) lists Parts 3, 5, 6, 12, 27, 28, 29, 30, 35, 36, 38, 41 while the graph holds Part 2 as dependent only on Parts 1, 3, 5, 38, 41; (d) Appendix A.1 (line 1479) says the Part 3 table applies to Areas 1, 2, 3 and 4, and A.2 and A.3 (lines 1486-1498) add Part 3 Areas 1 and 9 for Areas 6 and 7, but the manifest holds those ties under Area 1 only.
also at (Part 29): header line 11 lists 35 Parts and the Area 15 master table (lines 603-641) has one row for each, while `dependency-graph.json` holds 11 outgoing edge records for Part 29, to 10 distinct Parts (1 twice, 2, 16, 20, 25, 26, 30, 36, 39, 41); Appendix A (line 1359, "Shared Across All 19 Areas") holds one row, Part 20 Areas 1 to 10, and the manifest carries it on Area 1 only (skill-index.json:5537-5598, `related: []` on Areas 2 to 19); the graph's Part 29 to Part 41 edge (`dependency-graph.json:1759-1764`) appears in neither Part 29's header nor its master table, and Part 29 never mentions Part 41 or the date line.
Per the Continuity Checker's standing note, a relationship a Part states and the graph lacks is reported for the author, not added. Minor: the Tier 0 and Part 5 reads are mandatory anyway.
STRUCTURAL: yes

**SK17-F05** | Info | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:18`
Evidence: "Where Parts 3–27 and 29–35 govern what is mechanically and consequentially true about the Starward Saga universe"
What is wrong: the range predates Parts 36 to 45 (Parts 39 to 45 govern mechanics too). Overview wording only; steers nothing.
STRUCTURAL: yes (wording edit to a skill)

**SK17-F06** | Info | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:251`
Evidence: "Their section numbers are stable for cross-reference." (Writing Standards 1.6 jumps from the 1.6 heading to 1.6.2, line 253)
What is wrong: numbering gaps. There is no section 1.6.1, and the Principles run P2-2 (line 44) and P2-4 (line 47) with no P2-1 or P2-3 anywhere in the skills (Grep of `P2-1`, `P2-3`, `1.6.1` over `skills/`: no citation of any of them). Retired numbers are plausible and no citation is broken; logged as an observation.
STRUCTURAL: no

**SK17-F07** | Info | cat 3 (manifest) | `.claude/canon-manifest/skill-index.json:111`
Evidence: `"anchor": "area-6-book-creation-law-area-document-docx", "line_count": 253`
What is wrong: `line_count` of Part 2 Area 6 is 253 but the file holds 267 lines from its heading (643) to the next Area heading (910); Area 10 is 174 against 141 lines to Appendix A (1332 to 1473) or 175 to end of file. Areas 1 to 5 and 7 to 9 match to the line. Part 29: Area 2 is 44 against 54 (lines 65 to 119), Area 12 is 26 against 28 (lines 501 to 529), Area 19 is 108 against 60 to Appendix A (1299 to 1359) or 109 to end of file; the other 16 Areas match to the line. `line_count` is recorded as approximate in `agent-memory/continuity-checker/reference_no-shell-recipes.md:18`, no guardrail or command reads it as a window (Grep of `line_count` over `guardrails/` and `commands/`: only `guardrail-consolidated-skill-reading.md:55` names the field), and it steers nothing.
STRUCTURAL: no

**SK17-F08** | Info | cat 1 | `.claude/skills/narration-novel-book-structure-law/SKILL.md:582`
Evidence: "the Phase aggregate and the Novel aggregate are derived artifacts produced only on demand"; Rule 6.3.4a item 2 (line 785): "This file is the authoritative text of the Chapter, not a derived artifact."
What is wrong: Rules 5.2.1 (582), 5.3.5 (639) and 10.1.1 (1337) call every Chapter file a derived, condensed cache of the per-Area source, with no scope note; Rule 6.3.4a(2) says a whole-built Chapter file is authoritative and has no Area files. Rule 6.3.4a says only that it is "not an exception to Rules 6.3.3, 6.6.4 and 7.6.4", and does not say how Rules 5.2.1 and 5.3.5 read for such a Chapter. Same class of gap in Part 29: Rule 29.2.1.1b (line 73) defines the Area body as "the text of the Area file after its Area Title Block ... to the end of the Area file", which has no counterpart in a Chapter built whole (the gate law's Whole-Chapter section carries the mapping). No harm follows (no per-Area file exists to make a whole-built file stale; the checks run over the whole text), so Info.
STRUCTURAL: yes

### Part 2 summary
Critical 0 | Major 0 | Minor 4 (F01, F02, F03, F04) | Info 4 (F05, F06, F07, F08).

READ IN FULL: `.claude/skills/narration-novel-book-structure-law/SKILL.md` (1507 lines)

---

## PART 29: narration-dialogue-and-social-interaction-law

READ IN FULL: `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (1408 lines; read in 12 chunks, one line (1129) first skipped between chunks and then read, so every line from 1 to 1408 was read)
Manifest rows compared: `canon-manifest/skill-index.json` lines 5523 to 5727.

### Checks run and results (Part 29)

- Frontmatter `name` equals folder name (`narration-dialogue-and-social-interaction-law`): PASS. Description names the Ten Principles, formatting rules (29.2.1.1a to 1c, 7, 7a, 7b), registers, voice, prosody, 29.4.4.1a, hierarchy, F1 to F5, combat dialogue, multi-party, ideology and psychology intersections, subtext, N29-1 to N29-13, relational address, MHDAI, cross-language, idiom: matches the body. It does not name Area 12 or Rule 29.12.1.3 (Cultivation Visibility and Level-Once), which the `Domain` line (line 10) does; see SK17-F15.
- Counts stated in the Part, all PASS against the body: 19 Areas (headings at lines 29, 65, 119, 161, 279, 322, 354, 408, 434, 452, 481, 501, 529, 561, 601, 645, 1009, 1249, 1299); ten principles P29-1 to P29-10; twelve registers; eight voice determinants (table lines 175-184); nine Prosodic Signature Menu items; F1 to F5; thirteen standards N29-1 to N29-13 (and N29-12's "seven sets of requirements" equals the seven named, and the Area 15 row); CAT-1 to CAT-8; Appendices A, B, C (three specimens) as the Overview promises. Rule numbering is complete in every Area (29.2.1.1 to 7b, 29.2.2.1 to 3, 29.3.2.1 to 4, 29.4.1.1 to 3, 29.4.4.1 to 4, 29.5.1.1 to 2, 29.6.1.1 to 2 and 29.6.3.1 to 2, 29.7.1.1 to 4, 29.7.2.1 to 2, 29.7.3.1 to 2, 29.7.4.1 to 9, 29.8.x, 29.9.x, 29.10.x, 29.11.x, 29.12.x, 29.14.x, 29.18.x, 29.19.x). Areas 16 and 17 keep the numbers 13.n and 14.n by an explicit note (lines 647, 1011); that is intended, not a finding.
- AL-9 manifest accuracy: `skill_id`, `part` 29, `domain` narration, `output_path`, `area_count` 19, and all 19 Area numbers, titles and anchors agree with the headings. `title` does not equal the H1 (SK17-F14). Area 1's ten `related` edges name `character-ideology-law` Areas 1 to 10 and all exist (Part 20 has 13 Areas: 13 `## Area` headings, manifest `area_count` 13, `skill-index.json:3433`); they match Appendix A (line 1365). No inbound edge elsewhere in the index names a Part 29 Area above 18. `line_count`: see SK17-F07.
- `domain-map.json` Part 29 (lines 177-181): "Dialogue and Social Interaction", authority_tier 0, agrees with the skill header "Authority Tier: 0" (SK17-F15 for the narrow sub_domains). Dependency graph rows: Part 29 as dependent on Parts 1, 20, 26, 2, 36, 16, 30, 25, 39, 41; as authority for Parts 39, 40, 42, 43, 44, 45.
- Launch-prompt special checks (Part 29 against the two guardrails), results:
  - Contraction bar, Rule 29.2.1.1c (line 75) against `guardrail-plain-language.md` lines 57-58, 70, 100-103 and 200-203, and `guardrail-audit-gate-law.md` line 25 and `guardrails/_index.md` line 118: the substance agrees everywhere (barred in narration and in dialogue, italic thoughts and plain-type channel forms included, possessives and transliterated names outside the scope, never a friction beat, Canon Amendment 2026-10-16 reversing 2026-10-08, expansions listed). The sample texts of the plain-language guardrail (friendly speech, worked sample) contain no contraction. Two wording defects inside Part 29: the check number (SK17-F09) and the Overview's "contraction rule for narration" (SK17-F10).
  - Cultivation Visibility and Level-Once, Rule 29.12.1.3 (line 511) against `guardrail-level-once.md` lines 15-28: agree point by point (level shown at first appearance and at change; not restated in narration, dialogue, sensing passages or fight narration until it changes unless the level table says Mention; sealed person's current and true levels shown once where the viewpoint knows; fights need the level KNOWN but not restated, sensed comparison in words lawful; ledger and Engagement Ledger keep the numbers, Part 44; Outline Planner asks the author per named character, Part 38 Rule 2.4.13, which exists at line 430 of Part 38 and points back to Rule 29.12.1.3; the earlier "every named person who appears" wording is superseded). Also agrees with Check #8 element 8-V (`guardrail-audit-gate-law.md:27`), with Part 2 Rule 3.2.1a (line 435) and with `guardrails/_index.md` line 3. The ways a level may be made known (a to e, line 511) are the same list the gate law abbreviates at line 27.
  - Directness Rule, Rule 29.2.1.7b (line 106) against `guardrail-plain-language.md`: faults, the "Let me read it standing." example and the four-point test agree; two differences in SK17-F16.
- Cross-Part citation verification (Relationship accuracy): about 125 distinct cites checked by Grep or targeted read in the cited file; all resolve and say what is claimed, with the defects logged as findings. Spread: Part 2 (Rules 2.2.1, 2.2.2, 2.2.3, 2.3.1, 2.3.2, 2.3.6, 2.3.7, 3.2.1, 3.2.1a, Area 1 section 1.6.2.1, Area 4, P2-Area-1a, carry-over rule); Part 3 (ladder names in Area 5.2 equal Part 3's: Unawakened to Soul, Senior to Monarch, Demigod to Absolute God, Core Formation to Core Solidification, Divine Transformation to Divine Sea Realm; Rules 1.2.1 and 3.4.1; Categorical Impossibility Law; Area 3.3); Part 4 Area 2; Part 6 Areas 11.1 and 12.3.2; Part 11 Area 2 (Narrative Introduction Sequence at its line 114); Part 14 Area 4.1; Part 16 Rule 18.18.4.1, N16-14, Area 18; Part 17 Areas 2.4 and 12; Part 18 Areas 2 and 3.2 (archetypes Armored, Hollow, Consumed, Calcified); Part 19 N19-5 and Information Carrier; Part 20 Area 1.1, Area 3.3, IE-4, SDI, JCI, PCI; Part 22 Area 22; Part 23 AFF-1 to AFF-14, AFF-9 Cold War, Area 18.2 Spectrum Speech Profiles; Part 24 Areas 3, 15, 17, 23; Part 25 Areas 9, 10, 15.2, 16, 17, 29.2, N25-5, N25-7; Part 26 PIS-1 to PIS-10 names and Area 9 (five resolution pathways); Part 28 Areas 4, 4.2, 4.4, 6, 12.3, 13, 17 (Lore Recording Protocol), 20.4, Rule 20.8.2(c) (line 1613), DP-2, DP-5, DP-6, DP-8; Part 30 P30-3, P30-8, P30-L8, P30-L9, the Three Moon Sects as Phase 1 forbidden (line 308); Part 31 Model D; Part 33 WU-classes; Part 36 Areas 2.2 (Sin 1, Sin 3), 14.1, 14.3, 15.3, 17, 17.4, 18, 22 to 27, Rules 22.1.1, 22.4.2, 24.2.4, 27.5.1, 27.5.4, 27.6.2; Part 37 ledger Sections 1 (Identity Baseline, holds Voice Register), 2 Classification, 4 Ideology Profile, 5 Psychological Profile, 7 Relationships and Faction Positions; Part 38 Rule 2.4.13; Part 39 Rules 39.2.3.1 and 39.3.5.2, Section 3.5, Layers L10, L11, L18, L29, L10-OATH, Area 46; Part 40 Rule 40.11.5.1 and N40-8. Guardrails and ledger files: FCIA dimensions FC-4 (Character Arc), FC-8 (Ideology/Psychology), FC-13 (Cross-Event Continuity) match `guardrail-fcia.md` lines 12-17 by position; `ledger-people-society-faction/azure-sky-kingdom-state.md` (Relational Address System, A16, line 326) and `gale-kingdom-state.md` (G16, 166 hits) exist; `ledger-character-hero/varya.md` exists and gives Varys, Valia and age 8, as Area 17 section 14.5 states. Not verified in depth: the scene-by-scene assignments in the Part 30 row of Area 15 (spot-checked: World Tree and airship content exist in Part 30), and Part 36 Areas 2.4, 16.6, 17.5(b), which only the dependency graph cites for Part 29.
- AL-3: no `**Version:**` line (only Parts 2, 35 and 39 carry one, so its absence is the norm); dates in the text run 2026-10-06 to 2026-11-01 (latest: Directness Rule, lines 3, 103, 106); header line 10 names 2026-10-31 for Level-Once; no closing audit note; no stale count of Parts, checks, skills, ledgers or commands in the body (the Area 15 table lists no Part above 40 and no check count).
- AL-6 forbidden realm vocabulary: Grep of all ten terms, case-insensitive, over the file: no hit. Realm names used in examples ("Core Formation", "Divine Sea Realm", "Xiantian") are Part 3's own (Part 3 description, line 3).
- Clean-slate state: no line claims a written Area exists; Area 17 section 14.6 states "no Pre-Index Area" and an empty compliance record; the Varya profile is the story-start state.

### Findings, Part 29

**SK17-F09** | Minor | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:75`
Evidence: "This is mandatory and is a pass/fail item of Gate 1 Check #3."
What is wrong: Rule 29.2.1.1c (the contraction bar) names Check #3, which is the em-dash check; Rule 29.2.1.1b at line 73 correctly says Check #3 for the em-dash. The gate law lists "#3 no em-dashes" and "#4 no contractions anywhere in the Area body" (`guardrails/audit/guardrail-audit-gate-law.md:25`) and `guardrail-plain-language.md:103` says "Gate 1 Check #4 FAILs them". Two numbers for one check. Minor: the FAIL itself is the same either way.
STRUCTURAL: yes

**SK17-F10** | Minor | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:19`
Evidence: "the style bans (the em-dash prohibition of Rule 29.2.1.1b, the contraction rule for narration of Rule 29.2.1.1c and the like)"
What is wrong: the Overview paragraph that sorts hard limits from guidance posts names the contraction rule "for narration", its scope before Canon Amendment 2026-10-16. Since then the bar covers narration and dialogue (Rule 29.2.1.1c, line 75; P29-7, line 52; Overview line 17; `guardrail-plain-language.md:100-103`). Read literally, the sentence leaves dialogue contractions outside the hard limits and inside "reported as information, never as a FAIL". Minor: Rule 29.2.1.1c itself FAILs a contraction "in narration or in direct speech".
STRUCTURAL: yes

**SK17-F11** | Major | cat 2 (the stale text sits in the gate law, which the guardrail index lets win over a skill; the skill is the current copy) | `.claude/guardrails/audit/guardrail-audit-gate-law.md:25`
Evidence: "turns usually two to four connected sentences"; Part 29 line 103: "The "two to four connected sentences" wording of 2026-10-16 is a floor against clipped fragments only"
What is wrong: Canon Amendment 2026-11-01 (the Directness Rule) changed Rule 29.2.1.7a(3): "short replies are allowed whenever a short reply is what a person would say", and the old wording "never asks for long connected speeches"; `guardrail-plain-language.md:53-55` carries the author's words "It can be short or long, does not matter." The 2026-10-16 wording was not updated in the gate law's Check #4 text, and three agent files go further and still say "(shorter only for a real interruption or shock)": `agents/chapter-editor.md:82` (and "Rewrite such speech into connected sentences"), `agents/area-maker.md:170` (the Flowing Dialogue self-check before hand-off), `agents/continuity-checker.md:268` (the Check #4 audit text). The area-maker is told to draft, the editor to edit and the checker to judge against a turn-length reading the Tier 0 skill and the author's ruling retired; `guardrails/_index.md:9-12` makes the guardrail win a guardrail-versus-skill conflict, so the stale text controls. Major by the scorecard (an agent that disagrees with its skill and a stale statement that steers behaviour); not Critical because the FAIL conditions (chain of clipped fragments, comma-jab, non-answering exchange) are identical in every copy and "usually" is soft.
also at: `agents/chapter-editor.md:82`, `agents/area-maker.md:170`, `agents/continuity-checker.md:268`. Same line, separate root cause (stale count): `guardrail-audit-gate-law.md:25` ends "the count stays 22" in a 24-check file; the phrase also stands in `docs/index.html:507-509`, `skills/character-monster-law:212` and `skills/worlds-calendar-law:294` (for CG01, CM01 and their skill instances).
STRUCTURAL: yes

**SK17-F12** | Minor | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:89`
Evidence: "Gate 1 Check #12 and Gate 2 Rule 10.5.8 verify that every qualifying string in the Area body carries the `***text***` marker."
What is wrong: "Rule 10.5.8" exists nowhere under `.claude/` (Grep of `10.5.8`, `_archive` excluded: only this line and line 87); Part 2's Rules 10.5.1 and 10.5.2 concern Area separation, and the gate law holds no numbered Gate 2 rules. A broken reference. Minor, not Major: the same sentence names Gate 1 Check #12, which exists and reads the bold-italic form (`guardrail-audit-gate-law.md:28`), so the check is still found.
also at: line 87 ("Gate 2 Rule 10.5.8").
STRUCTURAL: yes

**SK17-F13** | Minor | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:1217`
Evidence: "The MHDAI adds an audit dimension to the Pre-Output Audit (Pass 1) and Post-Write Audit (Pass 2)"
What is wrong: the five-item MHDAI checklist and failure classes (lines 1219-1235) name no Gate 1 check. The gate law's 24-check list, the guardrail folder (Grep of `guardrails/` for MHDAI, Child-Anchor, Base Register: no hit) and `agents/continuity-checker.md` never mention the MHDAI, Effective Register or Scene Speech Profile. Only Part 36 mentions it (Area 15.3, line 581: "the MHDAI scoring framework") and lists the Child-Anchor Requirement among Area-window readings (line 134). So the checklist for non-adult speakers (Varya at BR-LC, the most frequent Phase 1 child, Area 17 section 14.5) other than the Child-Anchor Requirement has no owner in the pipeline; line 1239 routes it to "FCIA hooks: FC-4, FC-8; ALCA hook: AL-8" instead. "Pre-Output Audit (Pass 1)" is also a third name for Gate 1 (SK17-F02). Minor: every MHDAI class is "reported ... blocks nothing" (line 1226).
STRUCTURAL: yes

**SK17-F14** | Minor | cat 3 (manifest title; found under AL-9) | `.claude/canon-manifest/skill-index.json:5527`
Evidence: `"title": "Narration Theme Dialogue and Social Interaction Law"`
What is wrong: the H1 of the skill (SKILL.md:7) and `domain-map.json:177` give "Dialogue and Social Interaction Law". The "Narration Theme" prefix is not in any Part text. Same pattern at Part 28 (`skill-index.json:5315` "Narration Theme Novel Creative Flexibility Law" against H1 "Novel Creative Flexibility Law") and Part 36 (`:6468` "Narration Novel Thematic Law" against "Novel Thematic Law"); Part 2's row matches its H1. Part 2 Rule 2.3.6 (SKILL.md:410) and Part 26 (`character-psychological-law:848`) spell the title "Dialog and Social Interaction Law".
also at: skill-index.json:5315 and :6468 (other instances' groups).
STRUCTURAL: yes

**SK17-F15** | Info | cat 3 (domain map; found under AL-9) | `.claude/canon-manifest/domain-map.json:180`
Evidence: `"sub_domains": "Dialogue standards, social interaction mechanics, cross-language and species speech, idiom, oaths and proverbs"`
What is wrong: the entry omits what Part 29 owns by amendment: Cultivation Visibility and the Level-Once Rule (Rule 29.12.1.3, the rule Check #8 element 8-V reads), the novel-wide em-dash and contraction bars (Rules 29.2.1.1b and 29.2.1.1c, which Part 2 Rule 2.3.7 defers to), the Flowing Dialogue and Directness standards, voice and prosody (Area 4), relational address (Area 16), the MHDAI (Area 17) and the channel forms (Rule 29.14.3.3). The frontmatter description (SKILL.md:3) names the em-dash, contraction and Directness rules but not Area 12 or Rule 29.12.1.3. Part 2's own domain-map entry lists its amendments. Routing still works because the guardrails and Part 2 cite Rule 29.12.1.3 directly. Observation only.
STRUCTURAL: yes

**SK17-F16** | Info | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:106`
Evidence: "An Area that is roundabout, adds extra clauses, uses stiff or unusual wording, stacks or explains gestures, or restates dialogue in narration FAILs this item."
What is wrong: the Directness Rule is stated twice, in Rule 29.2.1.7b and in `guardrail-plain-language.md` (lines 49-83 and 22-D at 251-270). The copies agree on the faults and the test and differ on two points: Part 29 gives a FAIL with no threshold, while the guardrail lists one or two instances as findings and FAILs "at three or more in one Area block"; and Part 29 gives three calibration picks (Corin, Aalia, attribution) while the guardrail gives four (adds "Mear wrote each name and said it back with its rank", measured "against the four calibration lines", line 270). Read alone, Part 29 would FAIL one instance.
STRUCTURAL: yes

**SK17-F17** | Info | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:1393`
Evidence: `*"Forty head. Forty-six on the writ. Six short."*`
What is wrong: the Appendix C.2 specimen is one turn of three verbless fragments, the "chain of clipped fragments" that Rule 29.2.1.7a(4) (line 103) FAILs and the anti-pattern list at line 104 shows. The appendix preface (line 1375) says the specimens "are not a model of how long or how clipped speech should run" and C.2 says it illustrates PSM-1 and PSM-9 (line 1401), so the intent is clear; but Rule 29.4.4.1 lists "characteristically clipped" as a lawful signature (PSM-1) without saying how that sits beside 7a(4). The market-voice sample (lines 220-224) uses verbless replies too ("Four for the pair.", "Three,", "Four.").
STRUCTURAL: yes

**SK17-F18** | Info | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:271`
Evidence: "or an answer that answers the wrong question"
What is wrong: the Friction Floor beat list asks for imperfections in an Area, including a wrong-question answer; Rule 29.2.1.7a(2) and its closing sentence (line 103) say speakers "answer what the previous speaker said" and "a non-answering exchange FAILs". No sentence says a deliberate wrong-question beat is not a non-answering exchange, so an agent must guess where the line runs.
STRUCTURAL: yes

**SK17-F19** | Info | cat 1 | `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md:52`
Evidence: "unless the scene is specifically constructed around the comedy or tension of anachronism (the Chapter Spec names any such scene"
What is wrong: Principle P29-7 allows a spec-named anachronism scene (and names only Rule 29.2.1.1b as still binding there), while `guardrail-plain-language.md:97-98` and element 22-3 block modern slang with no such exception. Neither file says which governs in such a scene; only the escalation rule (plain-language.md:389-395) applies. Contractions stay barred there by P29-7's own earlier sentence.
STRUCTURAL: yes

### Part 29 summary
Critical 0 | Major 1 (F11, charged to category 2) | Minor 5 in this part (F09, F10, F12, F13, F14) | Info 5 (F15, F16, F17, F18, F19).

READ IN FULL: `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (1408 lines)

---

## FOR ANOTHER INSTANCE

- `guardrails/audit/guardrail-audit-gate-law.md:25`, `docs/index.html:507-509`, `skills/character-monster-law/SKILL.md:212`, `skills/worlds-calendar-law/SKILL.md:294`: "the count stays 22" in files that now count 24 Gate 1 checks (stale count; detail under SK17-F11).
- `skills/worlds-calendar-law/SKILL.md:262` (Rule 41.5.6.1) and `canon-manifest/dependency-graph.json:1759-1764`: both say Part 29 Rules 29.4.4.2 to 29.4.4.4 read a "closer and scene-final" paragraph; the text of those Part 29 rules holds no such reading (the paragraph readings sit in Part 36 Area 17, Check #19, and Part 2 Rule P2-Area-1a only says "where a count exempts the scene-final paragraph").
- `guardrails/_index.md:86` ("43 skills in all") against `:95` ("42 in total"), and `guardrails/authority/guardrail-consolidated-skill-reading.md:12` ("There are 43") against its lines 65-67 ("no layer beneath the 39 ... 39 files"): inconsistent skill counts (CG01).
- `guardrails/_index.md:87` says "commands C-1 to C-43"; `guardrails/commands/guardrail-command-law.md:174` registers C-44 `/clean-slate` and `commands/` holds 48 files (CG01).
- `skills/narration-novel-creative-flexibility-law` lines 796, 799, 995, 1362, 1464, 1467, 1495 and `skills/cultivation-move-taxonomy-law` line 1016: "Audit Pass 1" and "Audit Pass 2" legacy gate names (same root cause as SK17-F02).
- `canon-manifest/skill-index.json:5315` and `:6468`: manifest titles with a "Narration" prefix not in the H1 (same root cause as SK17-F14).

## Read record

- READ IN FULL: `.claude/skills/narration-novel-book-structure-law/SKILL.md` (1507 lines)
- READ IN FULL: `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (1408 lines)
- READ IN FULL (manifest rows): `.claude/canon-manifest/skill-index.json` lines 1 to 150 (Part 2 rows 2 to 143) and lines 5520 to 5731 (Part 29 rows 5523 to 5727)
- READ IN FULL (lane and comparison guardrails): `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`, `quality/guardrail-level-once.md`, `quality/guardrail-plain-language.md`
- Targeted passages only (cross-reference verification, not audited): `guardrail-audit-gate-law.md` lines 20-39, 112-121, 154-170, 205-213, 262-270, 300-344; `domain-map.json` lines 1-80 and the Part 29 entry; `dependency-graph.json` entries for Parts 2 and 29; `narration-content-density-law` lines 500-518 and 574-593; the cited passages in Parts 3, 4, 6, 11, 12, 14, 16 to 20, 22 to 26, 28, 30, 31, 33, 35 to 41; `agents/area-maker.md:170`, `agents/chapter-editor.md:82`, `agents/continuity-checker.md:268`.
- Incidental exposure (protocol rule 8): one Grep for `line_count` over `.claude` (the `story-memory/session-log/` folder was not excluded from that one search) printed a single matching line from each of two other instances' logs. I did not open those files and used nothing from them: the Part 3 and Part 20 Area counts above were re-verified from the skills and the manifest directly.
- NOT READ: none.
