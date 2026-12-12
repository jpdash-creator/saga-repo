# /run-canon-audit 2026-12-12 — instance SK08 log

- INSTANCE: SK08
- LANE: CCIA and ALCA rule-facing (section A, skill instance)
- CATEGORY: 1 (Skills)
- DATE: 2026-12-12
- FILE GROUP:
  - `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` (Part 6); manifest rows `canon-manifest/skill-index.json` lines 640 to 795
  - `.claude/skills/manual-and-weapon-style-law/SKILL.md` (Part 42); manifest rows `canon-manifest/skill-index.json` lines 13403 to 13852
- Special focus from launch prompt: the two Parts must agree on move types, grades, the access table, move counts per manual and the Move-Naming Law (Part 42 Rule 42.12.2.3, Canon Amendment 2026-10-08).
- Mode: read-only. The only file written is this log. No agent-memory note written.

## Read set

- Guardrails read: `_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`; protocol `temp/run-canon-audit-protocol.md`.
- READ IN FULL: .claude/skills/cultivation-move-taxonomy-law/SKILL.md (1406 lines)
- READ IN FULL: .claude/skills/manual-and-weapon-style-law/SKILL.md (1536 lines)
- NOT READ: none.
- Manifest rows read in full: skill-index.json 636-800 (Part 6) and 13398-13857 (Part 42). dependency-graph.json and domain-map.json were Grepped by Part number (they key on `authority_part` and `dependent_part`, not on skill id) and the Part 6 and Part 42 entries read.
- Targeted reads of other files, to verify cross-references only: Part 3 (Areas 1.2.1, 1.7, 8.4, 12.4, 16.2 to 16.6), Part 4 (Areas 1.2, 1.3, 1.4, 2.2 to 2.5, 3.3), Part 7 (Rule 11.2.1), Part 28 (Rules 20.3, 20.8), Part 30 (Law P30-L1), Part 33 (Areas 2.9, 18.2), `ledger-manuals/_index.md` lines 14-29, `tools/manual_ledger_query.py` lines 1-40, 200-212, 650-682, 1318-1332, ledger file existence by Glob.
- AL-6 forbidden realm vocabulary: Grep of both files (case-insensitive) for Nascent, Foundation Establishment, Qi Condensation, Golden Core, Spirit Severing, Dao Seeking, Mahayana, Tribulation Transcendence, Eternal Life, Immortal Ascension: zero hits in either file. (Part 6 "Golden Root" is a Meridian Root name, not a realm label.)

## Verified in agreement (no finding)

