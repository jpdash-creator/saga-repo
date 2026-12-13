# /run-canon-audit 2026-12-13 (second run), instance HA01 log

- Instance: HA01
- Lane: Harness: agents and tooling (base protocol section 5 G)
- Categories: 5 (agent files) and 6 (tools, settings, temp and loose files)
- Date: 2026-12-13
- Mode: read-only. The only file written is this log.
- File group A (read in full, `.claude/agents/`): area-maker.md, area-scorer.md, chapter-editor.md, continuity-checker.md, outline-planner.md
- File group B: `.claude/settings.local.json` (in full); leftovers identified from first lines only (`.claude/temp/` loose files other than the excluded ones, `.claude/scheduled_tasks.lock`, `.claude/tools/.gitignore`, `.claude/tools/requirements.txt`)
- Disclosure: the first-run HA01 header was read with a 40-line limit, which reached lines 32 to 40 (the list of checks made on area-maker.md, no finding text). Nothing else of that log was read.
- Status: complete.

## Files

READ IN FULL: .claude/agents/area-maker.md (514 lines)
READ IN FULL: .claude/agents/area-scorer.md (253 lines)
READ IN FULL: .claude/agents/chapter-editor.md (175 lines)
READ IN FULL: .claude/agents/continuity-checker.md (779 lines, two pages)
READ IN FULL: .claude/agents/outline-planner.md (764 lines, two pages)
READ IN FULL: .claude/settings.local.json (8 lines): parses as read; `allow` is empty; one env value (subagent cap 75); no secret; no `settings.json` present.
READ (identification): .claude/temp/prose-facts.md, .claude/temp/prose-facts-decisions.md (first 6 lines each)
READ: .claude/tools/requirements.txt (names the six authorized scripts, agrees with the guardrail), .claude/tools/.gitignore (`__pycache__/`)
NOT AUDITED by rule: .claude/scheduled_tasks.lock (`*.lock`; opened once, one line, no secret), .claude/temp/canon-fix/, .claude/temp/audit2-protocol.md

Also read for the checks: guardrails `_index.md`, canon-scorecard, plan-then-auto-execution, authorized-scripts-only, prohibited-creative-acts, audit-gate-law, forced-read-discipline, content-density-law (all in full); command-law, story-spec-law, ledger-update-law, side-character index (passages); Parts 35, 38, 42 (passages).

Checks run on the five agents: frontmatter (model claude-sonnet-5-5, effort max, project memory: all five agree with the plan-then-auto guardrail; no agent lists Bash or AskUserQuestion); tool list against the body; memory-note paths named by the agents (all present); a spread of cited Rules in Parts 19, 28, 29, 36, 38, 39, 40, 41, 43 located by heading or Grep (every one looked up resolves; not every citation in the five files was looked up); forbidden realm vocabulary over `agents/` and the two temp files (no hit).

## Findings

### HA01-F01 | Major | category 5 | STRUCTURAL: yes
- File: `.claude/agents/outline-planner.md:741`
- Evidence: "Flag a Named Move name to the Gate 1 checker, who runs `manual_ledger_query.py find-name`"
- Wrong: the Gate 1 checker has no shell (its tools are Read, Write, Edit, Grep, Glob, SendMessage; authorized-scripts guardrail lines 62 to 65: no specialist agent has Bash). No command file runs `find-name` (Grep of `commands/` for `manual_ledger_query`: only run-canon-audit.md:32, `validate`). Part 42 Rule 42.12.6.1 requires a new name to be compared through that lookup, and Rule 42.10.11.2 makes it the reader of the retired-name list; as wired, nobody runs it. continuity-checker.md:309-311 tells Check #17(b) to "scan the register" only, not the Manual Ledger or `names.json`.
- Also at: `.claude/agent-memory/outline-planner/reference_ledger_lookups.md:8` ("ask the Gate 1 checker to run the tool"); Rule 42.10.9.3 `validate` after a Gate 2 Manual Ledger write has no runner in any command either.
- Severity: Major (an agent instruction that cannot be followed; a canon check silently skipped).

