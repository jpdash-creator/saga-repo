# /run-canon-audit 2026-12-12: instance SK19 log

- **Instance:** SK19
- **Run:** /run-canon-audit (C-10), 2026-12-12, read-only
- **Lane:** CCIA and ALCA rule-facing (section A, skill instance)
- **Category:** 1 (Skills)
- **Date:** 2026-12-12
- **File group (read in full):** `.claude/skills/spec-story-specification-law/SKILL.md` (Part 38). Manifest rows: `canon-manifest/skill-index.json` lines 6785 to 6872.
- **Special focus:** Part 38 against `guardrails/ledger/guardrail-story-spec-law.md` on the three kinds of spec, the statuses, the reset and rollback rules (7.1, 7.2, 9.8), the Audit and Settlement Notes section and Check #18; and what Part 38 says of `/clean-slate` against `commands/clean-slate.md`.
- **Only file written by this instance:** this log. No audited file, manifest, ledger, spec, guardrail, command, agent or agent-memory file was edited.
- **Log state:** written in full after the whole file was read, at the coordinator's request (an earlier header-only version was replaced). A closing line at the foot says whether the last mechanical sweep was finished.

## Files read in full

READ IN FULL: `E:\Code\saga-repo\.claude\skills\spec-story-specification-law\SKILL.md` (1509 lines, lines 1 to 1509, every chunk; the file ends with `## Appendix A — Governing Authority` at line 1507; no part skipped)

NOT READ: none.

Read as grounding (not audited): `guardrails/_index.md`, `guardrails/audit/guardrail-canon-scorecard.md`, `guardrail-ccia.md`, `guardrail-alca.md`, `guardrails/authority/guardrail-consolidated-skill-reading.md`, `guardrail-domain-ownership.md`, `guardrail-prohibited-creative-acts.md`, `guardrails/ledger/guardrail-story-spec-law.md` (in full), `commands/clean-slate.md` (in full), `canon-manifest/skill-index.json` lines 6780 to 6875. Targeted passages (cross-reference proof only) of: `guardrail-command-law.md` 96-195, `guardrail-audit-gate-law.md` 14-35 and 108-120, `commands/force-ledger-audit.md`, `reset-story.md`, `revise-chapter.md`, `next-section.md` 128-170, `section-spec.md`, `status.md`, `threads.md`, `chapter-summary.md`, `start-story.md`, `tools/reset_story.py` (Grep only), the spec registry `_index.md` lines 1-112, `chapter-001-spec.md` lines 1-12, `part-1-spec.md` lines 1-12, `dependency-graph.json` (every edge naming Part 38), `domain-map.json` lines 215-255, and the cited Parts (2, 5, 18, 19, 24, 26, 28, 29, 30, 35, 36, 37, 39, 40, 41, 44, 45) by Grep and short Reads.

## Findings

