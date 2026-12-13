# /run-canon-audit 2026-12-13: instance HA02

- Lane: Harness: agents and tooling | Category: 5 (Agents and agent memory) | Date: 2026-12-13
- File group: all 45 files under `E:\Code\saga-repo\.claude\agent-memory\` (area-maker 9, area-scorer 2, chapter-editor 12, continuity-checker 6, outline-planner 16)
- Checks: MEMORY.md index lines and folder files agree; no note contradicts canon or names a gone file, command, script, check number or path; no two notes of one agent conflict; no note states story position or ledger state as present fact where it would steer wrongly (story unwritten).
- Read-only: this log is the only file written. It was written in one batch after all files were read.

## Passed checks

- Index agreement: every MEMORY.md line points at an existing file and every file is listed (area-maker 8 of 8, area-scorer 1 of 1, chapter-editor 11 of 11, outline-planner 15 of 15, continuity-checker 5 of 5).
- Forbidden realm vocabulary: case-insensitive Grep of all ten terms over the folder: 0 hits.

## Findings

### HA02-F01, Minor, category 5, STRUCTURAL: no
- `agent-memory/outline-planner/reference_chapter009_draft_lessons.md:19`
- Evidence: "`corin-vale` holds "has not killed" at `B39-L25-KILL-01` (Provisional), in the drift table"
- Wrong: the ledger now reads `B39-L25-KILL-99` (author ruling 2026-10-22, `ledger-character-side/corin-vale.md` lines 19, 194, 697, 985: he has killed before 1.1.1.009). The correction the note tells the planner to plan is already made.
- Also at: line 13 ("both need the Canon Amendment" for Part 35 Area 3.5 and Part 30 row 11; both already carry it: content-density skill line 319, macro-story skill lines 501 and 844).
- Severity: between Major (stale status that steers) and Minor; Minor taken because the planner reads the ledger, which wins, and the note's action is conditional.

### HA02-F02, Minor, category 5, STRUCTURAL: no
- `agent-memory/outline-planner/reference_step0_grounding_checks.md:16`
- Evidence: "The hero files carry a 2026-10-08 note that contractions are lawful in dialogue"
- Wrong: no hero file says so. All eight carry "contractions are categorically prohibited" (for example `aalia.md` line 109, "author-permitted correction, 2026-12-12"). The note would put a false warning in the maker's launch brief.

### HA02-F03, Minor, category 5, STRUCTURAL: no
- `agent-memory/outline-planner/reference_chapter009_confirm_write.md:10`
- Evidence: "Order the coordinator set. (1) Part 30 and Part 35 edits in place ... (4) new Chapter Spec and its registry row"
- Wrong: gives the planner the registry rows, session-log file and Coverage cells with no correction; the sibling `reference_confirm_write_step.md:8` says the planner writes only spec files and the command writes the registry and the session log, as `agents/outline-planner.md` line 312 does.
- Also at: `reference_confirm_write_step.md:22` (lane 3 write includes the registry, same file as the correction).
- Severity: Minor because the agent definition and the sibling correction both state the right lane.

### HA02-F04, Minor, category 5, STRUCTURAL: no
- `agent-memory/chapter-editor/reference_chapter_007_pass_lessons.md:25`
- Evidence: "Earlier-Chapter echoes** to Grep against the written Chapters: "no apology in it and no scorn" (Ch 004)"
- Wrong: states unwritten Chapter text as present; the 2026-12-12 correction of the 005/006/008/001-P2 notes did not reach these.
- Also at: same file line 11 ("Chapters 001 and 004 use it"); `reference_chapter_009_pass_lessons.md:13,14,21`; `reference_chapter_005_pass_lessons.md:21` (Ch.003 callbacks); `continuity-checker/reference_gate1-audit-method.md:28` ("Chapter 003 gives its runner a level string").

### HA02-F05, Minor, category 5, STRUCTURAL: no
- `agent-memory/continuity-checker/reference_gate1-audit-method.md:29`
- Evidence: "an echo of a Tier A or B name, such as Edric/Edran or Gareth/Garth, is a recorded name note"
- Wrong: the cited precedent is not there. `ledger-character-side/_tier-d.md` has no "Edran" and no echo note; line 140 only says the names "stand as the author approved them".

### HA02-F06, Minor, category 5, STRUCTURAL: no
- `agent-memory/outline-planner/reference_proposal_drafting_tricks.md:12`
- Evidence: "a top-level `archive` folder exists"
- Wrong: `E:\Code\saga-repo\archive` does not exist.

### HA02-F07, Minor, category 5, STRUCTURAL: no
- `agent-memory/chapter-editor/reference_word_count_and_band.md:20`
- Evidence: "(`parse_spec_areas`, about line 318)"
- Wrong: in `tools/chapter_builder.py` the function is at line 361 (stretch test line 381). The behavior described is still correct.
- Also at: line 16 ("`measure_whole`, line 386"; now 424, `#` skip at 455).