### HA01-F02 | Major | category 5 | STRUCTURAL: yes
- File: `.claude/agents/outline-planner.md:582`
- Evidence: "one of the three size targets (1,600, 1,800 or 2,000 words)"
- Wrong: Part 38 Rule 2.3.9 (spec-story-specification-law SKILL.md:376, Canon Amendment 2026-12-12) gives a `whole` Chapter (the default build mode) the author's standing figure: 3,000 words per Area block with `Budget stretch: up to 0.72 of target` on every block, unless the author states another. No agent file names it (Grep "3,000", "standing figure": none). The planner that builds whole-mode Chapter Specs would draft 1,600 to 2,000 targets with no stretch; the checker's light spec audit would read a compliant 3,000 spec as a schema failure.
- Also at: outline-planner.md:86-89, 126, 572-573 and 673-675; continuity-checker.md:687 ("every Area carries its size target (1,600, 1,800 or 2,000 words)"); area-maker.md:74. The same figure is absent from `commands/` and `guardrails/` (Grep: none). The existing Chapter Spec 1.1.1.004 carries 3,000 per block (lines 164, 244, 324).

### HA01-F03 | Minor | category 5 | STRUCTURAL: yes
- File: `.claude/agents/continuity-checker.md:593` (Post-Write Ledger Update duties, lines 552 to 645)
- Evidence: "the same instance enters each named item the Area wrote as a row"
- Wrong: the list of Gate 2 writes omits the Manual Ledger writes that ledger-update-law lines 117 to 123 require (`first_area` of a manual-borne move's CSV row, the pointer row of a first-written manual title, `character-kits.csv` and `characters.csv`). Grep of the agent file for `first_area`: none.
- Severity: Minor, not Major, because the agent is told to work under that guardrail, which states the duty.

### HA01-F04 | Minor | category 5 | STRUCTURAL: yes
- File: `.claude/agents/continuity-checker.md:255`
- Evidence: "A named person with no level shown, a combatant whose level is not known by the first blow"
- Wrong: pre-Level-Once wording kept as a Major FAIL line ahead of the amendment that supersedes it (lines 258 to 263); the audit gate law reads "no level ever shown". An agent reading the first sentence alone would FAIL a lawfully unrestated level.
- Also at: `.claude/agents/outline-planner.md:655` ("A person with no level or no reveal route is an open item"), and the same line says every Area Plan lists levels while the Area Plan block (lines 215 to 231) has no such field.

### HA01-F05 | Minor | category 5 | STRUCTURAL: yes
- File: `.claude/agents/area-scorer.md:203`
- Evidence: "Over the whole Chapter you also add the Chapter-level Voice and Variety block"
- Wrong: Part 35 Area 4.4 (narration-content-density-law SKILL.md:498) says the block is produced for each Area and "The Chapter-level and Section-close blocks do not include it"; `next-chapter.md` asks only for the 4.2 aggregate block. (The whole-built form at lines 184 to 185 is lawful.)

### HA01-F06 | Minor | category 5 | STRUCTURAL: yes
- File: `.claude/agents/continuity-checker.md:764`
- Evidence: "Subtract the date line (6 tokens), each `---` (1) and each `* * *` (3)"
- Wrong: the whole-file count pattern of the same line also counts each `<!-- AREA NN -->` marker (4 tokens), which the recipe does not subtract; markers are not words. Bounded by the reconciliation with `measure`.

### HA01-F07 | Minor | category 5 | STRUCTURAL: yes
- File: `.claude/agents/outline-planner.md:527`
- Evidence: "the entry goes to the author with its own `[CONFIRM SPEC]` prompt and the you write it at that confirm"
- Wrong: garbled sentence left by a text replacement (lines 526 to 527).

### HA01-F08 | Minor | category 6 | STRUCTURAL: no
- File: `.claude/temp/prose-facts.md:1`
- Evidence: "# Facts first set down in the deleted chapter prose"
- Wrong: leftover working file of the clean-slate pass in `temp/`; no command, agent, guardrail or skill names it.
- Also at: `.claude/temp/prose-facts-decisions.md:1`.

## FOR ANOTHER INSTANCE
- Commands (HC): no command runs `find-name` for a new Named Move or `validate` after a Gate 2 Manual Ledger write (Part 42 Rules 42.12.6.1, 42.10.9.3); `next-area.md` shows no Manual Ledger `first_area` step (see F01, F03).
- Commands (HC) and guardrails (CG01): the Part 38 Rule 2.3.9 standing figure of 3,000 words is named in neither `commands/` nor `guardrails/` (see F02).
- Agent memory (HA02): `agent-memory/outline-planner/reference_ledger_lookups.md:8` (see F01); `agent-memory/continuity-checker/reference_spec-method.md:30` mentions `prose-facts` (line not judged here).

## Summary

Counts: Critical 0, Major 2, Minor 6, Info 0. Nothing in the file group is unread.
Shared files: nothing written but this log; no SendMessage sent.