### SK19-F01 | MAJOR | category 1 | STRUCTURAL: yes
**Part 38 never names `/clean-slate` (C-44), and its reset and rollback rules disagree with what that command does.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, lines 700 (Rule 7.2.1), 922 (Rule 9.8.1), 89 and 840 (Rules 1.2.3 and 9.4.3).
- Evidence (Part 38): line 700, "A rollback never loses the record." (the same sentence says "Every rollback writes a **variance note**"); line 922, "completion text is kept as history, and is refreshed at the next completion"; line 840, "No other agent, command or audit writes to a spec file."
- Evidence (command): `commands/clean-slate.md` lines 49-50 (Remove list), "completion records, reset and rollback blocks, `Last Sync` histories"; line 35 (Step 4) runs "Part 38 spec rollback (Rules 7.2.1 and 9.8.1)"; Verify (line 84) asks for every remaining `rollback` hit to be explained.
- What is wrong: Part 38 says a reset-class rollback writes a variance note, keeps the completion text as history, and that only the listed writers (the spec commands, the Gate 2 sync, the rollback reconciliation pass of statuses, stamps and Coverage cells, completion, and variance notes from a lower flow) may write a spec. `/clean-slate` runs the same status rollback and then removes completion records and reset and rollback blocks from the specs, rewrites the spec header lines, and writes no variance note for its rollback. Grep of SKILL.md for `clean-slate`, `CLEAN SLATE`, `C-44` finds nothing (the one hit at line 1168 is the unrelated phrase "begins from a clean slate"). So neither authority carves the other out, and `/reset-story` (commands/reset-story.md lines 77-81, "each Area block with a variance note") shows the variance-note step is live, not dead text. The enumerated command list of Rule 7.1.1 (line 692) also stops at C-30.
- Severity reasoning: between Major and Critical; Major taken because the command is human-invocation only, was ordered by the author on 2026-12-11, removes no plan content, and the gap is a missing carve-out sentence. The author decides whether Part 38 gets a C-44 exception or the command keeps the notes.
- also at: `guardrails/ledger/guardrail-story-spec-law.md` lines 46 ("No other writer exists.") and 58 ("the completion text is kept as history (Rule 9.8.1)"); `story-memory/phase-section-part-chapter-area-specs/_index.md` lines 48-54 (reset behaviour list ends at C-30, "the completion text is kept").

### SK19-F02 | MAJOR | category 1 | STRUCTURAL: yes
**Check #18 grade of a Behavioral Plan difference: Part 38 and Part 39 give two answers (block, or listed and non-blocking).**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, lines 657 (Rule 6.1.1(b)), 663 (Rule 6.1.2), 671 (Rule 6.1.3).
- Evidence (Part 38, line 657): "every planned time skip; the Behavioral Plan (Rule 6.1.2); the Opening type" are listed among the **Core items**, and an untraced core difference "= FAIL". Rule 6.1.3 (line 671) names the Major grade for "beat, scene anchors ..., the Continuation, viewpoint, a time skip, the opening or closing type, the thread or storyline, or a settled item" and omits the Behavioral Plan, so an untraced Behavioral Plan difference has no stated grade. Rule 6.1.2 (line 663) says such a difference "is a Check #18 variance, recorded and traced exactly as any other variance is", which does not say core or listed.
- Evidence (Part 39): `skills/character-behavioral-synthesis-law/SKILL.md` line 6321 (Rule 39.46.2.2), "A Signature, waiting beat or cost that moves or is absent is a listed, non-blocking difference"; only "an unplanned drift and an unregistered actor are core differences".
- What is wrong: a planned Signature that is absent, or a waiting beat not rendered, blocks under Part 38 Rule 6.1.1(b) (unless traced to an author answer) and does not block under Part 39 Rule 39.46.2.2. An agent running Check #18 cannot follow both. `guardrails/audit/guardrail-audit-gate-law.md` lines 31-33 and `guardrail-story-spec-law.md` line 66 side with Part 38 (the Behavioral Plan is a core item that blocks). Part 39 itself hands Check #18 to Part 38 (lines 94 and 6457, "Part 38 governs").
- Severity reasoning: between Critical (two authorities) and Major; Major taken because the guardrails (which win over a skill, guardrails/_index.md) already settle it for Part 38. The wording that should change is Part 39 Rule 39.46.2.2, and Rule 6.1.3 should name the grade for the Behavioral Plan.
- also at: `skills/character-behavioral-synthesis-law/SKILL.md:6321` (the Part 39 instance should see the same root).