- Move types: eight, same names and order in Part 6 Area 2.2 and Part 42 Rule 42.2.1.1; grade codes BAS INT ADV ELI SIG FUS CAT MYT map one to one.
- Access Table: Part 6 Table 4.1 vs Part 42 Rule 42.3.2.2 matrix, all 72 cells (8 types x 9 groups) agree; Part 3 Area 16.2 ceilings agree with both; the nine group labels and the AG1 to AG9 realm lists agree; Rule 42.3.3.2 unlock realms agree with the matrix.
- Part 42 composition table (Rule 42.2.3.2) recomputed from the rounding rule (Rule 42.2.3.1) for all 8 grades x N=5..15 (88 cells): all agree. Move-count ranges (Rule 42.2.2.2) vs hero seeds (Rule 42.11.3.1): agree.
- Weapon registry: 12 family counts sum to 79; 20 Prominent, 19 Standard, 40 Niche recounted: agree. Per-weapon manual totals 63 / 58 / 52 and 4,442 total recomputed from the Rule 42.9.3.1 table: the arithmetic of the Part agrees with itself (see F02 for the ledger).
- Move-Naming Law: Part 6 Area 6.2 note and Checks paragraph, Part 42 Rule 42.12.2.3 (a) to (h), `guardrails/_index.md` Manuals bullet and the Part 28 Rule 20.3 steps 1, 2 and 5 it cites all agree (one or two words; three only as the rule allows; weapon type, level and grade; never place, setting, tactic or enemy).
- Part 42 Area 15 Amendments 1, 2, 3(a to f) and 10 texts are present word for word in Part 6 (Rule 9.1.1, Type 5 sentence, Rule 7.4.2, Method L-2 pointer, Area 4 pointer, Rules 6.5.1a, 6.5.2, 6.5.3, 6.5.5, Area 6.2). Amendments 4 to 8 targets confirmed applied: the Manual Kit pointer line (Amendment 4) is present in all 8 hero ledgers and 19 side and villain ledgers (Grep count 28 hits in 27 files); Part 37 (Threshold O-6, Area 3.12, registry row, Area 7 row "Part 42 to Part 37" at line 2353), Part 28 Rules 20.8.1, 20.8.4, 20.8.7, Part 12 Rule 2.2.3 note (line 164), Part 33 Areas 18.2 item 10 and 2.9 pointer, Part 3 Area 16.2 pointer (line 2034). Amendment 11 is the exception (F01).
- Part 6 sub-function list vs Part 42 Rule 42.10.5.2 function table; Part 6 Area 5.3 cost classes and forms vs Part 42 Rules 42.6.2.1, 42.10.5.4, 42.10.5.5: agree.
- Fusion baseline: Part 6 states no figure; Part 7 Rule 11.2.1 holds 20% base, 50% maximum; Part 6 Area 1.4 "50% for others" agrees with it.
- Area 16 arithmetic: 59/48/35/30 manuals per discipline recomputed from Rule 42.16.3.1; 50 + 11 + 4 = 65 disciplines; "2,837 manuals" equals the validator's cultivation-axis manual count.
- Part 4 locators Part 6 and Part 42 cite (affinity efficiency figures, milestones, 11 soul types, 12 rungs, 5 Heart levels, 50-type catalog in 7 domains with Swords and Strength) agree. Part 3 Depletion States, Rule 16.2.1, Area 16.4 conditions, Rule 1.7.3 ("Ruler Level 9 Low is the last legal Phase 1 designation") agree with Part 42 Rules 42.3.3.5 and 42.13.1.4. Part 30 seal end-states (Ruler L7 Low, Ruler L6 High) and Law P30-L1 agree with Part 42 and Part 6 Area 11.8.
- Hero realms in Rule 42.11.1.4 agree with `ledger-character-hero/_index.md` (Varys Ruler L3 Mid, Valia Ruler L1 Mid, Aeries Ruler L2 Mid, Aalia Ruler L1 Mid, Varya Tier 1 Unawakened).
- Paths named by Part 42 all exist: the 7 ledger files of Rule 42.7.2.2, `sol-star-system.md`, the 8 hero ledgers, 7 guardrail files, `tools/reset_story.py` (Step 5b present), `tools/manual_ledger_query.py`, and the commands `/rewind-to`, `/redraft-area`, `/redraft-chapter`, `/restore-archive`, `/reset-chapter`, `/reset-phase`, `/revise-area`, `/reset-story`, `/reset-ledgers`, `/hard-reset`.

## Manifest accuracy (AL-9)

