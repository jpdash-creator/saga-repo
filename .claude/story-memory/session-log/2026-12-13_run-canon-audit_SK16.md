# /run-canon-audit 2026-12-13 (second run) — instance SK16 log

- Instance: SK16
- Lane: CCIA and ALCA rule-facing (section A, skill instance)
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only audit; this log is the only file written.
- File group (each SKILL.md read in full, with the Part's rows in `canon-manifest/skill-index.json`):
  1. `skills/narration-novel-creative-flexibility-law/SKILL.md` (Part 28)
  2. `skills/narration-content-density-law/SKILL.md` (Part 35)
- Extra checks: Area 12.2 against `guardrail-prohibited-creative-acts.md`; Area 20 against `guardrails/quality/guardrail-entity-naming-law.md`.

## Progress

READ IN FULL: .claude/skills/narration-novel-creative-flexibility-law/SKILL.md (1712 lines)
READ IN FULL: .claude/skills/narration-content-density-law/SKILL.md (603 lines)

## Checks with no finding

- Frontmatter `name` equals folder name for both skills; descriptions match the Part; Area numbering 1-20 (Part 28) and 1-7 (Part 35) with no gap or duplicate; Part 28 Appendix lists 20 Areas.
- Area 12.2 forbidden list equals the list of `guardrail-prohibited-creative-acts.md` (10 terms), and the 8 prohibitions of Area 12.1 equal the guardrail's 7 plus Civilization violations. AL-6 Grep: hits only inside the Area 12.2 prohibition list; none in Part 35.
- Area 20 against the naming guardrail: prongs, 20.3 order, MAJOR list, Move names, named items, naming-is-not-a-cost agree (one exception, F05).
- Part 35: Section targets in 3.2/3.3 agree with 3.4 (32 values), with the 3.5 notes and ranks, with the 4.1a block's S1 targets, and with the Section 1 tracker file; Section durations and Phase 3 technology ceiling agree with Part 30; the Section 1 raid dates and 86-combatant figure agree with Part 30.
- Cross-Part citations: about 95 distinct numbered Rules, Laws and Areas of the two skills verified by Grep or targeted read in Parts 2, 3, 5, 6, 12, 13, 14, 16, 17, 18, 19, 21, 29, 30, 31, 33, 36, 38, 39, 40, 42, 43, 44, 45 and the guardrails; all point at existing text except as in F03. Not every citation was verified (the rest are a spread).
- Manifest: skill_id, part, title, output_path, area_count 20 / 7 and canon_version correct. skill-index rows checked by targeted reads (not every edge, per protocol change 3): Part 35 all 7 Areas (title, anchor, line_count, edges); Part 28 titles, anchors, line_counts of Areas 1-4, 9-11, 17-20 and sampled edges against the skill tables. domain-map entries for Parts 28 and 35 agree.

## Findings

SK16-F01 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-novel-creative-flexibility-law/SKILL.md:839`: "The rule text, the seven Check #22 elements, the counting-method requirement..."
The guardrail now holds elements 22-1 to 22-11 and 22-D (`guardrails/quality/guardrail-plain-language.md:251-268`). Stale count in a pointer note.

SK16-F02 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-content-density-law/SKILL.md:420-434` (Area 4.2 block) against `:225` (Level 3).
Level 3: "if the Chapter-level CDL-2 aggregate for any Universal Anchor Floor category ... is tracking below 20%". The block titled "CHAPTER-LEVEL AGGREGATE" prints only "Section [N] aggregate to date" lines, no Chapter figure, so what Level 3 reads is never shown. `agents/area-scorer.md:197-200` follows the block.

SK16-F03 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-content-density-law/SKILL.md:421` (also :439): "words [X,XXX] — each beside the spec bracket [low–high | —]" with "(Part 38 Rule 38.5...)".
The only Chapter bracket of Rule 38.5 is Areas-in-this-Chapter (`spec-story-specification-law/SKILL.md:629,635`); there is no word bracket to set the Chapter's word count beside.

SK16-F04 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-novel-creative-flexibility-law/SKILL.md:228`: "A Pillar a continued scene has not yet carried is the exception: a Pillar a continued scene has not yet carried is reported open"
Doubled clause (text damage).

SK16-F05 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-novel-creative-flexibility-law/SKILL.md:1567`: "(the placement of a Tier A side character is open for the author's ruling)"
against `guardrails/quality/guardrail-entity-naming-law.md:34`: "**Every other entity is MINOR**" (the MAJOR list 20.4(a)-(g) holds no Tier A side character). The note is undated; the two read differently for a Tier A side character's name. Low severity because the guardrail wins.

SK16-F06 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-novel-creative-flexibility-law/SKILL.md:97`: "Locked Canon (governed by Parts 2 to 33 and 35 to 45 of the SSC Canon) includes:" but the list (:98-135) stops at Part 35, with no bullet for Parts 36 to 45; also :17 "Parts 2 to 27, 29 to 33 and 35 govern" omits Parts 36 to 45. Enumeration not updated; Area 16 does carry them.

SK16-F07 | Minor | cat 3 (AL-9) | STRUCTURAL: yes
`canon-manifest/skill-index.json:68928-68959` (and the same list on every Part 35 Area): edges cover Parts 30, 28 (Areas 4, 7), 36 (Area 8), 2; missing the Areas the skill's own map cites: Part 28 Area 2 (`content-density SKILL.md:583` "Part 28 Area 2.2") and Part 36 Area 15 (:586 "Part 36 Area 15.5").

SK16-F08 | Minor | cat 3 | STRUCTURAL: yes
`canon-manifest/dependency-graph.json:1222`: "a Pillar not yet carried is reported open until the end of the Area"
against Part 28 Area 4.2 (`SKILL.md:228`): reported open before the scene's last Area and "judged at that last Area". The edge should say end of the scene.

SK16-F09 | Minor | cat 1 | STRUCTURAL: yes
`skills/narration-novel-creative-flexibility-law/SKILL.md:1049`: "Part 35 section 4.4 Voice and Variety rows are scored beside the Part 28 N28-15 and N28-16 counts"
against `content-density SKILL.md:498`: the block is report-only and "is never scored into a category" and carries no score. Should say reported.

SK16-I01 | Info | cat 1
Part 28's per-Area Cross-References tables name only Part 3 (mostly "Cultivation realm names are Locked Canon"), and Area 20 has no table, so `skill-index.json` routes Part 28 Areas only to Part 3 and Area 20 has `"related": []` (:62173), though the text depends on Parts 19, 29, 36, 37, 39, 40, 42.

SK16-I02 | Info | cat 1
`content-density SKILL.md:328`: "Lore holds at its minimum Anchor floor value (30% Anchor)". 30% is the lowest Lore anchor of the Phase, not the 20% floor.

## FOR ANOTHER INSTANCE

- CM01: `dependency-graph.json` has edges with `"authority_part": 1` (e.g. :445, :452, :928), a Part with no skill; :453 calls Part 28's counted rules part of a blocking Check #19 although they inform.
- CM01 / Part 36 skill instance: every Part 36 Area row, and Part 2 Areas 5, 8, 9, 10, have `"related": []` in `skill-index.json`.

## Not read

Nothing of the file group. `skill-index.json` Part 28 rows were checked by targeted reads and samples (protocol change 3), not every edge; line_count of Part 28 Areas 5-8 and 12-16 was not checked.

## Counts

Critical 0 · Major 0 · Minor 9 · Info 2
