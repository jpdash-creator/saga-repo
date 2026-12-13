# Canon fix verification, instance VF02 (2026-12-13)

Logs checked: `2026-12-12_run-canon-audit_` HA01, HA02, HA03, HA04, HC01, HC02. Read-only: this log is the only file written. No script was run.

HA02 printed its 11 Info bullets without ids. They are numbered here HA02-I01 to HA02-I11 in the order printed (I01-I02 batch 1, I03-I05 batch 2, I06-I11 batch 3). "FOR ANOTHER INSTANCE" lines are not findings of these logs and are not counted.

## Count table

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | 0 | 3 | 39 | 18 | 60 |
| BY-RULING | 0 | 0 | 0 | 3 | 3 |
| OPEN | 0 | 0 | 2 | 12 | 14 |
| NEW | 0 | 0 | 0 | 0 | 0 |
| All | 0 | 3 | 41 | 33 | 77 |

## OPEN

### HA02-F07 | OPEN | Minor
- File: `.claude/agent-memory/outline-planner/reference_confirm_write_step.md:8`
- Current text: "(5) registry rows (Section and Novel-Part Coverage refreshed, new Chapter row), (6) session log. The registry `_index.md` is the planner's to edit at this step; ledgers are not."
- Why open: half fixed. D26 lets the Outline Planner write the spec file only. Part 38 (`spec-story-specification-law/SKILL.md:839`) and `guardrail-story-spec-law.md:46` give the registry row and the session-log line to the orchestrating command. Also at `reference_gate2_sync_precedent.md:12` and `:18`, which still record the planner doing the Gate 2 sync and registry rows (`SKILL.md:840` gives that sync to the Gate 2 ledger instance).
- To close: say that the command writes the registry rows and the session-log line, and mark the Gate 2 sync record as history.

### HA04-F03 | OPEN | Minor
- File: `.claude/tools/saga_image_creator.py:568-569` (inside `build_phase_prompt`)
- Current text: "The AI calls this, presents the result to the user via AskUserQuestion, / and the user confirms or edits before the API is called."
- Why open: half fixed. The header lines 9, 19 and 27 are corrected; this docstring, named in the finding, is not. Both commands pass `--prompt`, so no AI calls the function.
- To close: reword it as the fallback used when the script is run by hand with no `--prompt`.

### HA01-F12 | OPEN | Info
- `.claude/agents/outline-planner.md:659`: "ask through `AskUserQuestion` whether their power level is to be mentioned in this Chapter". The planner holds no such tool.
- To close: "supply the question for the command to ask".

### HA02-I01 | OPEN | Info
- `.claude/agent-memory/area-maker/reference_tier_d_picking_recipe.md:14`: "**Why:** the picking step is mandatory at Gate 1 and was the slowest part of Area 02." still splits steps 5 and 6.
- To close: move the Why line below step 7.

### HA02-I03 | OPEN | Info
- `.claude/agent-memory/chapter-editor/reference_chapter_008_pass_lessons.md:13`: "breath as a time unit (kept only spec-planned: Bison's face \"for the length of a breath\"...)". The phrase is a listed Directness fault in the sibling note.
- To close: add that this decision predates the Directness rule of 2026-11-01.

### HA02-I07 | OPEN | Info
- `.claude/agent-memory/continuity-checker/reference_gate2-ledger-write-lessons.md` is 70 lines of very long paragraphs, though the folder is limited to short files; `MEMORY.md` index lines in two folders run past the line guide.
- To close: trim the note and the index lines.

### HA02-I09 | OPEN | Info
- `.claude/agent-memory/continuity-checker/reference_spec-method.md:26`: a local account path `C:\Users\SHINY\.claude\projects\...` in a committed note.
- To close: replace it with "the Claude session transcripts".

### HA02-I11 | OPEN | Info
- `.claude/agent-memory/outline-planner/reference_gate2_sync_precedent.md:8`: "Chapter Specs 001 to 004 all kept their version at COMPLETED". The specs are no longer COMPLETED.
- To close: mark it as the state before the reset of 2026-12-11.