### SK19-F03 | MINOR | category 1 | STRUCTURAL: yes
**The Engagement Ledger (Part 44) and the Situation line (Part 45) are in Rule 2.4.10 only; the template field and the Rule 3.3.2 audit scope lack them.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, lines 245 (template Fight field), 415 (Rule 2.4.10), 533 (Rule 3.3.2).
- Evidence: line 415, "The light continuity audit (Rule 3.3.2) lists, report-only, a fight Area with no Engagement Ledger." Rule 3.3.2 (line 533) lists scope items (a) to (h) and holds no such item, and none for the Situation line either. The template line 245 reads "Fight (optional): [tier E1 to E7 and duel type — sides and number — terrain and its one tactical feature ..." with no Engagement Ledger or Situation line.
- What is wrong: three places say the light audit lists it (Rule 2.4.10; Rule 44.9.1.1 at `skills/cultivation-battle-plausibility-law/SKILL.md:321` and Rule 45.12.1.1 at `skills/cultivation-situational-combat-law/SKILL.md:356`, both reading "The light continuity audit (Part 38 Rule 3.3.2) lists, report-only, any fight Area without ..."), but the schema template and the Rule 3.3.2 scope list do not carry it (all quoted lines re-opened). The continuity-checker agent carries the item, so behaviour is right today; the Part's own template and scope list are the stale copies.
- Severity reasoning: Minor (the rule text is explicit and the agent applies it).

