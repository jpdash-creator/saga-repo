# /run-canon-audit 2026-12-13: instance SK17 log

- Instance: SK17
- Lane: CCIA and ALCA rule-facing (section A, skill instance)
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only (the only file written is this log)
- File group:
  - `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (Part 29, Tier 0); manifest rows `canon-manifest/skill-index.json` from line 62177
  - `.claude/skills/narration-novel-book-structure-law/SKILL.md` (Part 2); manifest rows from line 2
- Special checks (from the group header): Part 2 size numbers against `guardrails/_index.md` and `guardrail-audit-gate-law.md`; Part 29 contraction bar, Cultivation Visibility and Level-Once against `guardrail-plain-language.md` and `guardrail-level-once.md`.
- Lane reads: `guardrails/_index.md`, scorecard, CCIA, ALCA, consolidated-skill-reading, domain-ownership, prohibited-creative-acts, level-once, plain-language (all in full); the gate law by targeted passages.

## Files

- READ IN FULL: .claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md (1407 lines)
- READ IN FULL: .claude/skills/narration-novel-book-structure-law/SKILL.md (1506 lines)

## Findings

### SK17-F01 · Major · category 1 · STRUCTURAL: yes
- File: `skills/narration-dialogue-and-social-interaction-law/SKILL.md:271` (Rule 29.4.4.4).
- Evidence: "A disfluency that reads as inserted-to-pass ... is itself a qualitative FAIL, policed by the judgment half of Part 36 Check #19."
- Against: `skills/narration-novel-thematic-law/SKILL.md:948` (17.4(b)): such a scene "is reported for the author's ruling under Dimension 16-DP (Area 16.2)"; also at line 555. 16-DP never FAILs.
- Wrong: one Part blocks on this, the other only reports. Both cannot be followed. Major, not Critical: the clash covers one narrow finding type.

### SK17-F02 · Minor · category 1 · STRUCTURAL: yes
- File: Part 29 `SKILL.md:106` (Rule 29.2.1.7b).
- Evidence: "An Area that is roundabout, adds extra clauses, uses stiff or unusual wording ... FAILs this item."
- Against: `quality/guardrail-plain-language.md:268-270` and `guardrail-audit-gate-law.md:60`: element 22-D lists one or two instances as findings and FAILs only at three or more in one Area block.
- Wrong: the Rule states no threshold (and no check number), so it reads as fail-on-one.

### SK17-F03 · Minor · category 1 · STRUCTURAL: yes
- File: `skills/narration-novel-book-structure-law/SKILL.md:1357` (Rule 10.2.4).
- Evidence: "All body paragraphs use a 0.3\" first-line indent"; no indent only after a date line.
- Against: line 1439 (Rule 10.7.1): "a scene with no date line starts with no indent and no drop cap". `tools/chapter_builder.py:267` follows 10.7.1.
- Wrong: 10.2.4 is incomplete and disagrees with 10.7.1 and the script.

### SK17-F04 · Minor · category 1 · STRUCTURAL: yes
- File: Part 2 `SKILL.md:1469` (Rule 10.10.1).
- Evidence: "Every entry cites the reference code of the Area in which its subject first appears (Phase.Section.Part.Chapter.Area ...)"; "still read from the per-Area files".
- Wrong: a Chapter built whole (the default) has no Area files and is cited by P.S.N.CCC alone (Rule 6.3.4a item 10, line 793). The rule needs that case.

### SK17-F05 · Minor · category 1 · STRUCTURAL: yes
- File: Part 29 `SKILL.md:81` (Rule 29.2.1.1d example "Ruling Meridian Stance").
- also at: Part 2 `SKILL.md:1018` ("Crushing Void Palm"), line 1024 ("Void Fracture Strike").
- Against: Part 42 Rule 42.12.2.3 (`manual-and-weapon-style-law/SKILL.md:1192`): a Named Move outside a manual takes one or two words, three only if Catastrophic or Mythic.
- Wrong: formatting examples model three-word names with no such grade; none is a registered move (Grep of ledger-named-moves and hero ledger). Teaching text only.

### SK17-F06 · Minor · category 1 · STRUCTURAL: yes
- File: Part 29 `SKILL.md:336` (Area 6.2, F1).
- Evidence: "traditional formulations, and ritual structures (plain vocabulary, 2026-10-06); that mark its distance from ordinary speech."
- also at: line 10: "Rule 29.2.1.7 the Flowing Dialogue Standard of Rule 29.2.1.7a" (missing comma).
- Wrong: edit damage breaks the sentence.

### SK17-F07 · Minor · category 1 · STRUCTURAL: yes
- File: Part 29 `SKILL.md:11`.
- Evidence: "Governing Canon Parts Cross-Reference: Parts 2, 3, ... 36, 37, 38, 39, 40"
- Wrong: the body also cites Part 43 (line 267) and Part 44 (line 511); neither is listed.

### SK17-F08 · Info · category 1 · STRUCTURAL: no
- Part 2 numbering gaps: Principles P2-2 (line 44) and P2-4 (line 47) with no P2-1 or P2-3; Area 1 sections 1.6.2 to 1.6.4 with no 1.6.1 (line 251 says "writing standards 1.6.n"). No citation of the missing numbers was found.

## Checks with no finding

- Special check, Part 2 numbers: targets 1,600 / 1,800 / 2,000; range 1,280 to 2,400; blocks 55% to 60% (stretch 72%); total 0.55 T to 0.72 T. Agree across Rule P2-Area-7, Rule 6.3.4a, `_index.md`, the gate law (Check #10 and word-band check) and `chapter_builder.py`. T = 8,000 gives 4,400 to 5,760 (correct).
- Special check, Part 29: contraction bar (29.2.1.1c) and Flowing Dialogue Standard agree with plain-language and Check #4; Cultivation Visibility and Level-Once (29.12.1.3) agree with `guardrail-level-once.md` and Check #8; Part 38 Rule 2.4.13 exists.
- AL-6: no forbidden realm term in either file (Grep, case-insensitive).
- AL-9: both rows' skill_id, part, title, output_path and area_count (19, 10) match; all 29 Area numbers, titles and anchors match the headings; line_count matches the heading offsets. `related` sample: Part 29 Areas 1 and 19 carry Part 20 Areas 1-10 (Appendix A); Part 2 Areas 5, 8, 9, 10 empty and Areas 6, 7 carry Part 3 Areas 1 and 9 (A.2, A.3). Not every edge was read (protocol change 3; not an unread-file finding). `domain-map.json` entries for Parts 2 and 29 agree; `dependency-graph.json` checked by topic lines naming Parts 2 and 29 (it does not use skill ids).
- Cross-citations: a spread, not all. Verified by Grep or read that they exist: Part 38 (Rules 1.3.2, 2.3.5a/b/d/e, 2.3.9, 2.4.6, 2.4.7, 2.4.13, 9.x, 10.3.1, 38.3, 38.5, 38.10-38.12), Part 36 (Areas 2.4, 14-18, Rules 22.1.1, 22.4.2), Parts 3, 5, 6, 12, 16, 17, 18, 19, 23, 24, 25, 28, 30, 35, 37, 39, 40, 41, 42, the two kingdom ledgers (A16, G16), `varya.md`, the gate check numbers, the writer scripts' flags, and the command files Part 2 names.
- Frontmatter name equals folder name for both; descriptions match.

## FOR ANOTHER INSTANCE

- `narration-novel-thematic-law/SKILL.md:946` calls a contraction "a Part 28 violation"; the rule is Part 29 Rule 29.2.1.1c. Worth a check by the Part 36 instance.