### HA02-F08, Info, category 5, STRUCTURAL: no
- `agent-memory/continuity-checker/reference_gate1-audit-method.md:22`
- Evidence: "new check tokens such as `Part 44|Check #23|23-check`"
- Gate 1 is 24 checks now. It is only a search example, so it steers little.

### HA02-F09, Info, category 5, STRUCTURAL: no
- `agent-memory/continuity-checker/MEMORY.md:3`
- Evidence: "Keep this to the index plus at most five short files."
- The five files are long (the Gate 2 lessons and spec method especially) and carry chapter-specific history, which `agents/continuity-checker.md` says belongs elsewhere; the outline-planner notes do the same against its "Chapter facts are not kept here" (root of F01 and F02).

## Files read

READ IN FULL: agent-memory/area-maker/MEMORY.md (9)
READ IN FULL: agent-memory/area-maker/feedback_handoff_refresh_after_edit_pass.md (19)
READ IN FULL: agent-memory/area-maker/feedback_draft_self_checks.md (30)
READ IN FULL: agent-memory/area-maker/reference_counting_without_shell.md (28)
READ IN FULL: agent-memory/area-maker/feedback_directness_rule.md (17)
READ IN FULL: agent-memory/area-maker/feedback_pilot_style_chapter_lessons.md (22)
READ IN FULL: agent-memory/area-maker/feedback_revision_retrofit_method.md (18)
READ IN FULL: agent-memory/area-maker/feedback_chapter_mode_lessons.md (32)
READ IN FULL: agent-memory/area-maker/reference_tier_d_picking_recipe.md (18)
READ IN FULL: agent-memory/area-scorer/MEMORY.md (1)
READ IN FULL: agent-memory/area-scorer/reference_word_count_and_lookups.md (81)
READ IN FULL: agent-memory/chapter-editor/MEMORY.md (11)
READ IN FULL: agent-memory/chapter-editor/reference_fault_classes_and_fixes.md (22)
READ IN FULL: agent-memory/chapter-editor/reference_word_count_and_band.md (20)
READ IN FULL: agent-memory/chapter-editor/feedback_directness_rule.md (19)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_005_pass_lessons.md (28)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_006_pass_lessons.md (29)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_007_pass_lessons.md (38)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_008_pass_lessons.md (33)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_009_pass_lessons.md (27)
READ IN FULL: agent-memory/chapter-editor/reference_chapter_001_part2_pass_lessons.md (24)
READ IN FULL: agent-memory/chapter-editor/reference_gate1_fix_loop_lessons.md (23)
READ IN FULL: agent-memory/chapter-editor/reference_recast_and_sweep_playbook.md (19)
READ IN FULL: agent-memory/outline-planner/MEMORY.md (20)
READ IN FULL: agent-memory/outline-planner/reference_ledger_lookups.md (19)
READ IN FULL: agent-memory/outline-planner/reference_light_amendment_after_chat_rulings.md (20)
READ IN FULL: agent-memory/outline-planner/reference_chapter008_draft_lessons.md (16)
READ IN FULL: agent-memory/outline-planner/reference_light_audit_fail_fixes.md (10)
READ IN FULL: agent-memory/outline-planner/reference_chapter009_draft_lessons.md (21)
READ IN FULL: agent-memory/outline-planner/reference_chapter009_confirm_write.md (15)
READ IN FULL: agent-memory/outline-planner/feedback_level_mention_ask.md (12)
READ IN FULL: agent-memory/outline-planner/reference_spec_lookups.md (33)
READ IN FULL: agent-memory/outline-planner/feedback_chapter_spec_draft_checks.md (56)
READ IN FULL: agent-memory/outline-planner/reference_proposal_drafting_tricks.md (18)
READ IN FULL: agent-memory/outline-planner/reference_part45_situation_line.md (18)
READ IN FULL: agent-memory/outline-planner/reference_step0_grounding_checks.md (26)
READ IN FULL: agent-memory/outline-planner/reference_area_plan_checklist.md (22)
READ IN FULL: agent-memory/outline-planner/reference_confirm_write_step.md (24)
READ IN FULL: agent-memory/outline-planner/reference_gate2_sync_precedent.md (24)
READ IN FULL: agent-memory/continuity-checker/MEMORY.md (9)
READ IN FULL: agent-memory/continuity-checker/reference_no-shell-recipes.md (24)
READ IN FULL: agent-memory/continuity-checker/reference_ccia-amendment-propagation.md (20)
READ IN FULL: agent-memory/continuity-checker/reference_gate2-ledger-write-lessons.md (70)
READ IN FULL: agent-memory/continuity-checker/reference_gate1-audit-method.md (41)
READ IN FULL: agent-memory/continuity-checker/reference_spec-method.md (34)

Also read: the protocol and base protocol, guardrails `_index.md`, canon-scorecard, prohibited-creative-acts, plan-then-auto-execution, authorized-scripts-only; targeted passages elsewhere to verify references. NOT READ: none.

COUNTS: Critical 0, Major 0, Minor 7, Info 2.