- Part 6 row: `skill_id` cultivation-move-taxonomy-law, `part` 6, `title` "Cultivation Move Taxonomy Law", `output_path`, `area_count` 12 all agree. Area 1 to 12 numbers, titles and anchors agree with the skill headings. `line_count` agrees for Areas 1, 2, 3, 5, 8, 10, 11 and 12 (Area 12's figure of 276 includes the three closing sections); Areas 4 (56 vs 58), 6 (80 vs 85), 7 (48 vs 52) and 9 (42 vs 44) lag by 2 to 5 lines (amendments applied after the count; Info I6).
- Part 6 `related` edges: all ten name `cultivation-combat-and-fight-law` Areas 1 to 10, which exist (Part 5 `area_count` 16). The skill's own table says "Areas 1 to 16" (Info I6).
- Part 42 row: `skill_id`, `part` 42, `title`, `output_path` agree; `area_count` is 15 but the skill has 16 Areas (F04). Areas 1 to 15 numbers, titles and anchors agree. `line_count` agrees for Areas 1, 2, 3, 4, 6, 8, 9, 11, 13, 14; lags for Areas 5 (75 vs 77), 7 (119 vs 121), 10 (261 vs 266), 12 (77 vs 94) and 15 (120 vs 124).
- Part 42 `related` edges: all 41 edges name an existing skill and an Area number within that skill's `area_count`; spot-read for content: Part 14 Area 5.3, Part 33 Area 16, Part 29 Area 12, Part 41 Area 9, Part 30 Area 1 all say what the edge claims.
- dependency-graph.json: Part 42 has 21 outgoing edges (authorities 2, 3, 4, 6, 7, 12, 17, 18, 19, 22, 23, 25, 28, 29, 30, 33, 37, 38, 39, 40, 41) that match its own Area 14.2 table exactly, and 10 incoming edges (from Parts 3, 6, 12, 17, 18, 19, 28, 33, 37 and 45). Part 6 has 7 outgoing and 7 incoming edges, including 6 to 42, 42 to 6, 45 to 6 and 44 to 6; Part 6's own Cross-Part Dependencies table lists 22 Parts, so edges for Parts 4, 7, 11, 12, 14, 17, 18, 19, 24 to 29, 31 to 33 and 35 are absent (Info I9, for CM01).
- domain-map.json: Part 6 "Move Taxonomy" and Part 42 "Manuals and Weapon Style" entries exist; Part 42's sub_domains stop at the Area 15 amendments (F04).

## Cross-Part citation verification (how many of how many)

- Part 6: about 108 of about 114 distinct cross-Part locators verified by Grep or targeted read (Parts 2, 3, 4, 5, 7, 8, 11, 12, 14, 16, 17, 18, 19, 24, 25, 26, 27, 28, 29, 30, 35, 37, 38, 40, 42, 45). Every numbered Rule or Law cited was verified. The six not individually verified are Part-level mentions with no locator (Parts 10, 13 Firmament Lock zone, 22, 23, 31, 32). One wrong internal pointer found (F09); no wrong external locator found.
- Part 42: about 105 of about 110 cross-Part locators verified (Parts 3, 4, 6, 7, 12, 14, 17 to 19, 22, 23, 25, 28, 29, 30, 33, 37, 38, 40, 41, 45), plus 16 ledger paths, 10 commands, 3 scripts and 7 guardrail paths. One wrong locator found (F12).

## Findings

### SK08-F01 — Major — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` lines 565 to 577 (Area 3.7 Support Functions ends at 3.7.3 Sense).
- Evidence (the citing text): Part 42 line 1407, Amendment 11, "applied 2026-10-16 with Area 16": "after 3.7.3 Sense, add 3.7.4 — Revive: brings a person at the edge of death back within a short window".
- What is wrong: Part 42 Amendment 11 says the Revive (3.7.4) and Cleanse (3.7.5) functions were applied to Part 6 Area 3.7, and Part 42 Rule 42.16.5.1 builds on them ("Part 6 Area 3.7, new 3.7.4 and 3.7.5", line 1492). Part 6 Area 3.7 holds only 3.7.1 Heal, 3.7.2 Empower and 3.7.3 Sense (Grep for Revive, Cleanse, 3.7.4, 3.7.5 in the Part 6 skill: no match). The function taxonomy belongs to Part 6, so Part 42 and the Manual Ledger cultivation axis use two functions (Support:Revive, Support:Cleanse) that their owning Part does not define.
- Also at: manual-and-weapon-style-law/SKILL.md:1407 and :1492; cultivation-battle-plausibility-law/SKILL.md:377 ("support functions (Revive, Cleanse)"); canon-manifest/dependency-graph.json:2203 ("Revive and Cleanse (Area 3.7) are the healer's moves").
- Severity note: a broken reference with three Parts and the graph pointing at text that does not exist.

### SK08-F02 — Major — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 731.
- Evidence: "The whole registry therefore holds 4,442 generic manuals" (line 731); "the Gale stock of them is an open item for the author" (line 754); "Q2. Keep the full Gale stock for the six Firearms types, or reduce it" (line 1431); check C-3 reads "ELI 2 x `elite_n`" (line 977).
- What is wrong: the Manual Ledger design record records the author's ruling and the tool applies it, but Part 42 does not. `ledger-manuals/_index.md` line 22: "Gale firearms reduced (author, 2026-10-05 ... ) For the six firearm types PST MUS RIF SHG CAN GRN: Gale has Common Basic and Common Intermediate manuals only." `tools/manual_ledger_query.py` lines 207 and 657-661 apply "Gale firearms exception (ledger-manuals ruling 10)" (one kingdom's Advanced, Elite and Signature stock, not two). Arithmetic check: 4,442 − 98 (Gale-only Advanced, Elite and Signature rows of four Standard and two Niche firearm types: 4 x 17 + 2 x 15) + 4 Brackenhold extras (`ledger-manuals/_index.md` line 24) + 10 personal manuals (Rule 42.11.3.1: Varys 1, Aeries 1, Hercules 4, Bison 4) = 4,358, exactly the validator figure "generic+personal manuals: 4358". Part 42's counts (Rules 42.9.3.3, 42.10.10.5), check C-3 (line 977), Rule 42.9.4.5 and open question Q2 therefore describe a stock the ledger does not hold, and C-3 as written cannot be followed by the tool that enforces it. A reader who follows Part 42 would regenerate 98 manuals the author removed.
- Also at: Part 42 Area 15.3 still lists Q1 (folder name), Q4 (ladders), Q9 (`found/`), Q10 (22nd folder) and Q12 (personal stems) as open; `ledger-manuals/_index.md` line 23 records them approved ("The skill folder keeps the name manual-and-weapon-style-law. The requirement ladders in Part 42 Area 6 are approved as drafted.").
- Severity note: between Critical (rule and enforcing tool disagree) and Major; the tool and ledger agree with the author's record, the skill is the stale side, so Major.

