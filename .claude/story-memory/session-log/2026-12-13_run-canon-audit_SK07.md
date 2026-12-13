# /run-canon-audit 2026-12-13 (second run): instance SK07 log

- **Instance:** SK07
- **Lane:** CCIA and ALCA rule-facing (protocol section A, skill instances)
- **Category:** 1 (Skills)
- **Date:** 2026-12-13
- **Mode:** read-only; this is the only file written
- **File group (SKILL.md under `.claude\skills\`, with their rows in `canon-manifest/skill-index.json`):**
  - `cultivation-combat-and-fight-law` (Part 5)
  - `cultivation-fusion-law` (Part 7)
  - `cultivation-battle-plausibility-law` (Part 44)
  - `cultivation-situational-combat-law` (Part 45)
- **Special brief:** Parts 44 and 45 are recent amendments beside Part 5; Part 5 must carry no rule they removed or changed (scene order for moves, gap rule); the three must agree on bands, offsets and checks.
- **Guardrails read:** `_index.md`, canon-scorecard, ccia, alca, consolidated-skill-reading, domain-ownership, prohibited-creative-acts, battle-plausibility, situational-combat-selection; `guardrail-plain-language.md` lines 50-91.
- **skill-index method:** title, anchor, area_count and line_count of my four Parts checked by targeted reads (all Areas of Parts 5 and 7; all of Part 44; Part 45 all but Areas 7 line_count); `related` edges sampled. Per protocol change 3 not every edge was read; not an unread-file finding. domain-map entries for Parts 5, 7, 44, 45 confirmed; dependency-graph sampled for Parts 44 and 45.

## Results of the special brief

- Part 5 carries no order rule for moves (Grep and full read). Its Area 7.2 table of Move Types by tier is an intensity gate, not a scene order.
- Parts 44, 45 and 5 and the two guardrails agree on the 24-check count, the Check #23 and #24 scopes and severities, the scope-in-time ruling and the three bands. One mismatch on offsets: F01.
- Forbidden realm vocabulary (AL-6): no hit in any of the four files.

READ IN FULL: .claude/skills/cultivation-combat-and-fight-law/SKILL.md (1286 lines)
READ IN FULL: .claude/skills/cultivation-fusion-law/SKILL.md (1004 lines)
READ IN FULL: .claude/skills/cultivation-battle-plausibility-law/SKILL.md (415 lines)
READ IN FULL: .claude/skills/cultivation-situational-combat-law/SKILL.md (429 lines)

## Findings

### SK07-F01 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-battle-plausibility-law/SKILL.md:109` (also at line 94, the Shut row of Area 2.4; also `.claude/guardrails/quality/guardrail-battle-plausibility.md:18`).
- **Evidence:** "It does not change any fighter's level, with one exception: the registered gifted fighter (Area 4)".
- **Wrong:** offset (f), the limit break (Rule 44.3.4; Part 3 Rule 7.5.6 line 1408: the lift "is added to the cultivator's effective level before the comparison"), and a hero's advantage also raise the level compared. The exception list was not updated when offset (f) was added; the Shut row names only the gifted lift. Minor, not Major: Rule 44.3.4.2 and Part 3 are specific and govern.

### SK07-F02 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-battle-plausibility-law/SKILL.md:177`.
- **Evidence:** "For a Tier C or D person it is a note on the registry row in `ledger-character-side/_index.md`".
- **Wrong:** Tier D rows moved to `ledger-character-side/_tier-d.md` on 2026-12-12 (`_index.md` line 186). Minor, not Major: the index line redirects the writer.

### SK07-F03 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-fusion-law/SKILL.md:851` (model passage 12.6.1).
- **Evidence:** "ran together for the length of a breath."
- **Wrong:** `guardrail-plain-language.md:62` names "for the length of a breath" as a Directness fault (element 22-D). A model passage steers a writer to copy it.

### SK07-F04 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-fusion-law/SKILL.md:942` (Area 14, Part 9 row).
- **Evidence:** "Model C when Tier 7–9; Model D when Tier 11+".
- **Wrong:** Tier 10 is left out, and Part 8 Area 6.2 (`technology-scale-law/SKILL.md:946`) sets Tier 10 at "Model C–D ... early unified integration achievable", so Model D first appears at Tier 10, not 11.

### SK07-F05 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-fusion-law/SKILL.md:953` (also at 946 and 954): Area 14 rows cite content that is not at the target.
- **Evidence:** "that Part 24 Area 7.1 governs as Forced Disclosure".
- **Wrong:** (a) Part 24 Area 7.1 (`society-information-and-secrecy-law/SKILL.md:331`) classifies techniques by tier; no "Forced Disclosure" exists in Part 24. (b) Line 953 "Soul Architecture creation methods (Part 7 Area 4 ...)": the Soul Architecture crafting method is Part 12 Area 3.1 (`energy-relics-and-artifacts-law/SKILL.md:206`); Part 7 Area 4 is relic integration. (c) Line 946 says Part 21's "CA-axis Institutional Depth column" accounts for fusion cultivators; that column (`society-civilization-law/SKILL.md:109-128`) says nothing of fusion. (d) Line 954 "Part 7's legitimate and forbidden pathways ... artificial integration shortcuts": Part 7 defines no forbidden pathway or shortcut.

### SK07-F06 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-combat-and-fight-law/SKILL.md:291` (also at 489), against 492 and 506.
- **Evidence:** "no deliberate planetary-scale attacks without E6 reclassification".
- **Wrong:** this implies E6 permits planetary-scale attacks, but the E6 ceiling is "Continental-scale" (line 492) and its footprint "A continent" (line 506). Planetary attack is left without a tier below E7.

### SK07-F07 | Minor | category 1 | STRUCTURAL: yes
- **Where:** `.claude/skills/cultivation-fusion-law/SKILL.md:162`, against 749-753.
- **Evidence:** "The cultivator can begin developing Fusion Moves (Part 6 Type 6) from this stage".
- **Wrong:** Rule 11.2.1 gives a coexistence cultivator (no architectural fusion) a Fusion Move rate of 20%, maximum 50%, and line 154 shows forced attempts at Stage 2. A writer cannot tell whether a cultivator below Stage 3 may hold a Fusion Move.

### SK07-F08 | Minor | category 3 (canon manifest; AL-9) | STRUCTURAL: yes
- **Where:** `.claude/canon-manifest/skill-index.json:2024-2087` (Part 5 rows; every Part 5 Area has the same shape).
- **Evidence:** the `related` lists hold only `narration-novel-book-structure-law` Areas 1 to 10.
- **Wrong:** Part 5 Appendix A (`SKILL.md:1279-1280`) also lists Part 44 and Part 45, and no Part 5 row carries either edge. Also: Part 44 rows omit the `technology-scale-law` and `synergy-cultivation-technology-law` edges of its Appendix A (line 408); Part 45 rows other than Area 12 omit its Appendix A edge to Part 44 (line 423). `dependency-graph.json` does carry the Part 5 to 44/45 pointers.

### SK07-I01 | Info | category 1 | STRUCTURAL: yes
- `cultivation-battle-plausibility-law/SKILL.md:44`: "a separate and smaller allowance" for gifted fighters, yet the cap (3) equals the larger hero rating of Part 16 Rule 16.16.4.2 ("2 or 3 minor steps").

### SK07-I02 | Info | category 1 | STRUCTURAL: yes
- `cultivation-situational-combat-law/SKILL.md:181`: "a disruption (Part 6 Area 8) forces the failure table"; that sentence is in Part 6 Area 5.2 and 3.5.4, not Area 8.

### SK07-I03 | Info | category 1 | STRUCTURAL: yes
- `cultivation-combat-and-fight-law/SKILL.md:582`: Area 7.7 lists the limits a combined-force result sits inside (Parts 3, 8, 31) and omits Part 44, whose Check #23 can fail a result. Area 5.1 does point to Part 44.

## Verification of cross-references (counts)

- Part 5: all cited Areas and numbered rules of Parts 3, 4, 6, 8, 14, 22, 23, 28, 30, 31, 36, 38, 44 spot-verified (about 30 of about 40 citations); no broken one.
- Part 7: about 45 of about 90 citations verified, chiefly all of Areas 1-13 to Parts 3, 4, 6, 11, 12 and a spread of the Area 14 table; defects in F04 and F05. Not every Area 14 citation was verified (Parts 17, 18, 19, 27 rows unchecked).
- Part 44: all cited Part 3, 16, 37, 38 rules verified; `powerlevels.csv` exists; worked-example arithmetic recounted and correct.
- Part 45: Part 6, 42 (Rules 42.11.5.3, 42.11.6.4, Seal), 30, 38, 3 citations and `eligibility-rules.md` E3 verified; only I02.

## FOR ANOTHER INSTANCE

- Part 8 Area 6.2 (`technology-scale-law/SKILL.md:946`) allows early Model D at Tier 10, while Part 10 (and Part 7 line 943) make Level 11 soul-interaction physics the prerequisite for Model D.
- `ledger-manuals/eligibility-rules.md:25`: E3 requires link codes "met by moves the character already holds" and "a step or guard move from the kit", while a Tier C or D person has no kit row; check against Part 42 Rule 42.11.6.1 item 3 and Part 45 Rule 45.1.1.2.

## Not read

None of my group.

## Counts

Critical 0, Major 0, Minor 8 (7 in category 1, 1 in category 3), Info 3.
