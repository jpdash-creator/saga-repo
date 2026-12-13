# Session log: /run-canon-audit (second run), instance SK15

- **Date:** 2026-12-13
- **Instance:** SK15 (skill instance, section A of the base protocol, with the changes of `audit2-protocol.md`)
- **Lane:** CCIA and ALCA rule-facing (AL-1, AL-2, AL-3, AL-6, AL-9)
- **Category:** 1 (Skills)
- **File group:**
  - `.claude/skills/society-culture-and-social-law/SKILL.md` (Part 25), its rows in `canon-manifest/skill-index.json`
  - `.claude/skills/narration-novel-macro-story-law/SKILL.md` (Part 30), its rows in `canon-manifest/skill-index.json`
- **Manifest note:** skill-index.json rows are checked by targeted reads and Grep (title, anchor, line_count, a sample of `related` edges), not by reading every edge (second-run change 3).
- **Mode:** read-only; this log is the only file written. Story unwritten; not a finding.

## Progress

- Lane guardrails read (index, canon-scorecard, CCIA, ALCA, consolidated-skill-reading, domain-ownership, prohibited-acts).
- READ IN FULL: .claude/skills/society-culture-and-social-law/SKILL.md (1319 lines; findings after cross-reference checks)
- READ IN FULL: .claude/skills/narration-novel-macro-story-law/SKILL.md (887 lines; findings after cross-reference checks)
- Forbidden-vocabulary grep on both skills: no hit. Frontmatter names equal folder names; descriptions match.
- Cross-references: Part 25 about 50 of about 55 distinct cross-Part citations verified by Grep or targeted read (Parts 4, 5, 6, 13, 16, 17, 18, 20, 21, 22, 23, 24, 27, 29, 32, 36, 37, 39, 41, ledgers); Part 30 about 42 of about 45 (Parts 2, 3, 6, 16, 28, 29, 36, 37, 38, 40, 41, sol-star-system, greenhollow-cross, hero start ages, calendar Phase Days 9, 83, 136). Inbound Part 25 and Part 30 citations spot-checked.
- AL-9: skill-index header rows (part, title, output_path, area_count 29 and 2) agree; Part 25 anchors all 29 present; line_count sampled for Areas 1, 6, 10, 20, 28, 29 and Part 30 Areas 1, 2 agree; `related` edges sampled (Part 25 Areas 1, 29 in full; Part 30 both Areas). domain-map and dependency-graph entries for Parts 25 and 30 agree. Edges were not all read (second-run change 3).

## Findings

**SK15-F01** | Minor | category 1 | `skills/society-culture-and-social-law/SKILL.md:1248` | STRUCTURAL: yes
Evidence: "beast-drawn Yoke Carts for seniors ... Electroveil Cruisers and EVC as status markers ... riding a SC-I Skiff ... SC-VI Titan-class"
Wrong: Part 32 has no Yoke Cart, Electroveil Cruiser, Skiff scale name or Titan-class; SC-I is Personal Scale and SC-VI Fleet Scale (vehicle law lines 45, 50); EVC is Tier 4 "Early Void Craft" (line 193), not a city market vehicle. Minor, not Major: the names sit only in a dependency-table row.

**SK15-F02** | Minor | category 1 | `skills/society-culture-and-social-law/SKILL.md:1228` (also at 1221, 1226, 1227, 1231) | STRUCTURAL: yes
Evidence: "CPM substance culture, prestige, and ritual meaning ... cultural stigma of CPM depletion"; 1231: "CMS distance thresholds define neighbor vs. foreign vs. alien culture"
Wrong: Area 28 rows assign Part 25 governance that no Area of the body carries (CPM substance culture and depletion stigma, distance thresholds, soul depth and cultural memory, FTL inflection point, paradigm conservatism). No threshold exists to apply.

**SK15-F03** | Minor | category 1 | `skills/narration-novel-macro-story-law/SKILL.md:705` (also at 693) | STRUCTURAL: yes
Evidence: 705: "At least one major breakthrough (Negotiable Canon — which protagonist, which Level boundary) occurs"; 693: "or comes close enough"
Wrong: one line requires a Section 6 breakthrough, the other allows only an approach; and in the adult paragraph no ruler can cross a Level boundary in Section 6 without leaving the §1.3.2 Section 6 band (lines 206 to 211).

**SK15-F04** | Minor | category 1 | `skills/narration-novel-macro-story-law/SKILL.md:555` (also at 557, 727) | STRUCTURAL: yes
Evidence: "Apart from the sealed Demigods he is the strongest cultivator on the continent"
Wrong: at Section 3 Varys is Ruler L3 High plus 3 minor steps (about L4 Mid); the Phase 1 villain, active since Section 3, is shown at Ruler L4 High with a hidden edge of 2 (L5 Low, Part 3 Area 1.6 ladder). Part 30 gives no lower villain level for Section 3, so both cannot hold unless one is added.

**SK15-F05** | Minor | category 1 | `skills/narration-novel-macro-story-law/SKILL.md:631` | STRUCTURAL: yes
Evidence: "the Phase ceiling prevents their narrative deployment per P28-11"
Wrong: P28-11 (creative-flexibility law line 73) requires authorization and preparation; it states no Phase-ceiling bar on Primordial relics.

**SK15-F06** | Minor | category 3 | `canon-manifest/skill-index.json:55064-55106` (same list on Part 25 Area 29, 58144-58186) | STRUCTURAL: yes
Evidence: table-derived edges end "... worlds-calendar-law area 7"
Wrong: Part 25 Area 28 names Part 6 Area 6.2 (line 1223) and Part 36 Areas 9, 11 and 27.3 (line 1249), but the Part 25 rows carry no edge to move-taxonomy Area 6 or thematic-law Areas 9, 11, 27.

**SK15-F07** | Info | category 1 | Part 25 lines 174-180, 911-914, 955-961
Overlapping bands: S-Grade 3 and 5 each fall in two cultures; relic Tiers 2, 3, 4 in two rows; "Core Assimilation and Above" overlaps the Heaven Treading death rule.

**SK15-F08** | Info | category 1 | Part 25 line 11; Part 30 line 821
Part 25 header list omits Part 37, cited at Areas 10.5 and 18.1. Part 30 summary row says children reach "Senior L5/L6" by Section 7 while the map locks L6.

## Result

Read in full 2 of 2 skill files; nothing unread. Critical 0, Major 0, Minor 6, Info 2.