### SK08-F03 — Major — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 1193 (Rule 42.12.2.3(g)).
- Evidence: "The one name written in prose that does not meet this law is ***Open Guard Reading Cut*** (`PER-VRS-01-01` ... written in Chapter 001, which is frozen)".
- What is wrong: the story is unwritten (clean slate, 2026-12-11), so no name is written in Chapter 001. The ledger no longer carries the name: `ledger-manuals/_index.md` line 26 "by the author's decision of 2026-12-11 the move `PER-VRS-01-01` carries the name `Lustrous Foible` ... at the author's order its former name is not kept in any notes cell"; `personal/vrs-moves.csv` line 2 and `ledger-named-moves/_index.md` lines 29 and 83 carry `Lustrous Foible`. Gate 1 Check #17(b) reads this clause, so a checker is told to treat a name that no longer exists as the grandfathered exception. The rule also keeps the old name in a skill, against the author's order.
- Also at (other groups, same root cause): agents/area-maker.md:279, agents/continuity-checker.md:300, guardrails/quality/guardrail-entity-naming-law.md:173.

### SK08-F04 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 1510 (also 1534).
- Evidence: "Appendix A — Cross-References (Shared Across All 15 Areas)"; the skill has 16 Areas (Area 16, "The Cultivation Axis (Canon Amendment 2026-10-16)").
- What is wrong: Area 16 was added without updating the Part's summaries. Not updated: Overview "How the Areas run" (line 23, ends at Area 15); Domain header (line 10); frontmatter description (line 3); Rule 42.1.2.1 "What Part 42 Owns" (line 51, lists Areas 1 to 13 and no cultivation axis); Appendix A table (cites Part 6 §Areas 2 to 7, 9 and 10 but not Area 12, and Part 4 §Area 1 only, while Area 16 uses Part 6 Area 12 and Part 4 Areas 2 and 3); Appendix titles; the founding definition (Rules 42.1.1.1, 42.1.1.4, 42.8.1.3: "every manual has one `weapon_id`", while Rule 42.16.1.1 says a cultivation manual "teaches one discipline, not one weapon type"). Outside the skill: skill-index.json:13410 `"area_count": 15` and no Area 16 row or edges; domain-map.json:252 sub_domains omit the cultivation axis.
- Severity note: between Minor and Major. Area 16 states its own scope, and the Part is read whole as one file, so the Area is still found; the manifest is the Area-level router, so the author may weigh the manifest part as Major.

### SK08-F05 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 381.
- Evidence: "Fusion moves have a hard ceiling well below every other type." against line 415: "The ceiling sits below the Fusion Move ceiling (Part 7 Rule 11.2.1)" (Catastrophic maximum 40%) and Mythic maximum 20% (line 435).
- What is wrong: Fusion's maximum is 50% (Part 7 Rule 11.2.1), above the Catastrophic (40%) and Mythic (20%) maxima, so "well below every other type" is false and contradicts Type 7 inside the same Part. The numbers themselves do not conflict.

### SK08-F06 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 238.
- Evidence: "Between these are five mastery grades:" followed by a table of six grades (Novice, Practiced, Adept, Proficient, Expert, Master).
- What is wrong: a number given two ways; Part 42 Rule 42.8.2.3 (line 674) lists the same six. The description (line 3) says "Novice through Master".

