# /run-canon-audit 2026-12-12 — instance SK16 log

- Instance: SK16
- Lane: CCIA and ALCA rule-facing (section A, skill instance)
- Category: 1 (Skills)
- Date: 2026-12-12
- Mode: read-only audit; this log is the only file written.
- File group (each SKILL.md read in full, with the Part's rows in `canon-manifest/skill-index.json`):
  1. `skills/narration-novel-creative-flexibility-law/SKILL.md` (Part 28, Tier 0); manifest rows lines 5311 to 5522
  2. `skills/narration-content-density-law/SKILL.md` (Part 35); manifest rows lines 6404 to 6463
- Specific instruction: Part 28 holds the prohibition list (Area 12) and the naming law (Area 20): check Area 12.2 against `guardrail-prohibited-creative-acts.md` (same forbidden realm list) and Area 20 against `guardrails/quality/guardrail-entity-naming-law.md`.

## Progress

(Findings and `READ IN FULL` lines are added below as each file is finished.)

### Interim notes (file 1 read to the last line, 1705 of 1705; verification of citations and manifest rows still running)

- Area 12.2 forbidden list (10 terms, same order) equals `guardrail-prohibited-creative-acts.md` (10 terms). Same "Nascent" carve-outs. AL-6 Grep of both skills: hits only inside the Area 12.2 prohibition list (lines 700-709, 718): lawful. File 2 (Part 35): zero hits.
- Area 20 vs `guardrail-entity-naming-law.md`: five-prong test, six-step 20.3 sequence, MAJOR list (a)-(g), five Check #17 sub-checks, 14 named-item Types, italic form, roman monsters all agree. Differences recorded below as findings.

---

# FILE 1 of 2: `skills/narration-novel-creative-flexibility-law/SKILL.md` (Part 28, Tier 0)

Base path for every file below: `E:\Code\saga-repo\.claude\`. Severities follow the protocol (lower of two when between). No Critical and no Major finding in this group.

## Checks that passed (file 1)
- Frontmatter `name` = folder name; description matches the Part (20 Areas, P28-1..12, N28-1..17, Area 12.3, Rules 20.8 and 20.9).
- Area numbering 1..20 contiguous, every sub-numbering contiguous, Appendix lists 20 Areas; the five-cluster Overview covers all 20 Areas exactly once.
- AL-6: Grep for the ten forbidden realm terms over both files: hits only inside the Area 12.2 prohibition list (lines 700-709 and 718): lawful. File 2: zero hits.
- Area 12.2 list equals `guardrails/authority/guardrail-prohibited-creative-acts.md` lines 31-36 (ten terms, same order, same "Nascent" adjective carve-outs; Part 13 V-2 and E-1, Part 21 Nascent Phase). Area 12.1 equals the guardrail's seven prohibitions plus Civilization Characteristic Violations, same order. Part 3 facts quoted in 12.2 verified (Soul is stage 8 of Tier 1, Monarch tops Tier 2, Core Formation/Assimilation/Solidification, Xiantian and Divine realms, Rule 1.7 = Phase-Appropriate Realm Vocabulary Mandate).
- Area 20 vs `guardrails/quality/guardrail-entity-naming-law.md`: five prongs, six-step 20.3 order, MAJOR list (a)-(g) incl. monsters, five Check #17 sub-checks (a)-(e), address-convention rule, 14 named-item Types, italic form, roman for monsters, documents italic / agreements roman, Rule 20.9: all agree. Differences are F10, F11, F12.
- Citation check: about 143 distinct Part-level locators of other Parts checked by Grep or by reading the cited passage (Part 2: 23, Part 3: 9, Part 5: 2, Part 6: 3, Part 7: 4, Part 9: 1, Part 10: 3, Part 12: 3, Part 13: 4, Part 16: 3, Part 17: 2, Part 18: 2, Part 19: 5, Part 21: 2, Part 27: 2, Part 29: 11, Part 30: 3, Part 32: 1, Part 33: 3, Part 36: 15, Part 37: 9, Part 38: 14, Part 39: 10, Part 40: 4, Part 41: 4, Part 42: 1). About 140 exist and say what is claimed; 3 are defective (F01, F02, F04) and one pointer into the gate law does not hold (F07). Also checked: 9 guardrail files named (all exist), command codes C-1, C-10, C-20 against `guardrail-command-law.md` lines 134-150 (correct), 5 command files (exist), 15 `ledger-*` folders named (all exist; 22 on disk), tool function `_parse_inline_formatting` (`tools/area_docx_creator.py:603`).
- Manifest rows (`canon-manifest/skill-index.json` 5311-5522): `skill_id`, `part` 28, `domain`, `consolidated`, `output_path` (file exists), `area_count` 20, all 20 Area numbers, titles and anchors agree with the skill. The 10 edges on Area 1 name Part 3 Areas 1-10, which exist (Part 3 has Areas 1-13+). Defects: F15, F16, F17.
- `domain-map.json:171-175` says Part 28 is Tier 0 (agrees). `dependency-graph.json` carries Part 28 edges (graph lines 458, 465, 472, 718, 941, 1005, 1054, 1193, 1236, 1242, 1249, 1354, 1362, 1382, 1390, 1515, 1600, 1606, 1613, 1676, 1753, 1893, 1998); what they say agrees with the skill; see F19 for what they leave out.

## Findings (file 1)

### SK16-F01 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:559` (Area 9.2, "From Part 12")
- Evidence: "Any formation array with effect radius at light-year+ scale (Part 12 Area 6.1 designates this as Part 28 territory)"
- Wrong: Part 12 Area 6.1 is "Relic Use in the Part 5 Framework" (`skills/energy-relics-and-artifacts-law/SKILL.md:437`) and holds no Part 28 text (Grep "Part 28" in Part 12: lines 149, 151, 164, 495, 1002, 1070, 1074 only). Part 12's real designation is Area 7.2, line 495 ("Tier 5 (Primordial) arrays: star system scale and above — governed by Part 28") and the Part 14 row at line 1074. "light-year" occurs nowhere in Part 12 (0 hits), so the threshold differs too, and the bullet repeats the Tier 5 bullet at line 558. Minor, not Major: the rule it means exists elsewhere in Part 12 and bullet 558 already covers the case.

### SK16-F02 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:74` (P28-11) with Area 9.2 lines 533-569
- Evidence: "The single list of these elements is Area 9.2" (the sentence goes on: any element another Part designates "is added to it there")
- Wrong: other Parts designate elements as needing Part 28 authorization that Area 9.2 does not list. Part 10 (`skills/technology-science-law/SKILL.md`): line 217 "Level 20 (Absolute Forge): Part 28 authorization required" and the same for the other 13 domains (lines 227-375); line 472 "S5 classification ... Part 28 authorization mandatory"; line 877 (Tier 16-20 science, CI Technology Level 20). Part 21 (`skills/society-civilization-law/SKILL.md:903`): "Part 28 authorization when the gap is 5 or more CCT levels". Part 7 (`skills/cultivation-fusion-law/SKILL.md:949`): the Impossible Pairing category exceptions "also require Part 28 authorization". Part 12 (`skills/energy-relics-and-artifacts-law/SKILL.md:1070`): "any deviation from standard Tier classification or power ceiling rules require Part 28 authorization". Area 9.2's Part 10 entry reads "S3+ AI sentience at exceptional ontological boundary cases" (line 555) and Area 16 (line 1023) says "requires Part 28 review"; Part 10 line 466 says plain S3 sentience "is REAL" with no authorization, S4 only in exceptional cultivation-integrated cases (line 469) and S5 always (line 472). Three wordings, none equal to Part 10's. Minor, not Major: P28-11's catch-all binds the other Parts' designations anyway and Phase 1 reaches none of these tiers.

### SK16-F03 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1016` (Area 16, Canon-Part 3 row)
- Evidence: "cultivation breakthroughs are the most common Tier 2 Authorization context"
- Wrong: Area 9.2 lists for Part 3 only "Narrative participation of a character at the Divine Sea Realm or above" (line 538), and Part 3 says the same (`skills/cultivation-power-and-lifespan-law/SKILL.md:2573`: Tier 2 Authorization "before any narrative deployment of a Divine Sea Realm cultivator"). An ordinary breakthrough is not on the list, so the table row and "the single list" disagree and an agent cannot tell whether every breakthrough needs the foreshadowing-across-two-scenes standard of line 571.

### SK16-F04 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1045` (Area 16, Canon-Part 30 row)
- Evidence: "Phase 1 Story Laws (P30-L1 through P30-L7)"
- Wrong: Part 30 holds nine Story Laws. `skills/narration-novel-macro-story-law/SKILL.md:307` "Law P30-L8 — Phase 1 Forbidden Entity Law (Locked Canon — Authority Tier 0)" and `:330` "Law P30-L9 — Phase 1 Sentient-Monster Law (Locked Canon — Authority Tier 0)". The row lists what is "Specifically Locked" and leaves out the two laws the Gate 1 forbidden-entity check enforces (gate law line 28).

### SK16-F05 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:97` (Area 2.2), also at 11 and the Area 16 table 1011-1052
- Evidence: "Locked Canon (governed by Parts 2 to 33 and 35 of the SSC Canon) includes:"
- Wrong: the Part lists stop before the newest Parts. Line 11 ("Governing Canon Parts Cross-Reference") ends at Part 41. Area 16 is described as "mapping Part 28's relationship to every other Canon Part" (line 24) but has no row for Parts 42, 43, 44, 45, although the skill itself cites Part 42 (lines 1597, 1622, 1644) and `canon-manifest/dependency-graph.json` has two HARD edges between Parts 28 and 42 (lines 1893-1898 and 1998-2002). Area 2.2 names Locked Canon from Parts 2-33 and 35 only, yet Area 16 calls Part 40 (line 1051) and Part 41 (line 1052) "Locked Canon".

### SK16-F06 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1417` (Rule 19.2), also at 1334 (Rule 18.3.1), 1611 (Rule 20.8.2(a))
- Evidence: "Every Area-producing command ([START STORY], [NEXT AREA], [NEXT CHAPTER], [NEXT PART], [NEXT SECTION], [NEXT PHASE], [REVISE AREA], [REDRAFT AREA], [REDRAFT CHAPTER])"
- Wrong: the list is the nine commands written before 2026-10-07. `guardrails/commands/guardrail-command-law.md:39-41` says every Area-producing command runs the Decision Consultation Gate, line 102 adds `/create-chapter` (C-42) and `/revise-chapter` (C-43), and `commands/create-chapter.md:143` runs the Gate at its Step 0, so [CREATE CHAPTER] is missing from the list; `commands/revise-chapter.md` has no Decision Consultation text, so whether [REVISE CHAPTER] is in or out is not stated anywhere. Rule 18.3.1 (line 1334) defines the Position Header duty by "the commands enumerated in Rule 19.2". Rules 15.10, 17.4, 18.3.3 and 20.8.2(a) (lines 995, 1268, 1340, 1611) describe only per-Area file pairs and the two `area_*` writer scripts; nothing says what applies to a whole-built Chapter (Part 2 Rule 6.3.4a; gate law lines 311-400; `tools/chapter_builder.py`). Also at: `skills/narration-novel-book-structure-law/SKILL.md:1296` (Part 2 Rule 9.10.3) carries the same nine-command list (for the Part 2 instance).

### SK16-F07 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1495` (Rule 19.7), also at 993, 995, 1362, 1464, 1467, 796, 799
- Evidence: "Audit Pass 1 scope includes a Decision Consultation Compliance Check"
- Wrong: the pointer (`guardrails/audit/guardrail-audit-gate-law.md`, "Two-Audit Mandate") does not hold. That guardrail is titled "The Two-Gate Audit Pipeline"; "Two-Audit Mandate" occurs nowhere under `.claude` except this skill (and a stray diff in `temp/`), and "Audit Pass" is used only by Part 28 (6 hits), Part 29 (2) and Part 6 (1) (counts by Grep; Part 29 and Part 6 lines not opened). Its 24-check list (lines 23-60) holds no Decision Consultation Compliance check, and none for the claim at line 1362 that "Post-Draft Audit (Pass 1) includes a check that all three tier names are present". The Gate 2 half is real (gate law lines 147-152 read the Area Title Block). Minor, not Major: the commands run the Gate by procedure and the checker follows the guardrail's 24 checks, so nothing is mis-steered today; but the safeguard the skill promises (Failure Mode A, 19.6) has no implementing check.

### SK16-F08 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1291` (Area 17.5)
- Evidence: "A contradiction between new prose and established ledger lore is a CCIA violation."
- Wrong: `guardrails/audit/guardrail-ccia.md:8-10` says CCIA audits the governance system "not narrative prose content (that's FCIA) and not ledger operational correctness (that's ALCA)", and Part 28 itself at line 1014 calls the same event "AL-10 failures". One event, two owners inside Part 28.

### SK16-F09 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:721` (Area 12.2, Enforcement) against line 699
- Evidence: "without it being an in-prose act of explicit correction or a canonical character correcting another character's false terminology"
- Wrong: line 699 heads the list "Forbidden Realm Names (Hard Block — All Contexts)" and `guardrails/authority/guardrail-prohibited-creative-acts.md:29` says "hard block, all contexts" with the terms nameable only inside a prohibition list (lines 38-41). The Enforcement sentence adds a correction exception that the guardrail does not have. Both can be followed by obeying the stricter one, so Minor; an agent still cannot tell whether a character may say the term to correct someone.

### SK16-F10 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1529` (Area 20.2 prong 3), also 1525
- Evidence: "Recurrence is one sign among others that the entity matters; the story decides"
- Wrong: `guardrails/quality/guardrail-entity-naming-law.md:8-14` says an entity MUST be named "if ANY of the 5 prongs holds" and lists "it recurs (the naming obligation triggers at the recurrence)". The skill makes prong 3 a story judgment (line 1525: "or if the story makes it matter as prong 3 describes"). Check #17(a) (an unnamed entity that passes the test) can get two verdicts for a recurring unnamed entity.

### SK16-F11 | Minor | category 1 | STRUCTURAL: yes (confirmed by Grep: Part 28 never names the Move-Naming Law or Rule 42.12.2.3; "Part 42" appears only at lines 1597, 1622, 1644)
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1568` (Area 20.5(b)), also 1541 (20.3 step 3) and 188-189 (3.2 Named Moves)
- Evidence: "every new name complies with the 20.3 register, convention, and distinctiveness requirements"
- Wrong: `guardrails/quality/guardrail-entity-naming-law.md:41-44, 158-172` and `guardrail-audit-gate-law.md:30-31` make Check #17(b) also read each new Named Move name against the Move-Naming Law of Part 42 Rule 42.12.2.3 "in the Area 20.3 sequence". Part 28's 20.3 step 3 lists conventions for persons, places, factions, events and roads, none for moves, 20.5(b) does not mention the law, and 3.2 says Named Moves "may be named freely". The skill that owns Check #17 omits the move rule; the guardrail governs, so Minor.

### SK16-F12 | Minor | category 2 (the guardrail owns the wrong number; found by SK16 in the Area 20 comparison) | STRUCTURAL: yes
- File: `guardrails/quality/guardrail-entity-naming-law.md:31-32`
- Evidence: "2 to 3 crafted candidate names + SKIP (four in all)"
- Wrong: Part 28 says "three or four in all" at lines 1550, 1451 and 1656. Two candidates plus SKIP is three; four is the maximum, not the total.

### SK16-F13 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:240` (DP-2, last two sentences)
- Evidence: "The speech is built from plain words (a ceremonial speaker keeps the tone and the fixed phrases of the occasion, in plain words)"
- Wrong: the whole sentence, with its "; the depth stays in full. (plain vocabulary, 2026-10-06)" tail, is written twice in a row. An accidental duplicate; the copies agree.

### SK16-F14 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-novel-creative-flexibility-law/SKILL.md:1013-1014` (Area 16, Guardrails row and Gate audit row)
- Evidence: "The [CANON CHECK: passage] command (C-20) applies Part 28's 5-question Flexibility Audit Protocol to any submitted passage"; and "[RUN CANON AUDIT] (C-10) manually invokes the FCIA."
- Wrong: both command descriptions are stale. `commands/canon-check.md:11-19` has the continuity-checker read each governing Part and report VALID or INVALID with the rule cited; it names no five-question protocol (Grep for "Flexibility Audit", "five", "5-question": 0 hits). `commands/run-canon-audit.md` runs CCIA, FCIA and ALCA (9 hits) and `guardrails/audit/guardrail-canon-scorecard.md:8` says it covers every file under `.claude/`; the row names FCIA alone. The command codes themselves (C-1, C-10, C-20) are correct.

### SK16-F15 | Minor | category 3 (the manifest owns the wrong values; found under AL-9) | STRUCTURAL: yes
- File: `canon-manifest/skill-index.json:5406` (Part 28 Area 4), `:5483` (Area 15), `:5518` (Area 20), `:6445` (Part 35 Area 5)
- Evidence: `"line_count": 101` (Part 28 Area 15)
- Wrong: the convention that fits 17 of 20 Part 28 rows and 6 of 7 Part 35 rows is next-heading line minus this heading line (last Area: end of file minus its heading). By it: Part 28 Area 4 is 114 (heading 216, next 330), manifest 113; Area 15 is 103 (904 to 1007), manifest 101 (the 2026-11-01 Directness pointer, SKILL.md lines 959-960, is the two lines); Area 20 is 188 (1517 to 1705), manifest 187; Part 35 Area 5 is 28 (517 to 545), manifest 25 (CDL2-L8, SKILL.md lines 540-542, added 2026-11-01). The manifest was built before the 2026-11-01 amendments. `line_count` steers nothing, so Minor.

### SK16-F16 | Minor | category 3 (found under AL-9) | STRUCTURAL: yes
- File: `canon-manifest/skill-index.json:5393` (Area 2) and the same `"related": []` for Areas 3-19 (5400, 5407, ... 5512)
- Evidence: `"related": []`
- Wrong: `guardrails/authority/guardrail-consolidated-skill-reading.md:53-57` says each manifest Area holds "that Area's cross-Part `related` edges". The manifest holds edges only for Area 1 (10 HARD edges to Part 3 Areas 1-10, lines 5325-5386, which exist and agree with the Area 1 table). The skill's "Cross-References (Area N)" tables for Areas 2-19 (SKILL.md lines 161, 208, 322, 376, 423, 458, 506, 577, 625, 655, 744, 838, 896, 999, 1054, 1307, 1378, 1504) give edges that the manifest lacks, including the Area-specific SOFT/HARD classifications of Areas 7, 8, 18 and 19 (for example Area 8 `cultivation-power-and-lifespan-law` §Area 10 SOFT, line 519). Part 35's `related: []` is correct (its Appendix A, line 596, says it has no table).

### SK16-F17 | Info | category 3 (found under AL-9) | STRUCTURAL: yes
- File: `canon-manifest/skill-index.json:5315`
- Evidence: `"title": "Narration Theme Novel Creative Flexibility Law"`
- Wrong: the skill's title is "Novel Creative Flexibility Law" (SKILL.md:7). The same "Narration Theme" prefix is on the Part 29 row (line 5527); Part 35's title ("Content Density Law (CDL-2)", line 6408) matches its skill. Nothing reads the field; Info.

### SK16-F18 | Info | category 3 (found under AL-9) | STRUCTURAL: yes
- File: `canon-manifest/domain-map.json:174`
- Evidence: `"sub_domains": "Negotiable vs. Locked Canon, Tier 1/Tier 2 flexibility, prose-to-Base-Info conversion; the Entity Naming Law (Area 20)`
- Wrong: the Part 28 entry routes only the topics of Areas 2 and 20. Grep of `domain-map.json` finds no route for Prose Depth / Depth Pillars (Area 4), Authorization Protocol (9), Prohibited Creative Acts (12), Narration Standards (13), Contextual Earning (15), Lore Creation (17), Structural Naming (18) or the Decision Consultation Gate (19), while the Part 2 entry (line 18) lists "Area depth mandate". `guardrail-domain-ownership.md` tells agents to consult this map rather than guess.

### SK16-F19 | Info | category 3 (found under AL-9) | STRUCTURAL: yes (a fix would add edges to the manifest)
- File: `canon-manifest/dependency-graph.json` (Part 28 and Part 35 edges)
- Evidence: Part 35 has 6 edges (lines 1018, 1214, 1221, 1228, 1235, 1774); Part 28 has about 25.
- Wrong: the graph is a subset of what the two skills declare (Part 28 Area 16: 37 Part rows; Part 35 Area 7: 12 rows covering about 25 Parts). None of the category-governing edges of Part 35 Area 7 (Parts 3, 5, 6, 8, 22 to 27, 29, 16 to 20, 32, 33, 39) is in the graph. The graph has an edge Part 35 -> Part 41 (lines 1774-1778, "Part 41 Area 5, Rule 41.5.6.1") that Part 35's text never cites (see Addendum). Three Part 28 edges name `authority_part: 1` (lines 459, 466, 942), a Part with no skill. Information for the manifest instance.

### Other observations in file 1 (not counted as findings)
- Area 10.2 table (lines 598-615) names 16 check categories and omits Parts 4 and 6, which Rule 10.1 (line 592) itself uses as examples; it reads as a minimum, so not reported.
- Rule 20.4 line 1559 "(the placement of a Tier A side character is open for the author's ruling)": an acknowledged open item with an escalation path (`guardrail-entity-naming-law.md:181-184`); not a defect.
- Area 17.2 has no category for monsters, Named Moves or manuals; those sit in Part 37 Areas 3.8 to 3.10 and Part 40, and the Part 37 Monster template carries no "Lore (Part 28 Area 17)" block. Information only.
- P28-5 (line 56) says Part 2 owns the size figures "and its reasoning is not restated here", then Area 4.1 (line 224) restates them. The copies agree (1,600/1,800/2,000; 1,280 to 2,400), so not reported.
- Whole-Part checks on `Governing Authority` line (line 33): "escalate via `/run-canon-audit`" is the shared line of the skills; see Addendum.

READ IN FULL: E:\Code\saga-repo\.claude\skills\narration-novel-creative-flexibility-law\SKILL.md (1705 lines)

---

# FILE 2 of 2: `skills/narration-content-density-law/SKILL.md` (Part 35, Tier 1)

## Checks that passed (file 2)
- Frontmatter `name` = folder name. Seven Areas (1 to 7) match Overview, manifest and Appendix. `Authority Tier: 1` agrees with `domain-map.json:209` (tier 1).
- AL-6: zero forbidden-vocabulary hits.
- Manifest rows (`skill-index.json` 6404-6463): `skill_id`, `part` 35, `domain`, `title` ("Content Density Law (CDL-2)" = H1), `output_path` (exists), `area_count` 7, all seven Area numbers, titles and anchors agree; `related: []` on all seven agrees with Appendix A (line 596). `line_count` 6 of 7 agree (Area 5: F15).
- Arithmetic and cross-table checks: all 32 Anchor values in 3.4 equal the Anchor column of 3.2 and 3.3; every superlative in 3.5 (peak, second-highest, minimum, tied) re-derived from the tables and correct; worked examples in 2.1 and CDL2-P6 add up (700+400+350+300+250 = 2,000; 1,100/2,000 = 55%); Section names and durations (1.00, 1.50, 1.50, 1.00, 1.50, 1.50, 0.75, 0.25 = 9.00 years) equal Part 30 lines 245-252; Phase Day 9, 83, 136 and "about 86" equal Part 30 lines 258 and 450.
- Cross-citations: Part 2 P2-Area-7 (line 225), P2-Area-1, §1.5.1, §1.6.2.1, Rule 6.3.4a (line 782); Part 28 Areas 2.2, 4.2, 4.5; Part 29 Rule 29.2.1.7b (line 106); Part 36 Areas 8, 15.2, 15.5 (Novel Elements Lookup at line 611), dimensions 16-J and 16-K; Part 38 Rules 2.3.5 (line 349) and 38.5; `guardrail-threshold-consultation.md`; `guardrail-audit-gate-law.md`; commands `/chapter-spec complete`, `/next-chapter`, `/next-section`, `/next-phase`, `/reset-chapter`, `/reset-phase`, `/reset-story`, `/hard-reset` (all exist); `agents/area-scorer.md` (independent reader pass, tracker, report order agree). About 35 locators, all present; P30-3 and P30-14 pending (Addendum).
- Part 2 Rule P2-Area-7 (line 225) points to "the method of Part 35 Area 4.5" for counting words; Area 4.5 item 2 (line 507) states that method. Agrees.
- `guardrails/quality/guardrail-content-density-law.md` agrees with Part 35 on the 11 categories, four Anchor lines, tracker path, date line set aside, Area as the scored unit; difference: F22.

## Findings (file 2)

### SK16-F20 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:20` (Overview), also at 3 (description), 10 (Domain), 12 (Version)
- Evidence: "the seven governing laws of the framework (CDL2-L1 through CDL2-L7) (Area 5)"
- Wrong: Area 5 now holds eight laws; line 540 reads "Law CDL2-L8 — Density Never Requires Explaining (Canon Amendment 2026-11-01)". Line 12 still says "Last Updated 2026-10-31", a day before that amendment (`guardrails/_index.md:3` says Canon v10.0 Last Updated 2026-11-01).

### SK16-F21 | Minor | category 3 (found under AL-9; the domain map owns the wrong text) | STRUCTURAL: yes
- File: `canon-manifest/domain-map.json:210`
- Evidence: "four-level enforcement pyramid ... governing laws CDL2-L1 through CDL2-L7"
- Wrong: the skill says "The pyramid has three levels, numbered 2 to 4" (SKILL.md:219) and CDL2-P7 (line 51) says "three levels"; it has eight laws (F20).

### SK16-F22 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:498` (Area 4.4)
- Evidence: "It has six rows, which the Area Scorer's charter names and lays out"
- Wrong: `agents/area-scorer.md:140-148` lays out seven rows; the seventh is Vocabulary (plain vocabulary, 2026-10-06). Also at `guardrails/quality/guardrail-content-density-law.md:39` ("It has six rows, named in the Area Scorer's charter"). The charter owns the layout, so the two summaries are the stale copies.

### SK16-F23 | Minor | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:596` (Appendix A) with Area 7 lines 565-586
- Evidence: "Part 35 carries no Cross-References table; its dependencies are the rows of Area 7."
- Wrong: Area 7, the "master" map, has no row for Parts 4, 13, 14, 21 and 31, although line 11 lists them and the category definitions name them as governing (Category 3 line 93: Part 4; Category 4 line 104: Part 31; Category 5 line 115: Parts 13, 14, 21; Category 10 line 170: Parts 13, 14).

### SK16-F24 | Info | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:106` (Category 4, TECHNOLOGY)
- Evidence: "technology — Tier 1 through Tier 6 per Part 8 — in any narrative context"
- Wrong: Part 8 has 20 tiers (Part 28 line 1021 calls it the "20-tier technology scale"); Tier 6 is the Phase 1 effective ceiling (`skills/narration-novel-macro-story-law/SKILL.md:110`). The text does not say it is Phase 1 only, while CDL2-L5 (line 532) says the categories apply in all Phases. An agent scoring a later-Phase Tier 7+ scene could not tell whether it counts as TECHNOLOGY.

### SK16-F25 | Info | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:54` (CDL2-P8)
- Evidence: "it needs no justification"
- Wrong: Area 2.4 (lines 240-243) has the AI identify "its narrative justification", name "the story reason" in the note and record "narrative justification" in the Advisory notes table. Whether the Area Scorer writes a reason is unclear (P8 reads as: the author supplies none).

### Other observations in file 2 (not counted)
- EMOTIONS and CHARACTER DEVELOPMENT have identical Low-Anchor-High cells in all eight Sections (lines 276-277, 294-295). A design choice, not a contradiction.
- The two Governing Authority lines (Part 28:33, Part 35:602) say "escalate via `/run-canon-audit`", a shortened form of the two routes in `guardrails/_index.md` (Escalation rule). Shared wording; see Addendum.

READ IN FULL: E:\Code\saga-repo\.claude\skills\narration-content-density-law\SKILL.md (602 lines)

---

## FOR ANOTHER INSTANCE
- CG01: `guardrails/audit/guardrail-audit-gate-law.md:125` says "The count of checks is 23"; the same file (line 23) and every other source say 24.
- CG01: `guardrails/authority/guardrail-consolidated-skill-reading.md:12` "There are 43 of them" against `:65-67` "no layer beneath the 39 ... The canon skill layer is 39 files" and `guardrails/_index.md:95` "42 in total" (and `_index.md:86` "43 skills").
- CG01: `guardrails/_index.md:87` "commands C-1 to C-43" while `guardrail-command-law.md:174` lists C-44 `/clean-slate`.
- CG01 and HA: `guardrails/quality/guardrail-entity-naming-law.md:173-175` still grandfathers the move written "in the frozen Chapter 001", a Chapter that no longer exists after `/clean-slate`.
- CM01: `canon-manifest/dependency-graph.json` lines 459, 466, 942 (`authority_part: 1`) and `domain-map.json` lines 4 and 10 (Parts 1 and 34) name Parts that have no skill.
- Part 2 instance: `skills/narration-novel-book-structure-law/SKILL.md:1296` nine-command list lacks C-42 and C-43 (see F06).
- HA (category 6): `.claude/temp/starward-codex-canon-paths.patch` is a stray diff holding a copy of Part 28 text (hits seen at its lines 1119-1252).
- Orchestrator: `.claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md` is not in the protocol's inventory (22 ledger folders, 13 specs, 12 calibration passages), so no instance may have been assigned to it. I read it once (targeted, to verify the Part 35 Area 4.5 schema): it is the empty template, all eight sections present, the Section 1 targets equal Part 35 Area 3.2, no written-history residue.
- Skill instances for Parts 8, 36 and 39: the shared Governing Authority line is absent from `technology-scale-law`, `narration-novel-thematic-law` and `character-behavioral-synthesis-law` (present in the other 41 of 44 folders; Grep count). Their wording may differ; not checked.

## Addendum: verification results (every pending check is closed)

- Move-Naming Law in Part 28: Grep for `Move-Naming|42\.12\.2\.3|Part 42` returns only "Part 42" at lines 1597, 1622, 1644. F11 stands.
- "Part 41" in Part 35: 0 hits (Grep `Part 41|41\.5\.6`). The graph edge Part 35 to Part 41 (`dependency-graph.json:1774-1778`) has no text behind it. F19 stands.
- Shared line "Conflicts are never resolved silently — escalate via `/run-canon-audit`": 42 hits in 41 of the 44 skill folders (Part 38 has two). An intended repeated line whose copies agree, and a short form of the two routes in `guardrails/_index.md`, which the same sentence is "Subordinate to". Not reported.
- Part 30: `P30-3` (line 43), `P30-14` (line 76) and "Area 2 — Phase 1 Narrative Arc Map" (line 415) exist, as Part 35 cites (Part 35 Area 7 calls it the "Phase 1 Section Arc Map": a paraphrase, not reported).
- Tools: `area_md_creator.py`, `area_docx_creator.py`, `chapter_builder.py` exist (six scripts on disk, as `guardrail-authorized-scripts-only.md` says).
- Spread checks on terms Part 28 quotes, all present as quoted: Part 21 CCT-15+ (line 287); Part 22 ACR, STF, SII (lines 77, 79, 91); Part 23 AFF-14; Part 24 Tier I Sovereign to Tier V Common; Part 25 CPT-1 Hierarchical-Sacral, CPT-3 Mercantile-Exchange, CPT-5 Syncretic-Adaptive (lines 468, 496, 524); Part 20 IE-3 Expansion Event and IE-5 Core Shift Event (lines 374, 376); Part 26 PIS-7 (line 55); Part 32 CT-Band Tier 15 to 20 (line 848); Part 33 WS-VII and Absolute Prohibition. `commands/hard-reset.md:2` agrees in substance with the Part 28 description of C-1 (ledger descriptions kept, event logs cleared); it also deletes specs and agent-memory notes, which that sentence does not say. Not reported.
- CDL-2 tracker file: see FOR ANOTHER INSTANCE. `commands/clean-slate.md:29-30` returns it to the empty template; it is in that state.

### SK16-F26 | Info | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:504` (Area 4.5)
- Evidence: "returned to its empty template by a reset (`/reset-chapter`, `/reset-phase`, `/reset-story`, `/hard-reset`)"
- Wrong: the list omits `/clean-slate` (C-44), which `commands/clean-slate.md:29-30` says returns the tracker to its empty template. Harmless: the tracker is in that state.

### SK16-F27 | Info | category 1 | STRUCTURAL: yes
- File: `skills/narration-content-density-law/SKILL.md:507` (Area 4.5 item 2, the counting method)
- Evidence: "leaving out the Title Page, the Chapter Header Block, the Area Title Block, the date line, horizontal rules and HTML comments"
- Wrong: the tracker's own statement of the same method (`story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md:28-32`) also leaves out "break marks" and fixes token rules (hyphenated compounds and possessives are one token; italic asterisks and ellipses alone are not tokens). Part 2 Rule P2-Area-7 (`skills/narration-novel-book-structure-law/SKILL.md:225`) sends the Check #10 count to "the method of Part 35 Area 4.5", so whether a `* * *` break mark (3 tokens) is counted depends on which text is read. A few tokens at most; it matters only at the 1,280 and 2,400 edges.

## Final tally (SK16)
- Files: 2 of 2 read in full (1705 + 602 lines). NOT READ: none.
- Critical 0 · Major 0 · Minor 20 · Info 7.
- Minor (20): F01 to F16, F20, F21, F22, F23. Info (7): F17, F18, F19, F24, F25, F26, F27.
- By category that owns the wrong text: category 1: 16 Minor and 4 Info (F24 to F27); category 2: 1 Minor (F12); category 3: 3 Minor (F15, F16, F21) and 3 Info (F17, F18, F19), all found under AL-9.
- Lane checks: Area 12.2 forbidden list equals the prohibited-acts guardrail list; AL-6 clean in both files; Area 20 agrees with `guardrail-entity-naming-law.md` except F10, F11, F12.
- Nothing was edited except this log. No file was run.