### SK19-F04 | MINOR | category 1 | STRUCTURAL: yes
**The Chapter Spec header template differs from the Chapter Spec files and from what `/clean-slate` sets.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, line 147 (template) and line 792 (Rule 9.2.3).
- Evidence: line 147, "**Last Sync:** [Gate 2 of P.S.P.CCC.AA / —]"; all ten Chapter Spec files read "**Last Sync:** none" (line 6 of each) and `commands/clean-slate.md:75` says "`**Last Sync:** none`; built-against stamp `story start`". Chapter Spec files also carry a `**Built-against stamp:**` line (e.g. `chapter-001-spec.md:8`), but Rule 2.2.1 defines no such line for a Chapter Spec, and Rule 9.2.3 gives the stamp to "Every Section Spec and Novel-Part Spec" only.
- What is wrong: the empty value of Last Sync is `—` in the template and `none` in the files and the command; the Chapter Spec header has a field the schema does not define. `/clean-slate` says "Spec header ... built-against stamp" without saying only two of the three kinds carry it.
- Severity reasoning: Minor (nothing steers differently; the light audit's schema check does not read it).

### SK19-F05 | MINOR | category 1 | STRUCTURAL: yes
**AL-9: the Part 38 rows of `skill-index.json` carry stale `line_count` values and empty `related` lists.**
- File: `.claude/canon-manifest/skill-index.json`, lines 6805, 6812, 6833, 6861, 6868.
- Evidence: `"line_count": 336` (Area 2); also Area 3 `84`, Area 6 `35`, Area 10 `247`, Area 11 `243`. Counted heading to next heading in SKILL.md (headings at lines 127, 500, 586, 620, 649, 687, 712, 743, 993, 1253, 1507): Area 2 is 373, Area 3 is 86, Area 6 is 38, Area 10 is 260, Area 11 is 254 lines. Areas 1, 4, 5, 7, 8, 9 match (70, 34, 29, 25, 31, 250). Every `"related"` array of the 11 Areas is `[]` (e.g. line 6799), as in all 612 Area rows of the manifest, while `guardrail-consolidated-skill-reading.md` says `areas[]` carry each Area's cross-Part `related` edges.
- What matches: `skill_id` `spec-story-specification-law`, `part` 38, `domain` `spec`, `title` "Story Specification Law", `consolidated` true, `output_path`, `area_count` 11, and each Area's number, title and anchor (all 11 checked against the headings). `domain-map.json` lines 230-235 (authority_part 38, tier 1) agrees with the Part. `dependency-graph.json` has 11 edges with Part 38 as dependent (on Parts 1, 2, 28 twice, 30, 35, 36, 37, 39, 41, 44) and 10 with Part 38 as authority (Parts 2, 28, 30, 36, 40, 41, 42, 44, 45 and one at line 1221 whose dependent I did not open).
- Severity reasoning: Minor (`line_count` is only a sizing hint; agent memory records it as approximate).

### SK19-F06 | MINOR | category 1 | STRUCTURAL: yes
**The "Governing Canon Parts Cross-Reference" line and the Area 8.2 dependency table lag `dependency-graph.json`.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, line 12 and the table at lines 726-739.
- Evidence: line 12, "**Governing Canon Parts Cross-Reference:** Parts 2, 28, 30, 35, 36, 37, 41". The graph adds Part 39 (line 1186, HARD, "Part 38 incorporates the Part 39 Behavioral Plan block"), Part 44 (line 2166, HARD) and Part 45 (line 2250, HARD), Part 42 (line 1928, SOFT) and Part 1 (line 990), none of which has a row in the Area 8.2 table; the body also cites Part 29 (Level Table, lines 184 and 430).
- Strength and direction differ: table line 737 "Part 37 ↔ Part 38 ... HARD" against graph lines 1032-1036 (38 on 37, SOFT) while Part 37's own table (`ledger-schema-law/SKILL.md:2343`) says HARD; table line 733 "Part 40 → Part 38 ... SOFT" ("Part 40 governs monsters") against graph lines 1577-1583 (dependent 40, authority 38, HARD).
- Severity reasoning: Minor (the strength labels feed CCIA impact reading only).

### SK19-F07 | MINOR | category 1 | STRUCTURAL: yes
**Commands that the guardrail and the command law attach to Part 38 are missing from its enumerations: `/revise-chapter` (C-43), `/revise-area` in Rule 2.3.8, and `/next-phase` in the writer lists.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, lines 656 (Rule 6.1.1(a)), 372 (Rule 2.3.8), 89 and 840 (writer lists), 566 (Rule 3.6.1 whole-Chapter paragraph).
- Evidence: line 656, "COMPLETED, for an Area revised after its Chapter was completed, `/revise-area`"; Grep of the skill for `revise-chapter`, `REVISE CHAPTER`, `C-43` finds nothing, while `commands/revise-chapter.md` lines 26-28 and 125-128 rely on "A `COMPLETED` Chapter Spec counts as in force for Check #18" and on a Rule 3.6.1 sync that leaves COMPLETED as it is. Rule 2.3.8 line 372 names only `/next-area` and `/chapter-builder` as refusing a whole-built Chapter; `guardrail-command-law.md:105` also names `/revise-area`. Rules 1.2.3(d) and 9.4.3(d) list completion at `/next-chapter`, `/next-part` and `/next-section`; Rule 9.7.3 (line 907) has `/next-phase` write the three completions.
- Severity reasoning: Minor (each gap is covered by a neighbouring rule or by the command text).

### SK19-F08 | MINOR | category 1 | STRUCTURAL: yes
**Rule 9.9.3 calls `/next-section` steps 2a and 2b the Check #21 ledger writes; only step 2a writes ledgers.**
- File: `.claude/skills/spec-story-specification-law/SKILL.md`, line 945.
- Evidence: "the Section-close Check #21 ledger writes (steps 2a and 2b) land BEFORE the Section Spec's audit". In `commands/next-section.md` lines 131-147 step 2a holds the Check #21 review and its ledger writes; lines 148-160 step 2b is the FCIA and ALCA chain, which "reports and changes nothing" (its report is in before the audit).
- Severity reasoning: Minor (the order claim holds; the label for 2b does not).

### SK19-F09 | INFO | category 1 | STRUCTURAL: no
**Numbering and style slips.**
- Rule lettering skips a letter: Rules 2.3.5a, 2.3.5b, 2.3.5d, 2.3.5e exist and 2.3.5c does not (lines 352 to 361; nothing in `.claude/` cites 2.3.5c).
- Out of order: Rule 2.4.13 (line 430) stands before Rule 2.4.12 (line 434); Rule 10.3.9 (line 1153) stands between Rules 10.3.3 and 10.3.4.
- Rule ids of Area 2.2a read "Rule 38.2.2a.1" to ".3" (lines 320, 330, 332), a hybrid of the Part-scoped master form `Rule 38.N` and the Area-scoped form used everywhere else.
- Rule 2.4.12 (line 435) writes "Part Spec and Section Spec", against the vocabulary rule at line 749 ("Novel-Part Spec is always written in full in rule text, because 'Part Spec' would read as 'the spec of canon Part N'").

### SK19-F10 | INFO | category 1 | STRUCTURAL: yes
**Frontmatter description and Domain line describe a header the body does not have.**
- Lines 3 and 11 say the Chapter Spec has a "name-chain header with Establishment status"; Rules 2.1.2 and 2.3.1 (lines 135 and 337) put each name's Establishment status in a Name note in the Audit and Settlement Notes, and the template's Name-Chain (lines 154-158) carries none. The description also lists no Level Table, Scene Map, Build mode or Behavioral Plan, which the body defines.

### SK19-F11 | INFO | category 1 | STRUCTURAL: no
**Rule 1.4.1 says C-38 "skip[s]" the spec folder; Rule 6.2.1 has `/force-ledger-audit` perform the Rule 3.6.1 sync on a Chapter Spec.**
- Lines 115 and 683. The two read as opposites; `commands/force-ledger-audit.md` lines 12-25 reconciles them (the pass never audits a spec as a ledger but does write the Chapter Spec sync). Part 38 does not say so. Reported as information because the command removes the doubt.

## Checks run and their results

- **Agreement with `guardrails/ledger/guardrail-story-spec-law.md`** (read in full; compared clause by clause with Part 38):
  - Three kinds of spec, refs `P.S`, `P.S.P`, `P.S.P.CCC`, the tree, the one registry with three tables, the six registry columns: agree.
  - Spec statuses (`DRAFT`, `CONFIRMED`, `AMENDED-PENDING-RECONFIRM`, `COMPLETED`, `RETIRED`) and Area statuses (`PLANNED`, `DRAFTED`, `WRITTEN`, `DROPPED`): agree.
  - Reset and rollback (Rules 7.1.1, 7.1.2, 7.2.1, 7.2.2, 9.8.1 to 9.8.3): the guardrail line 58 repeats them with no difference (only `[HARD RESET]` deletes specs; COMPLETED returns to CONFIRMED; completion text kept; variance note; orphan rule). Both are silent on C-44, which is F01.
  - Audit and Settlement Notes (Rules 38.14, 9.10.1 to 9.10.3): the nine note kinds, last section, clean body, light-audit items 3.3.2(h), 10.5.1(k), 11.6.1(i): agree.
  - Check #18 (Rules 6.1.1 to 6.1.5): chain in force (Critical for a missing, DRAFT or RETIRED link, Major for AMENDED-PENDING-RECONFIRM), core items, settled items, size 1,280 to 2,400 blocks, pacing listed only, whole-Chapter word band: agree word for word. The audit gate law lines 31-35 agrees as well. The one gap is the Behavioral Plan grade (F02).
  - Differences found in the guardrail (for another instance): line 47 cites "Rules 1.2.2, 10.1.1 and 11.1.2" for the Coverage refresh; the rule is in Rule 10.1.2 (Rule 10.1.1 is "Purpose"); the registry `_index.md` line 75 cites 10.1.2 correctly.
- **What Part 38 says of `/clean-slate`:** nothing (see F01). `guardrail-command-law.md` lines 116 and 174 know the command (C-44, `disable-model-invocation`), and the command's own Step 4 cites Rules 7.2.1 and 9.8.1.
- **CCIA, redundancy:** Rules 1.2.3 and 9.4.3 (writers) are an intended extension and agree apart from F01 and F07; the Tier D paragraph of Area 2.2a repeats Part 39 Rule 39.46.2.3 with different words ("FLAGGED TO THE AUTHOR" against "IS a blocking item"), and Part 39 line 6330 states the two agree; not reported (intended repetition, copies agree in effect).
- **CCIA, discrepancy:** F01, F02, F04, F06; Rule 3.3.2 leaves (e) schema conformance and (g) derivation non-blocking while Rules 10.5.1 and 11.6.1 block the same classes at their levels; stated by the explicit blocking list, so not ambiguous, not reported. Counts and numbers checked for two-way statements: 1,280 to 2,400 (1,600 +/- 20 percent = 1,280-1,920; 1,800 = 1,440-2,160; 2,000 = 1,600-2,400); 0.55 T to 0.72 T (0.72 = 1.20 x 0.60; T 8,000 gives 4,400 to 5,760); fourteen master rules; eleven Areas; five spec statuses; nine note kinds; blocks 0 and 8 of Rule 11.2.1; block 12 of the Section Spec template and block 11 of the Novel-Part template as the notes sections: all consistent.
- **CCIA, ambiguity:** Rule 6.1.3 (F02). "Four in all" for 2 to 3 options plus SKIP (Rules 3.2.2, 9.6.4, 10.4.1) is the tool maximum; harmless; not reported.
- **Relationship accuracy:** 105 distinct Part-qualified citations checked by Grep and short Reads in the cited skill, 105 of 105 resolve (Part 2: 28 [Rules 4.3.1, 5.2.2-5.2.5, 6.3.5, 9.3.1, 9.5.1-9.5.3, 9.6.1-9.6.3, 9.7, 9.8, 9.9.1-9.9.2, 9.10.1, 9.12.2, 9.13, Rules P2-Area-2, -3, -6, -7, Area 1 sections 1.2.3, 1.4.1-1.4.5, 1.5.6, Area 8, Area 9]; Part 5: 3 [IP-1, Areas 5 and 12]; Part 18: 1; Part 19: 1 [Rule 19.9.2.1, "the author's ruling"]; Part 24: 1; Part 26: 2 [Area 16, Standard N26-9, wording matches]; Part 28: 20 [Rules 18.3.4, 18.4.1-18.4.4, 18.7, 19.3 category 1, 19.4, 20.8.1, 20.8.2, 20.8.4, 20.8.7, 20.9; Areas 3.4, 12.3, 17, 18, 19 Failure Mode A, 20.3, 20.4, 20.5]; Part 29: 1 [Rule 29.12.1.3]; Part 30: 16 [Laws P30-L5, L8, L9; P30-7, -8, -11, -14; sections 1.3.2 and 1.3.2a with its Cross-Reference Discipline; Checks 11-1, 11-2, 11-4, 11-6; Setups-table row 10; the Phase `Epigraph:` line]; Part 35: 2; Part 36: 14 [Areas 2.1(a), 9.1, 9.3, 13, 13.4, 15.5 with the Novel Elements Lookup, 18 to 27; Rules 20.2.1, 22.4.2, 23.2.5, 25.2.1, 26.4.4, 27.3.1; 16-J Read 2 item k]; Part 37: 1; Part 39: 7; Part 40: 3; Part 41: 3; Part 44: 1; Part 45: 1). All the guardrail files named in the text exist (11 of 11), the 22 command names and the C-numbers C-1, 3, 6, 7, 8, 9, 16, 21, 22, 23, 29, 30, 38, 39, 40, 41 match `guardrail-command-law.md`, the scripts' flags `--phase-epigraph-file` and `--section-epigraph-file` exist (area_docx_creator.py, area_md_creator.py, chapter_builder.py), `/section-spec` topic 12 is the Epigraph question, `reset_story.py` empties every table of the registry `_index.md` as Rule 1.2.2 says, and `/next-section` steps 2a, 2b, 2c exist (label slip in F08). Internal rule citations (more than 200): all resolve by reading the rule list of every Area against each citation; the mechanical high-end sweep is under "Closing line".
- **Coverage completeness:** the overview's eleven Areas all exist in the body; Area 8 has two sections and no numbered rules, by design; gaps and order slips are F09; the Master Rule Register's "Elaborated in" column matches the body for all 14 rules.
- **AL-1** Rule internal consistency: F02, F11. **AL-2** cross-Part: F02, F06; all citations resolve. **AL-3** version: header "Canon v10.0 | Last Updated 2026-10-31" agrees with the guardrail header (2026-10-31) and with the latest amendment in the text (Level-Once, 2026-10-31); no stale count of Parts, skills, checks, ledgers or commands (the check total is deferred to the gate law at line 654); no closing audit note (Part 38 ends in "Appendix A — Governing Authority" only; 30 of the 44 skills carry AL-id notes; information only). **AL-6** forbidden realm vocabulary: Grep of all ten terms of `guardrail-prohibited-creative-acts.md` over the file: no match. **AL-9** manifest: F05, F06.
- Frontmatter `name` `spec-story-specification-law` equals the folder name; the description matches what the Part governs apart from F10. The code fences of the file are balanced (22 fence lines, 11 pairs).
- Unwritten-state residue in the skill: none found (references to "Chapter 001", "Chapter 006 Scene 3" and "Chapter 1" are plan facts or the Canon Amendment of 2026-10-19; line 508 says the novel starts with no Areas written).

## FOR ANOTHER INSTANCE

- CG01: `guardrails/ledger/guardrail-story-spec-law.md:47` cites Rule 10.1.1 where the Coverage rule is Rule 10.1.2.
- CG01: the skill counts disagree inside the guardrails: `guardrail-consolidated-skill-reading.md` line 12 says 43 skills, lines 65-67 say "39", `guardrails/_index.md` line 95 says "42 in total" and line 86 says "43 skills in all"; 44 folders are on disk (43 plus `reference-military-organization-and-rank`).
- CM01: `dependency-graph.json` lines 1004 and 1389 hold two edges for the same pair (38 on 28), one HARD and one SOFT; line 1032 gives 38 on 37 as SOFT where Part 37's table (`ledger-schema-law/SKILL.md:2343`) says HARD; Part 44 has an edge in each direction with Part 38 (lines 2146 and 2166), Part 45 only one (line 2250).
- CM01: all 612 `related` arrays of `skill-index.json` are empty although `guardrail-consolidated-skill-reading.md` describes them as holding cross-Part edges.
- LP instances: `story-memory/phase-section-part-chapter-area-specs/_index.md` lines 48-54 (reset list ends at C-30, no `[CLEAN SLATE]`); `part-1-spec.md` lines 5 and 7 and `chapter-001-spec.md` line 7 carry long version and audit history in the header, which the LP lane should weigh against the `/clean-slate` Scrub rules.
- Part 39 instance: `character-behavioral-synthesis-law/SKILL.md:6321` (F02, Rule 39.46.2.2).

## Closing line

Counts: Critical 0, Major 2, Minor 6, Info 3. All findings above have their cited lines re-opened (a final Grep confirmed each quoted phrase on its line: 12, 89, 115, 147, 245, 372, 415, 435, 656, 657, 663, 671, 683, 700, 733, 737, 749, 840, 922, 945; line 792 read earlier).

Mechanical sweep, run after the log was first written: Grep of SKILL.md for any "Rule(s) N.N.N" that points one past the last rule of an Area, past the last master rule (38.15 and up), or at 2.3.5c or 2.3.5f. Four hits only (lines 28, 407, 625, 728), all of them Part 2 rules (Part 2 Rule 9.12.2 and Part 2 Rule 6.3.5) that exist in `narration-novel-book-structure-law`. No citation in Part 38 points at a Part 38 rule that does not exist, and nothing cites 2.3.5c. Result: internal rule citations 0 broken.

Not done, by design: no manifest, skill, guardrail, command, ledger, spec or agent-memory file was changed; no fix is applied; every item above is for the author's decision.