### SK08-F07 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 642 (Rule 4.2.1).
- Evidence: "A Xiantian Demigod who just entered the realm has Standard access to Basic, Intermediate, and Advanced — but Elite, Signature, and above are still individual achievement targets".
- What is wrong: Table 4.1 (lines 632-634) gives Xiantian Demigod to Void God Standard for Advanced, Elite and Signature, and Part 3 Area 16.2 says "Basic through Elite". The example states a within-group gradient that the table and Part 42's matrix (which treats the whole group alike) do not encode, so an agent cannot tell whether Elite is Usable at Demigod Level 1 Low. Part 42 Rule 42.3.1.4 resolves it as mastery, not access.

### SK08-F08 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 249 (and 724).
- Evidence: "At Catastrophic, Expert and Master coincide; at Mythic, the grades from Adept up coincide; mastery then shows in speed and cost (Rule 5.4.3)." against Rule 5.4.3 (line 724): "Mastery does not reduce Catastrophic or Mythic costs significantly".
- What is wrong: the cited rule says the opposite for the two types the sentence is about, so an agent cannot tell what a Master Mythic move gains over an Adept one.

### SK08-F09 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 1212 (and 1176).
- Evidence: "*Narrative implication (captured in Area 12.3.6 narration rules):*"; and line 1176 "in six sub-rules".
- What is wrong: Area 12.3.6 is "Collision and Interaction with S-1 Cultivation-Energy Moves"; the S-3 narration standards are N6-12 to N6-14 in Area 12.9. Area 12.3 now holds seven sub-rules (12.3.1 to 12.3.7), not six.

### SK08-F10 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` line 11 (and the table at lines 1368-1393).
- Evidence: "Governing Canon Parts Cross-Reference: Parts 2, 3, 4, 5, 7, 8, 10, 11, 12, 13, 14, 16, 17, 18, 19, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 36, 37, 38, 40".
- What is wrong: the header and the Cross-Part Dependencies table omit Parts 42 and 45, which the body cites (lines 235, 622, 767, 769, 799, 803, 806, 812, 829, 944) and which amend Part 6 (Part 42) or point at Area 2.1 (Part 45); the table has no row for Part 40 although Rule 12.3.7 and Rule 6.5.2 cite it. The manifest graph does hold 6 to 42, 42 to 6 and 45 to 6, so only the skill's own lists lag. Part 42's header (line 11) likewise omits Part 45, cited at Rule 42.11.6.4 (line 1149).

### SK08-F11 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 361 (Rule 42.5.3.1).
- Evidence: "A Signature manual with a `min_realm` of Warrior holds Elite and Signature moves that its early students cannot yet use (Latent, Area 3)".
- What is wrong: a Warrior is access group AG2, where the matrix (line 203) gives Signature "P", which Rule 42.3.3.1 reads as Usable. The moves a Warrior-admitted student cannot yet use are the Advanced and Elite ones (Rule 42.10.2.6(h), line 820, says exactly that for Brackenhold).

### SK08-F12 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 1486 (Rule 42.16.4.3).
- Evidence: "except one Early Awakening Basic manual per soul type at Monarch (Part 4 Area 2.4)".
- What is wrong: Part 4 Area 2.4 is "Soul Talent System"; Early Awakening is under Area 2.5 "Soul Ladder Extension Rules" (Part 4 lines 689-694), which Part 42 itself cites correctly at Rule 42.3.3.3 and in the manifest edge.

### SK08-F13 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` lines 1008 and 1010 (Rules 42.10.9.1, 42.10.9.2).
- Evidence: "`validate` | runs checks C-1 to C-22"; "This Part recommends a sixth read-only command, `name TEXT`".
- What is wrong: the tool's own output says "checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison" (tool line 1327), runs C-23 to C-31 as well, and its command set is manual, moves, kit, usable, validate, `find-name TEXT`, stats and `affinity CODE`. The skill lists five commands, still treats the name lookup as an unapproved recommendation under a different name (`name TEXT`, open question Q6), and does not mention `stats` or `find-name`. Rule 42.16.7.1 (line 1504) adds `--axis` and `affinity CODE` but not the others.