### HA03-I01 | OPEN | Info
- `.claude/tools/manual_ledger_query.py:41`: `import io` still unused.
- To close: delete the line.

### HA03-I03 | OPEN | Info
- `.claude/tools/reset_story.py:6`: "python reset_story.py                    # [HARD RESET] -- the full wipe". The script still has no gate of its own; every protection is in the command text.
- To close: none needed unless the author wants a script-side confirmation.

### HA03-I04 | OPEN | Info
- `.claude/tools/reset_story.py:344-345` (`if DRY_RUN: continue`) still gives no preview of the folder prune, and `:590-592` still counts any changed ledger file as "cleaned".
- To close: report the prunable folders in the dry run and count date-only refreshes apart.

### HA04-F04 | OPEN | Info
- Dead names remain: `area_md_creator.py:72` `import re`; `saga_image_creator.py:35` `import io` and `:40` `Path`; `chapter_builder.py:111` `_AREA_MD_RE`; `area_docx_creator.py:135-138, 150, 153, 213, 323`.
- To close: delete them.

### HA04-F05 | OPEN | Info
- `.claude/tools/area_docx_creator.py:408` `width=Inches(4.5)` against a 4.25 in text block; `:19` still says "full-width". The width agrees with Part 2 Rule 6.3.1b.
- To close: only by an author change to the rule.

### HA04-F06 | OPEN | Info
- `.claude/tools/area_docx_creator.py:1376` and `:1406`: the stale test of `assemble` still reads the times of `area-NN.docx` files only, while the Chapter text is built from the `.md` files.
- To close: include the `area-NN.md` times.

## NEW

None found.

## CLOSED and BY-RULING

HA01
- F01 CLOSED (missing note no longer named)
- F02 CLOSED (skill counts read 43 Parts and one reference skill in 44 folders)
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED (next-section and area-scorer now follow the override persistence rule)
- F06 CLOSED
- F07 CLOSED (guardrail headers and docs page read five agents)
- F08 CLOSED
- F09 CLOSED (Checks #23 and #24 apply to the rewritten Chapters 001 to 005)
- F10 CLOSED
- F11 CLOSED (planner has Edit)
- F13 CLOSED (nothing is grandfathered)
- F14 CLOSED (D32; allow list empty)
- F15 CLOSED
- F16 CLOSED (D30; no stackdump)
- F17 CLOSED (D30; patch and verification folder gone)
- F18 BY-RULING (D4; the prose-facts files are not to be touched)
- F19 CLOSED
- F20 CLOSED

HA02
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED (sums marked historical)
- F05 CLOSED
- F06 CLOSED
- F08 CLOSED
- F09 CLOSED
- I02 CLOSED (observation, no defect)
- I04 CLOSED (observation, no defect)
- I05 CLOSED (observation, no defect)
- I06 CLOSED (stale example reworded)
- I08 CLOSED (observation, no defect)
- I10 CLOSED (line figures updated; drift of a few lines, which the note warns of)

HA03
- F01 CLOSED (Part 42, lines 1008 and 1013, now names every clause `validate` does not run; the tool's closing line is unchanged and the Part says so)
- F02 CLOSED
- F03 CLOSED (docstring, Part 42 Rule 42.10.10.4 and the ledger index agree)
- F04 CLOSED (plan references after "Spec" are not counted; hard-reset.md states the same pattern)
- I02 CLOSED

HA04
- F01 CLOSED
- F02 CLOSED (`_strip_front` skips the header block)

HC01
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED (D12; `chapter_builder.py check`)
- F06 CLOSED (stop condition 5)
- F07 CLOSED
- F08 CLOSED
- I01 CLOSED (D15; Chapter 1.1.1.001 reads `Build mode: whole`)

HC02
- F01 CLOSED (D13)
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED (the rename route of a whole-built Chapter is left OPEN-AUTHOR, D78)
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 CLOSED
- F11 BY-RULING (D40; question FK02-Q3, the restated copies are kept and were amended with D5 and D6)
- F12 CLOSED (the leftover words "a sixth continuity-checker agent" in the calibration step stand by D93)
- F13 BY-RULING (D74)
- F14 CLOSED
