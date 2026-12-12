# /run-canon-audit 2026-12-12: instance SK07 log

- **Instance:** SK07
- **Lane:** CCIA and ALCA rule-facing (protocol section A, skill instances)
- **Category:** 1 (Skills)
- **Date:** 2026-12-12
- **Mode:** read-only; this is the only file written
- **File group (SKILL.md under `E:\Code\saga-repo\.claude\skills\`, with manifest rows in `canon-manifest/skill-index.json`):**
  - `cultivation-combat-and-fight-law` (Part 5), manifest rows 456 to 639
  - `cultivation-fusion-law` (Part 7), manifest rows 796 to 965
  - `cultivation-battle-plausibility-law` (Part 44), manifest rows 14000 to 14217
  - `cultivation-situational-combat-law` (Part 45), manifest rows 14218 to 14426
- **Special brief:** Parts 44 (2026-10-17) and 45 (2026-10-19) are recent amendments beside Part 5; check that Part 5 carries no rule they removed or changed (a scene order for moves, a gap rule) and that the three agree on bands, offsets and checks.
- **Guardrails read first:** `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`

## Status (updated after the coordinator's reminder)

READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-combat-and-fight-law\SKILL.md (1286 lines)
READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-fusion-law\SKILL.md (1004 lines)
READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-battle-plausibility-law\SKILL.md (415 lines)
READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-situational-combat-law\SKILL.md (429 lines)
NOT READ: none. Manifest rows read in full: skill-index.json 456-639, 796-965, 14000-14217, 14218-14426.
Guardrails read: _index.md, canon-scorecard, ccia, alca, consolidated-skill-reading, domain-ownership, prohibited-creative-acts; also (cross-reference only) guardrail-battle-plausibility.md and guardrail-situational-combat-selection.md.
AL-6: Grep of all four files and the manifest for the ten forbidden realm terms and "Nascent": 0 hits.
AL-9: skill_id, part, title, output_path, area_count and all 53 Area numbers, titles and anchors (16 + 14 + 11 + 12) agree with the skills; every `related` edge (Part 5: Part 2 Areas 1-10; Part 7: Part 3 Areas 1-10; Part 44: 21 edges; Part 45: 15 edges) names a skill and an Area that exist (checked against area_count of each target). frontmatter `name` equals folder for all four.

## Findings (verified; one root cause per finding)

### SK07-F01 | Major | cat 1 | STRUCTURAL: yes
Part 44 and the manifest cite Part 6 Area 3.7 "Revive and Cleanse"; Part 6 has no such text.
- `.claude/skills/cultivation-battle-plausibility-law/SKILL.md:377` "Canon-Part 6, 42 | Part 44 reads | Moves, support functions (Revive, Cleanse)."
- also at `.claude/canon-manifest/skill-index.json:14163` "Part 6 Area 3.7: Revive and Cleanse" (Part 44 Area 7 edge) and `.claude/canon-manifest/dependency-graph.json:2203` "Revive and Cleanse (Area 3.7) are the healer's moves".
- Other side: `.claude/skills/cultivation-move-taxonomy-law/SKILL.md:565-576` Area 3.7 holds only 3.7.1 Heal, 3.7.2 Empower, 3.7.3 Sense; Grep of that file for `Revive|Cleanse|3.7.4|3.7.5` = no match. `.claude/skills/manual-and-weapon-style-law/SKILL.md:1407` "Amendment 11 ... Part 6 Area 3.7: Revive and Cleanse ... applied 2026-10-16" and Rule 42.16.5.1 "(Part 6 Area 3.7, new 3.7.4 and 3.7.5)".
- Root cause: an amendment recorded as applied was never written into Part 6. The Part 6 skill is read by another instance; passed on below.

### SK07-F02 | Major | cat 3 (found by the AL-9 Grep of the manifest for my Parts) | STRUCTURAL: yes
`domain-map.json` describes Part 5 and Part 7 in terms the skills do not carry, and gives "weapon discharge rules" to two Parts.
- `.claude/canon-manifest/domain-map.json:36` Part 5 "All forms of combat resolution, weapon discharge rules, psych-state modifiers, rank authority"; `domain-map.json:204` Part 33 "Weapon classification, WS Class, weapon discharge rules, weapon Ledger" (two rows own one subject; `guardrail-domain-ownership.md` says exactly one Part owns each).
- Part 5's skill governs force legitimacy, escalation tiers, engagement, intensity, third-party, battlefield, chaos, leader death, termination, civil war, retreat (skill line 10) and says it does not define technology combat output (line 45, Part 8); Grep of Part 5 for `PIS|psych` finds one unrelated word at line 1125. Psych-state modifiers belong to Part 26 and weapon discharge to Part 33 Rule 33.11.1.
- `domain-map.json:48` Part 7 "Cultivation-Technology fusion mechanics, hybrid techniques" names one of Part 7's five fusion domains (skill lines 29-39: Affinity, Path, Relic Integration, Technology-Relic, Cultivation-Technology).
- also at `dependency-graph.json:59-84`: Part 5 HARD edges to Part 14 ("Weapon ranges in combat use Part 14 CMS units"), Part 16 ("Combat command authority requires Part 16 character classification"), Part 26 ("Pre-combat psych state modifiers sourced from Part 26 PIS-state") and Part 33; the Part 5 skill cites no Part 16 or Part 33 and cites Part 14 and Part 26 only for other points.
- Severity Major (not Minor) because `guardrail-domain-ownership.md` tells every agent to route by this file. The Part 44 and Part 45 rows (domain-map lines 260-271) agree with their skills. CM01 reads this file in full and may report the same row: one root cause.

### SK07-F03 | Minor | cat 1 | STRUCTURAL: yes
Part 44's required Engagement Ledger format cannot record the sixth offset.
- `.claude/skills/cultivation-battle-plausibility-law/SKILL.md:210` "Offset used (a to e, or none)".
- Against it: Area 3.2 names six offsets (a) to (f) (lines 119-147); line 159 Rule 44.3.4.2(e) says a limit break "is planned in the Engagement Ledger (fighter, tier, planned cost)"; line 311 "(f, Rule 44.3.4)"; `guardrail-battle-plausibility.md:18` lists (a) to (f). No column and no closing line of Rule 44.5.2.4 holds a limit-break tier or cost. Only Part 44 carries the "a to e" wording (Grep of all skills and guardrails).

### SK07-F04 | Minor | cat 1 | STRUCTURAL: yes
Part 45 carries stale internal pointers.
- `.claude/skills/cultivation-situational-combat-law/SKILL.md:22` "runs the Move Selection Test (Area 10)": the Test is Rule 45.11.3.1 in Area 11 (the Overview's own line 24 and the Area 11 heading say Area 11).
- also at line 275 (Rule 45.11.1.1) "the move-name spam of Rule 45.11.4.2": move-name spam is Rule 45.11.5.2; 45.11.4.2 is "Viable Is Wide" (line 328).

### SK07-F05 | Minor | cat 1 | STRUCTURAL: yes
Part 5 says the passive aura cannot be suppressed from Grade 8; Part 3 says suppression works at any Grade and only the environmental signature remains.
- `.claude/skills/cultivation-combat-and-fight-law/SKILL.md:751` "From Grade 8 the passive aura and environmental responses occur non-voluntarily and cannot be suppressed"; also at line 472 "the unsuppressible passive aura and environmental response of a high-Grade cultivator".
- `.claude/skills/cultivation-power-and-lifespan-law/SKILL.md:966` Rule 3.4.3 "Suppression hides the aura and the pressure other people feel, down to any Grade ... From Grade 8 the environmental signature (Rule 3.4.4) still shows".
- Minor: the point of Part 5's sentence (passive effects do not count toward the tier) holds either way.

### SK07-F06 | Minor | cat 1 | STRUCTURAL: yes
Part 5 states the aura-release declaration twice with different scope.
- `.claude/skills/cultivation-combat-and-fight-law/SKILL.md:163` (Area 4.4) "Releasing one's full aura signature directed at a specific target is universally recognized in cultivation society as a combat declaration."
- line 420 (EC-3) "At Grade 6 and above, aura release of this type is universally recognized as engagement declaration. Below Grade 6, context determines".

### SK07-F07 | Minor | cat 1 | STRUCTURAL: yes
Part 5 gives the E5 and E6 power ceiling two ways.
- `.claude/skills/cultivation-combat-and-fight-law/SKILL.md:291` (E5) "Power Expression Ceiling: Any within the Phase ceiling"; line 307 (E6) "no artificial intensity ceiling other than Phase constraints".
- line 489 (Area 7.2, E5) "No deliberate planetary-scale attacks without E6 reclassification" and the footprint table lines 499-507 (E5 "A region", E6 "A continent"). Area 2 makes Area 7 the owner of intensity ceilings, so the 5.2 fields restate it more loosely.

### SK07-F08 | Minor | cat 1 | STRUCTURAL: yes (author decision)
The "from Chapter 006" scope of Check #24 now exempts newly written chapters.
- `.claude/skills/cultivation-situational-combat-law/SKILL.md:385` Rule 45.12.4.1 "applies to future writing only, starting with Chapter 006 ... Chapters 001 to 005 are left as written: Check #24 is not run on them".
- also at line 12 (header "Applies to future writing only, starting with Chapter 006"); mirrored in `guardrails/_index.md:85`, `guardrail-situational-combat-selection.md:25` and `:46`. (Rule 45.9.1.4 at line 229, "fight bare-handed from Chapter 006", is a plot fact and agrees with `narration-novel-macro-story-law/SKILL.md:452`; it is not part of this finding.)
- The 2026-10-19 ruling protected written text. /clean-slate removed Chapters 001 to 005, so read literally the carve-out now exempts the rewritten Chapters 001 to 005 from Check #24. Minor, not Major, because it is an explicit author ruling that no later ruling contradicts; whether /clean-slate lifts it is the author's call.
- Related provenance (Info): Part 44 line 18 "Chapter 3 showed the gap", line 345 Rule 44.9.4.1 "Chapters 1 and 2 hold no fight and are not touched", line 351 "In the Chapter 3 plan" describe a draft and plan that no longer exist; the worked example still teaches.

### SK07-F09 | Minor | cat 1 | STRUCTURAL: yes
Part 7 states the Named Move form as "bold"; the canon form is bold-italic.
- `.claude/skills/cultivation-fusion-law/SKILL.md:821` "The Named Move in bold per Part 2 and Part 6 standards".
- `.claude/skills/cultivation-move-taxonomy-law/SKILL.md:1020` "all Named Moves are rendered in ***bold-italic*** in prose"; `manual-and-weapon-style-law` Rule 42.13.1.1 and Part 45 Rule 45.11.5.8 say the same. Part 7's own model passages (lines 851 and 855) use bold-italic.

### SK07-F10 | Minor | cat 1 | STRUCTURAL: yes
The Fusion Move base rates are called "Part 6's" in Part 7 and "only in Part 7" in Part 6.
- `.claude/skills/cultivation-fusion-law/SKILL.md:749` "The baseline in Part 6 (20% base, 50% max) assumes a cultivator attempting fusion from coexistence"; also line 165 "the Type 6 parameters of Part 6, Area 2.2 are the baseline that Rule 11.2.1 raises" and the table row at line 753.
- `.claude/skills/cultivation-move-taxonomy-law/SKILL.md:379-381` "Base Success Rate: See Part 7 Rule 11.2.1" and "stated only in Part 7 Rule 11.2.1". The figures exist once (Part 7 table), so nothing is lost, but each Part sends the reader to the other.

### SK07-F11 | Minor | cat 1 | STRUCTURAL: yes
Part 45 cites Part 44 Area 3 for a list Part 44 Area 3 does not hold.
- `.claude/skills/cultivation-situational-combat-law/SKILL.md:167` "Lawful offsets of size are skill, position and a move built for it (Part 44 Area 3)".
- Part 44 Area 3.2 names six offsets (numbers and formation; ground, preparation, ambush, surprise and shielding; technology and weapons; exhaustion and cost; registered gifted fighters; limit break); skill is a modifying factor of Part 3 Area 7.2 (Part 3 line 1353).

### SK07-F12 | Info | cat 3
Manifest `line_count` is stale for Part 5 and Part 44: Part 5 Area 5 (manifest 194, file 196), Area 16 (46, 49); Part 44 Area 2 (27, 38), Area 5 (35, 58), Area 11 (26, 48), total 327 against 388. Parts 7 and 45 match. Not in the AL-9 compare list and nothing reads it.

### SK07-F13 | Info | cat 1
Header and description lists differ from the bodies. Part 5 header "Governing Canon Parts Cross-Reference" (line 11) omits Parts 44 and 45 (cited at lines 208, 610, 1279, 1280); its description (line 3) and Domain line (line 10) do not name Areas 7.7 Combined Force and 7.8 Limit Break. Part 7 header (line 11) lists Parts 14, 15 and 20, which the body never cites (Grep "Part 14|Part 15|Part 20" = 0) and Area 14 has no row for. Part 44 header (line 11) omits Parts 4, 18, 26, 30, 32 and 42, which its Area 11 table lists. Part 45 header (line 11) omits Part 28 (Area 12.6 "Canon-Part 29, 28").

### SK07-F14 | Info | cat 1
Part 7 `SKILL.md:935` "[RUN CANON AUDIT] (C-10) manually invokes the FCIA": C-10 `/run-canon-audit` now runs CCIA, FCIA, ALCA and the harness lanes (`guardrail-canon-scorecard.md:8`). The command codes C-10 and C-17 in Area 14 match `guardrail-command-law.md:142` and `:147`.

### SK07-F15 | Info | cat 1
Part 7 names the severe failure three ways: `SKILL.md:184` and `:231` "Fusion Collapse (Area 8.4)", Area 8.3 "Category III Architectural Collapse" and "Category IV Fusion Collapse Catastrophe". Area 2.8's "Fusion Collapse ... Full architectural failure" borrows Category III's word; Area 8.4 settles it as Category IV.

### SK07-F16 | Info | cat 1
Part 5 `SKILL.md:1152` (Area 14.4, item 4) "more than 3 minor steps below oneself" against the 3-Level Rule that closes at exactly 3 (Part 3 line 1359) and Part 44 Shut "3 or more" (line 94). They answer different questions (cultural limit on pursuit against closing a fair contest), so there is no conflict; the boundary is one step apart.

### SK07-F17 | Info | cat 1/3
Titles: Part 44 H1 "Cultivation Battle Plausibility Law" against manifest title "Battle Plausibility Law"; Part 45 H1 "Cultivation Situational Combat Law" (folder `cultivation-situational-combat-law`) against manifest, domain-map, guardrails index and body "Situational Combat Mechanics Law". Part 5's manifest title keeps the group word ("Cultivation Combat and Fight Law") while Part 7's does not.

## Brief check: Parts 44 and 45 against Part 5 (what was removed or changed)

- Scene order for moves: Part 5 states none. Grep of Part 5 for Basic, Intermediate, Advanced, Elite, link code, ladder, sequence, move order: the only hit is the tier table at lines 509-518 ("Move Types at full output, by tier"), which is an intensity-ceiling eligibility list, not an order. `cultivation-move-taxonomy-law` line 1375 confirms that reading ("Part 5 Area 7.2 lists the lowest tier at which each Move Type is used at full output"). Part 5 Appendix A (line 1280) carries the SOFT row Part 45 records as amendment 1; `eligibility-rules.md` E3 (line 25) and Part 42 Rule 42.11.6.4 carry the removal Part 45 records as amendment 3; Part 6 Area 2.1 carries the pointer sentence (amendment 2).
- Part 45's Move Selection Test has no question for the tier ceiling of Part 5 Area 7.2; P45-8 keeps every Part 5 rule standing, so no conflict, but a reader of Part 45 alone would not meet the tier table.
- Gap rule: Part 5 states none of its own. Its pointer sentence (line 208) and Rule 7.8.7 point to Part 44 and say Part 5 is unchanged; Part 3 Area 7.2 (line 1364) carries the matching pointer. The one gap figure in Part 5 is Area 14.4 item 4 (F16).
- Bands: Part 44 Open 0-2, Shut 3 or more, Barred across a Major Realm agree with Part 3 Area 7.1 Step 3 (line 1340, "below a 3-level gap, skill and other factors can legitimately decide") and Area 7.2 (line 1359, gap of exactly 3 closed to skill and environment), the guardrail, the manifest edge and domain-map row. Part 7 Rules 7.4.1 and 7.4.2 (3 minor steps inviolable; "1 or 2 minor steps" bridged more readily) agree with the Open and Shut bands; Part 44's cross-Part table has no row for Part 7 (Info).
- Offsets: six offsets (a) to (f) agree across Part 44 Area 3, the guardrail and the domain-map; exceptions are F03 (ledger column) and F11 (Part 45 wording). Limit break: Part 3 Area 7.5 (caps 10 and 20; Tier 2 up to 6 for an ordinary person) agrees with Part 44 Rule 44.3.4.1, the Part 44 example (burst of 6 steps, Tier 2) and Part 5 Rules 7.8.1 to 7.8.7.
- Checks: Check #23 elements (23-1 to 23-5 and 23-7 block, 23-6 reports) agree between Part 44 Rule 44.9.2.2, the guardrail and the domain-map; Check #24 elements (24-1 to 24-7 block, 24-8 reports) agree between Part 45 Rule 45.12.2.2, the guardrail and the domain-map. Part 44 Area 10 arithmetic was recomputed: 28, 1, 9, 16 (Senior 8 Low is position 28 in the realm below Warrior, Warrior 3 Low is 36 + 8 = 44), 25, 22 and 3 all reconcile.

## Dropped candidates (checked and found sound)

cand-1 (Part 5 Area 7.6 E7 "Governed by Part 28"): Part 28 puts E7 deployment on its Tier 2 list (Part 28 lines 542 and 1018). cand-6 ("Rule 12.6" label): trivial. cand-8 (Part 7 cites Part 3 Rule 1.7.2 and Rule 1.7.3): both exist and answer different points (1.7.2 the exceptions, 1.7.3 the Phase 1 ceiling). cand-10 (Part 6 Area 2.2 against Area 10.4 for the four failure modes): Area 2.2 defines them and Area 10.4 lists them. cand-12 (Rule 7.4.2 against Part 44): Open band, no conflict. cand-15 (Part 44 worked example): reconciles. cand-18 (Part 44 against Part 3 Area 7.2): matches. cand-21: see the brief check. cand-23 (Rule 45.9.1.4 plot sentence): agrees with `narration-novel-macro-story-law/SKILL.md:452` ("Hercules and Bison may use registered bare-handed Named Moves from Chapter 006 on (their weapons were lost at the exile)"). Part 7 Area 14 FCIA ids FC-1, FC-3, FC-10 and ALCA ids AL-6, AL-2 exist and fit (`guardrail-fcia.md:12-17`: Cultivation, Synergy, Combat; `guardrail-alca.md:23-35`).

## Relationship accuracy: how many citations were verified

Method: Grep of the cited skill for the Area heading, Rule number or ID; target text read where the claim needed it.
- Part 5: 62 distinct cross-Part Area, Rule and ID citations (Parts 2, 3, 4, 6, 7, 8, 11, 14, 22, 23, 28, 30, 31, 36, 44, 45); all 62 resolve; target text read for the Part 3 (Rules 3.4.3, 3.4.4, 20.3.1, Areas 7.1, 7.2, 7.5, 20.2), Part 4 (Areas 2.2, 2.3, 2.6, 2.7, 2.9), Part 6 (Areas 1.5, 2.1, 10.3, 10.4, Type 6), Part 7, Part 8 (Rules 8.1.2 to 8.2.2) and Part 31 claims. Bare Part references with no number (13, 24 to 27) were not counted. Contradiction found: F05 (aura).
- Part 7: about 105 cross-Part citations (Parts 2 to 6, 8 to 13, 21, 24 to 31, command codes C-10 and C-17, FCIA and ALCA ids); about 99 resolve and the rest are Grep-counted only (Part 25 CPT-1, CPT-3, CPT-6 and L-Class, Part 26 PIS-7 to PIS-9, Part 27 CSS-7 to CSS-9: ids present, text not read). Target text read for Part 3 (Areas 1.6, 6.3, 7.2, 8.3, 11, 17.3, 17.4, 21.6, Rules 1.7.2, 1.7.3), Part 4 (Areas 1.6, 2.2, 2.6), Part 6 (Areas 1.5, 2.2, 10.2 to 10.4), Part 8 (Areas 6.2, 6.3), Part 12 (Rules 13.3.1, 13.3.2, Area 13.2, Category H, Soul Rung 4). Findings: F09, F10, F14, F15. Both Area 12.6 model passages recounted: 114 and 96 words as stated.
- Part 44: 37 distinct citations (Parts 3, 4, 5, 6, 16, 29, 37, 38, 40); 36 resolve; the exception is F01 (Part 6 Area 3.7 Revive and Cleanse). Part 3 pointers (line 1364), Part 4 Area 1.2 (line 60) and Part 6 Area 1.3 (line 113) exist as Part 44 Area 11 says.
- Part 45: 35 distinct citations (Parts 3, 5, 6, 28, 29, 38, 40, 42, 44 and `eligibility-rules.md` E3); all resolve; one says less than claimed (F11); two internal pointers are stale (F04).

## For another instance

- `guardrails/quality/guardrail-battle-plausibility.md:27` "Gate 1 runs **23 checks**" is stale (24 since Part 45); `guardrail-situational-combat-selection.md:29` says 24. (CG01)
- `canon-manifest/skill-index.json`: `canon_version` appears only on the Part 39 to Part 45 rows (lines 6884, 12468, 12929, 13411, 13998, 14216, 14425). (CM01)
- Part 6 `cultivation-move-taxonomy-law/SKILL.md` Area 3.7 lacks 3.7.4 Revive and 3.7.5 Cleanse that Part 42 Amendment 11 records as applied (F01). (the SK instance holding Part 6)
- `domain-map.json:36` and `:204` both claim "weapon discharge rules" (F02). (CM01)

## Counts and close

COUNTS: Critical 0 · Major 2 (F01, F02) · Minor 9 (F03 to F11) · Info 6 (F12 to F17). F02 and F12 are category 3 (manifest) items found by the AL-9 Grep of my Parts; the rest are category 1.
FILES: read in full 4 of 4. NOT READ: none.
All quoted lines were re-opened by Grep against the files after the findings were written; line numbers confirmed.
No file other than this log was written. No agent-memory note written. No SendMessage sent.

## Files

### Part 5 `cultivation-combat-and-fight-law` (read first)

READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-combat-and-fight-law\SKILL.md (1286 lines)

Manifest rows 456 to 639 compared: skill_id, part 5, title, output_path, area_count 16 and the 16 Area numbers, titles and anchors all agree with the 16 `## Area N` headings. `line_count` of Area 5 (manifest 194, file 196) and Area 16 (manifest 46, file 49) differ; every other Area matches.

Candidate findings noted on first read (each is verified or dropped in the verification section below, before the final report):
- cand-1: Area 7.6 soul table E7 row says "Governed by Part 28" (Part 28 is Novel Creative Flexibility Law).
- cand-2: Area 4.4 aura-release declaration "universally recognized" vs Area 6.2 EC-3 "At Grade 6 and above ... Below Grade 6, context determines".
- cand-3: Area 5.2 E5 and E6 "Power Expression Ceiling: Any within the Phase ceiling" vs Area 7.2 E5 "Regional-scale ... No deliberate planetary-scale attacks" and the footprint table (E5 a region, E6 a continent).
- cand-4: header "Governing Canon Parts Cross-Reference" omits Parts 44 and 45 though Area 5.1, Area 7.8 and Appendix A cite them.
- cand-5: Area 9.2 Grade-to-realm table and the Part 3 / Part 14 / Part 11 / Part 22 / Part 23 / Part 4 / Part 36 / Part 28 cross-citations still to be verified by Grep.
- cand-6: Rule 16.3.4 cites "Rule 12.6" for what is a section heading (12.6).

### Part 7 `cultivation-fusion-law` (read second)

READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-fusion-law\SKILL.md (1004 lines)

Manifest rows 796 to 965 compared: skill_id, part 7, title "Fusion Law", output_path, area_count 14 and all 14 Area numbers, titles and anchors agree with the 14 `## Area N` headings; every `line_count` matches the file (the last Area's count runs to end of file, Appendices A to C included). The one `related` group (Area 1 to `cultivation-power-and-lifespan-law` Areas 1 to 10, HARD) matches Appendix A. Both model passages of Area 12.6 were counted by hand: 114 and 96 words, as stated.

Candidate findings noted on first read (to be verified or dropped below):
- cand-7: header "Governing Canon Parts Cross-Reference" lists Parts 14, 15 and 20; Grep of the body finds no "Part 14", "Part 15" or "Part 20", and Area 14 has no row for them.
- cand-8: Area 12.6 cites "Part 3 Rule 1.7.2" for the Phase 1 exception; Appendix C Question 2 cites "Part 3 Rule 1.7.3" for the same point.
- cand-9: Area 12.3 says "The Named Move in bold"; the guardrails index and Check #12 give the Named Move form as bold-italic.
- cand-10: Area 13.2 sends "the four Fusion Move failure modes" to "Part 6, Area 2.2"; Area 11.2.2 sends the same list to "Part 6, Area 10.4".
- cand-11: Area 14 Gate-audit row says "[RUN CANON AUDIT] (C-10) manually invokes the FCIA"; C-10 now runs CCIA, FCIA, ALCA and the harness lanes.
- cand-12: Rule 7.4.2 says a Stage 5 fusion cultivator "bridges a gap of 1 or 2 minor steps more readily"; must be read against Part 44 offsets (fusion is not among the Part 44 offsets named in the guardrails index).
- cand-13: Area 2.8 / 2.5.1 "Fusion Collapse" vs Area 8.3 "Category III Architectural Collapse" and "Category IV Fusion Collapse Catastrophe" (name overlap).

### Part 44 `cultivation-battle-plausibility-law` (read third)

READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-battle-plausibility-law\SKILL.md (415 lines)

Manifest rows 14000 to 14217 compared: skill_id, part 44, title "Battle Plausibility Law" (H1 reads "Cultivation Battle Plausibility Law"), output_path, area_count 11, the 11 Area numbers, titles and anchors agree. The Part 44 row carries a `canon_version` field (also Part 45) that the Part 5 and Part 7 rows do not carry. Per-Area `line_count` is stale for most Areas (manifest Area 2: 27, file 38; Area 5: 35 vs 58; Area 11: 26 vs 48; manifest total 327, file 388).

Candidate findings noted on first read:
- cand-14: Engagement Ledger column "Offset used (a to e, or none)" (Rule 44.5.2.3) omits offset (f), the limit break; Area 3.2 names six offsets and Rule 44.3.4.2(e) requires the limit break planned in the Engagement Ledger.
- cand-15: Area 10 worked table row "A Senior at Level 8 Low against a Warrior 3 Low raider | 16 steps": by Rule 44.2.3.1 positions (Level 8 Low = 28, Warrior 3 Low = 8) the gap on one ladder would be 20; to be checked against Part 3 Area 1.6.
- cand-16: header "Governing Canon Parts Cross-Reference" omits Parts 4, 18, 26, 30, 32 and 42, which the Area 11 table lists.
- cand-17: Rule 44.9.4.1 "Chapters 1 and 2 hold no fight and are not touched", Overview "Chapter 3 showed the gap" and Area 10 "In the Chapter 3 plan" refer to a written history and plan that /clean-slate removed.
- cand-18: Area 2.4 Shut row "Part 3 closes a gap of 3 to skill and ground, and above 3 nothing lets the lower side win" and Area 3.2(b) "Part 3 Area 7.2 lets ground add up to two minor steps": to be checked against Part 3 Area 7.2 text.
- Brief check (Part 5 against Part 44): Part 5 Area 5.1 carries the pointer sentence and Appendix A row that Part 44 Area 11 amendment items 1 and 2 record; Rule 7.8.7 points to Check #23 element 23-4, which Part 44 Rule 44.9.2.2 defines. No Part 5 rule found that Part 44 removed or changed so far.

### Part 45 `cultivation-situational-combat-law` (read fourth)

READ IN FULL: E:\Code\saga-repo\.claude\skills\cultivation-situational-combat-law\SKILL.md (429 lines)

Manifest rows 14218 to 14426 compared: skill_id, part 45, title "Situational Combat Mechanics Law" (the file's H1 reads "Cultivation Situational Combat Law"; the body names the Part "Situational Combat Mechanics Law"), output_path, area_count 12, the 12 Area numbers, titles and anchors agree; every `line_count` matches the file (the last Area stops before Appendix A).

Candidate findings noted on first read:
- cand-19: Overview line 22 says "runs the Move Selection Test (Area 10)"; the Test is Rule 45.11.3.1 in Area 11 (the Overview's own line 24 says Area 11). Rule 45.11.1.1 cites "the move-name spam of Rule 45.11.4.2"; move-name spam is Rule 45.11.5.2 (45.11.4.2 is "Viable Is Wide").
- cand-20: Rule 45.12.4.1 "applies to future writing only, starting with Chapter 006 ... Chapters 001 to 005 are left as written: Check #24 is not run on them" and Rule 45.9.1.4 "fight bare-handed from Chapter 006": after /clean-slate there is no written Chapter 001 to 005 and the literal text would exempt newly written Chapters 001 to 005 from Check #24 (same carve-out in `guardrails/_index.md` line 85).
- cand-21: P45-3 / Overview "Anyone can use any move they have access to, at any point" against Part 5 Area 7.2 "Move Types at full output, by tier" (Fusion E2 and up, Catastrophic E3 and up, Mythic E5 and up); to be read against Part 6 Area 2 and Part 5 Rule 7.3 before judging.
- cand-22: header cross-reference omits Part 28, which Area 12.6 lists ("Canon-Part 29, 28").
- cand-23: Rule 45.9.1.4 states a plot fact ("The fighters of the exile, whose weapons were lost, fight bare-handed from Chapter 006") inside a rules Part; to be checked against Part 30 and the ledgers.
- Brief check (Part 5 against Part 45): Part 5 Appendix A carries the SOFT row that Part 45 amendment item 1 records; Part 5 states no ordering of moves by type in a scene (Grep below).

## Verification pass (cross-references, quoted evidence, Part 3 / Part 6 / Part 42 checks)

(entries follow as each candidate is confirmed or dropped)