### SK08-F14 — Minor — category 1 — STRUCTURAL: yes
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md` line 293 (Rule 42.4.1.1) and line 1228 (Rule 42.12.5.1 step 2).
- Evidence: "an institutional manual (a manual of origin Common, Azorion or Gale)"; "register <Common, Azorion or Gale>".
- What is wrong: the Canon Amendment of 2026-10-08 added the origin Brackenhold with institutional stock (kingdom rows, a Signature manual, neutral register: Rules 42.10.2.6 and 42.12.3.1) and did not update these two lists. A Brackenhold Signature manual is neither a School Move source by the letter of 42.4.1.1 nor a personal Signature; the Naming Checks cell has no value for its register. Part 6 Rule 9.1.1 says only "institutional manual", so Part 6 is unaffected.

## Information (no deduction)

- I1 — Part 6 numbering: narration labels start at N6-12 (lines 1235, 1304-1312) with no N6-1 to N6-11 anywhere in the repo; lone rule labels "Rule 1.4.5" (line 137) and "Rule 1.5.6" (line 162) have no preceding Rules 1.4.1 to 1.4.4 or 1.5.1 to 1.5.5.
- I2 — Part 6 line 1016: "never an Audit Pass 1 FAIL"; "Audit Pass 1 of 2" is the older name for Gate 1, still used in Parts 28 and 29 (Part 28 line 995), so it is a legacy synonym, not an error.
- I3 — Part 42 Rule 42.9.4.2 (line 737): "the first nine families" does not match the registry order of Rule 42.9.2.1 (the nine listed are not the first nine), and Javelin (Polearms) is given a Part 33 class by Rule 42.9.4.3 while 42.9.4.2 says the Polearms family has none; 42.9.4.3 reads as the specific rule.
- I4 — Part 42 Rule 42.2.2.3 (line 126) calls "the sword-family Signature manuals of the heroes" personal manuals; Rule 42.11.3.1 files them as institutional Azorion manuals. The move range (10 to 12) is the same either way.
- I5 — Part 42 Rule 42.11.6.3 (lines 1135-1147): AG4 is given QI-HIGH, which comes from the Rare Elite cell, while the rule text counts Rare cells only for groups that have nothing but Rare cells.
- I6 — Manifest `line_count` lag (Part 6 Areas 4, 6, 7, 9; Part 42 Areas 5, 7, 10, 12, 15) and Part 6 Area 1 edges to Part 5 stop at Area 10 where the skill's table says "Areas 1 to 16" and Part 5 has 16 Areas.
- I7 — Part 42 Amendment 9(d) (line 1403) and Area 15.2 (line 1411) quote the counts of the day they were written ("Parts 2 to 33 and 35 to 42", "forty skills"); they are a record of what was required, not live counts.
- I8 — Part 42 line 1474 "about 28,200 moves" for the cultivation axis; the validator reports 26,785 (the manual count 2,837 agrees).
- I9 — dependency-graph.json carries no edge from Parts 4, 7, 11, 12, 14, 17, 18, 19, 24 to 29, 31 to 33, 35 to Part 6, although Part 6's own table declares them (for CM01).

## FOR ANOTHER INSTANCE

- agents/area-maker.md:279, agents/continuity-checker.md:300 and guardrails/quality/guardrail-entity-naming-law.md:173 still name `Open Guard Reading Cut` as the grandfathered move (see F03; ledger now `Lustrous Foible`).
- story-memory/ledger-manuals/_index.md:28 says the cultivation axis is "not generated yet (design only)"; the validator reports 1,044 cultivation files and 2,837 manuals.
- guardrails/authority/guardrail-consolidated-skill-reading.md:13 calls the Part 42 folder-name exception "open for the author" while ledger-manuals/_index.md:23 records the author kept the name; the same guardrail's heading "There is no layer beneath the 39" (line 65) and "39 files" (line 67) disagree with its "43" (line 12); guardrails/_index.md:95 says "42 in total" and line 86 says 43 skills.
- guardrails/_index.md Manuals bullet says a manual holds moves "for exactly one weapon type", which Part 42 Area 16 no longer says of cultivation manuals.
- Skills still carrying the stale Authority Tier sentence "Parts 2–27, 30–33, 35, 37–38 ...": character-side-character-law:9, character-what-is-a-character-law:9, ledger-schema-law:22, narration-novel-macro-story-law:9, synergy-cultivation-technology-law:9, technology-growth-law:9, technology-scale-law:9 (Part 42 Area 15.2 left them to the amendment pass).

## Counts

- Critical 0 · Major 3 (F01, F02, F03) · Minor 11 (F04 to F14) · Info 9 (I1 to I9)
- Files read in full 2 of 2. Not read: none.
