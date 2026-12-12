# /run-canon-audit 2026-12-12: instance HC01 log

- Instance: HC01
- Lane: Harness: commands (protocol section F)
- Category: 4 (Commands)
- Date: 2026-12-12
- Mode: read-only. This file is the only file HC01 writes.

## File group (each to be read in full, under `E:\Code\saga-repo\.claude\commands\`)

1. chapter-spec.md
2. section-spec.md
3. part-spec.md
4. next-area.md
5. create-chapter.md
6. start-story.md
7. next-chapter.md
8. next-part.md
9. next-section.md

HC02 owns the other 39 command files and the command-number table for the whole folder.

## Lane guardrails to read

guardrails/_index.md; audit/guardrail-canon-scorecard.md; commands/guardrail-command-law.md; commands/guardrail-deprecated-commands.md; commands/guardrail-plan-then-auto-execution.md; tools/guardrail-authorized-scripts-only.md; authority/guardrail-prohibited-creative-acts.md.

## Lane guardrails read (in full)

READ IN FULL: .claude/guardrails/_index.md (138 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-canon-scorecard.md (87 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-command-law.md (195 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-deprecated-commands.md (60 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-plan-then-auto-execution.md (142 lines)
READ IN FULL: .claude/guardrails/tools/guardrail-authorized-scripts-only.md (83 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-prohibited-creative-acts.md (47 lines)

## Scope notes for the author (not findings of my group)

- guardrails/_index.md line 87 reads "commands C-1 to C-43 with C-5, C-11 and C-12 vacant" and
  guardrail-deprecated-commands.md "The command set" omits /clean-slate; guardrail-command-law.md carries
  Command C-44 `/clean-slate`. That is a guardrail-lane count (CG01), noted under FOR ANOTHER INSTANCE.

## Progress by file

### 1. chapter-spec.md

Checks made: every guardrail path named (story-spec-law, plan-then-auto-execution, consolidated-skill-reading,
authorized-scripts-only, level-once, entity-naming-law) exists; skills named (spec-story-specification-law,
narration-novel-thematic-law, narration-content-density-law, narration-novel-creative-flexibility-law) exist among
the 44 skill folders; agents named (outline-planner, continuity-checker, area-scorer, area-maker) exist; commands
named (/section-spec C-40, /part-spec C-41, /chapter-spec C-39, /start-story, /next-section, /next-part,
/next-chapter, /next-phase, /next-area, /create-chapter, /redraft-area, /redraft-chapter, /status, /timeline,
/threads, /chapter-summary) exist; command code C-39 agrees with guardrail-command-law.md. No script is called.
Part 38 Rule citations verified by Grep against the Part 38 rule inventory (all cited rules 1.2.2, 1.3.2, 1.4.2,
1.5.1, 2.2.1, 2.3.1 to 2.3.10, 2.4.1 to 2.4.12, 3.1.2, 3.2.4, 3.3.2, 3.4.1, 3.5.2, 3.6.1, 3.7.1, 4.1.1, 4.2.2,
4.2.4, 4.2.5, 6.1.1, 7.2.2, 9.1.1 to 9.10.2, 10.3.1, 11.3.2, 11.3.4, 11.4.1, 11.4.3, 11.5.2, 11.7.2, 38.13,
38.2.2a.1 exist and say what is claimed: 7.2.2 retire-only-explicitly, 11.7.2 substantial list, 9.2.1 build
order, 2.4.10 Fight and Situation line). Part 39 Rules 39.23.1.5, 39.46.2.3, 39.46.2.5; Part 40 Rules 40.7.5.1,
40.6.2.2; Part 36 Rule 27.3.1 and Area 13; Part 2 Rules P2-Area-6 and P2-Area-7; Part 28 Rules 20.8.2, 20.8.7,
20.9 and Area 20.4 all exist. Template sections 1 to 7 match the Part 38 template. Confirm tokens, one-open-prompt
rule, Plan Mode and Auto Mode wording, parallel launch wording and the authorized-scripts statement (spec files by
ordinary Write/Edit) agree with guardrail-command-law.md, guardrail-plan-then-auto-execution.md and
guardrail-authorized-scripts-only.md. Forbidden realm vocabulary: Grep of the file, no hit (checked at the end for
the whole group).
Cross-checks owed to later files: line 273 says the collective code is written "(/create-chapter or /next-area
Step 0)"; line 466 says the "nothing further to steer" options are "the same as in /section-spec"; lines 607-608
say "/next-chapter never advances unless the prior Chapter's spec is COMPLETED". (Resolved below, file by file.)
FINDINGS: none so far.
READ IN FULL: .claude/commands/chapter-spec.md (632 lines)

### 2. section-spec.md

Checks made: command code C-40 agrees with guardrail-command-law.md; skills named (spec-story-specification-law,
narration-novel-macro-story-law, narration-novel-book-structure-law, narration-novel-creative-flexibility-law,
narration-novel-thematic-law) exist; guardrails named (story-spec-law, plan-then-auto-execution,
consolidated-skill-reading, authorized-scripts-only, locked-vs-negotiable-canon, plain-language) exist; agents named
(outline-planner, continuity-checker, area-scorer, area-maker) exist; commands named (/next-section, /start-story,
/part-spec, /chapter-spec, /next-area, /next-phase, /status, /timeline, /threads, /revise-area, /hard-reset) exist.
Script arguments `--phase-epigraph-file` and `--section-epigraph-file` verified in area_docx_creator.py (lines 1517,
1520), area_md_creator.py (412, 415) and chapter_builder.py (500, 502). Part 30 holds an Epigraph line (line 115-117).
Part 38 Rules cited (9.1.1, 9.1.4, 9.2.2, 9.2.3, 9.3.4, 9.4.1, 9.4.2, 9.4.4, 9.5.1 to 9.5.4, 9.6.1 to 9.6.5, 9.7.1,
9.7.3, 9.7.4, 9.8.1 to 9.8.3, 9.9.2 to 9.9.4, 9.10.2, 10.1.1, 10.1.2, 10.2.1, 10.3.1 to 10.3.3, 10.3.8, 10.3.9,
10.4.2, 10.4.3, 10.5.1, 10.6.2, 1.2.2, 1.3.2, 1.4.2, 2.3.2, 2.3.6, 3.2.2, 3.2.3, 3.4.1, 3.5.2, 4.1.2, 4.2.4, 7.2.2)
exist. Part 28 Rules 18.4.1 to 18.4.3, 19.4, 20.8.2, 20.8.7, 20.9 and Area 20.4 exist. The template has blocks 0 to 12
(thirteen), matching the Part 38 Section Spec template. The "nothing further to steer" options match
chapter-spec.md line 466 and Part 38 (part-spec.md checked below). Plan Mode and Auto Mode, one-open-prompt rule,
confirm tokens and parallel launch wording agree with the two guardrails. Spec files written by ordinary
Write/Edit: agrees with guardrail-authorized-scripts-only.md.
Cross-checks owed to later files: lines 240-243 cite /next-section steps 2a, 2b and 2c (checked at next-section.md).

FINDING HC01-F01 (Minor; category 4; STRUCTURAL: no)
- File: .claude/commands/section-spec.md line 613 (also states "the `/next-phase` note says so")
- Evidence: "At the end of Phase 1 `/next-section` is not run for Section 8, and `/next-phase` does not complete it (Rule 9.1.4)."
- What is wrong: Part 38 Rule 9.1.4 (SKILL.md line 781) and Rule 9.7.3 (line 907) say the opposite: "`/next-phase` also
  closes the Phase's last Section ... asks the three completion confirmations once each, in the order Chapter, then
  Novel-Part, then Section", and Rule 11.7.1 says the same. commands/next-phase.md line 13 agrees with the skill
  ("This command closes Section 8 itself ... A completion the author already made with `/part-spec complete` or
  `/section-spec complete` is not asked again"). So section-spec.md cites Rule 9.1.4 for a statement that rule
  contradicts, and the "/next-phase note says so" claim is false. Why Minor and not Major: both routes reach the same
  final state (the author may run the two complete flows first and /next-phase then skips them), the event is eight
  Sections away, and nothing is lost or written wrongly.
- Also at: .claude/commands/part-spec.md lines 505 to 509 ("At the end of Phase 1 no boundary command completes
  Section 8's last Novel-Part Spec: `/next-phase` does not (Part 38 Rule 9.1.4)" and "the `/next-phase` note says so").
  Also contradicted by guardrails/ledger/guardrail-story-spec-law.md line 4 ("`next-phase` (closes Section 8;
  builds no spec above the Chapter)").
READ IN FULL: .claude/commands/section-spec.md (644 lines)

### 3. part-spec.md

Checks made: command code C-41 agrees with guardrail-command-law.md; skills, guardrails, agents and commands named all
exist (same set as section-spec.md plus /next-chapter, /next-part, /next-phase); no script is called. Part 38 Rules
cited (38.9, 38.11, 9.1.1, 9.1.4, 9.2.2, 9.2.3, 9.3.2, 9.3.3, 9.3.4, 9.4.1, 9.4.2, 9.4.4, 9.4.5, 9.5.1 to 9.5.4,
9.6.1 to 9.6.5, 9.7.3, 9.7.4, 9.8.1 to 9.8.3, 9.9.2 to 9.9.4, 9.10.2, 10.3.1, 10.6.2, 11.1.1, 11.1.2, 11.2.1, 11.3.2
to 11.3.5, 11.3.7, 11.4.2, 11.4.3, 11.5.2, 11.6.1, 11.7.2, 1.2.2, 1.3.2, 1.4.2, 1.5.1, 2.3.6, 3.2.2, 3.2.3, 3.4.1,
3.5.2, 4.1.2, 4.2.4, 7.2.2) exist; Part 28 Rules 18.4.1 to 18.4.3, 19.4, 20.8.2, 20.8.7, 20.9 and Area 20.4 exist;
Part 40 Rules 40.7.5.1 and 40.6.2.2 exist; Part 39 Rule 39.23.1.5 exists. The template has blocks 0 to 11 (twelve),
matching the Part 38 Novel-Part Spec template (headings at SKILL.md lines 1282 to 1366). The "nothing further to
steer" options (line 252) match section-spec.md line 275 and chapter-spec.md line 466. "Part 30 Check 11-2"
(line 262) is the house citation Part 38 itself uses (Part 30 line 274 names Gate 1 Check 11 for calendar
consistency): not a finding. Plan Mode, Auto Mode, confirm tokens, one-open-prompt and parallel launch wording
agree with the guardrails.
FINDINGS: HC01-F01 also shows here (lines 505 to 509); no other.
READ IN FULL: .claude/commands/part-spec.md (532 lines)

### 4. next-area.md

Checks made: command code C-4 agrees with guardrail-command-law.md. Agents named (outline-planner, area-maker,
continuity-checker, area-scorer) exist. Guardrails named (_index, audit-gate-law, plan-then-auto-execution,
story-spec-law, tier0-narrative-quality, ledger-update-law, threshold-consultation, plain-language, level-once,
battle-plausibility, situational-combat-selection, authorized-scripts-only) all exist. Skills named exist.
Commands named (/chapter-spec, /section-spec, /part-spec, /next-chapter, /next-part, /next-section, /next-phase,
/start-story, /create-chapter, /revise-chapter, /redraft-area, /redraft-chapter, /revise-area, /character-behavior)
exist. SCRIPT CALLS checked against the scripts themselves: `area_docx_creator.py write --text-file --output-root
--phase --section --part --chapter --area --phase-name --section-name --novel-part-name --chapter-name --area-name
[--first-of-chapter] [--first-of-phase] [--first-of-section] [--phase-epigraph-file] [--section-epigraph-file]`
(area_docx_creator.py lines 1505 to 1524; area_md_creator.py lines 400 to 419 take the same arguments, as the
command says), the alternates `--phase-epigraph` and `--section-epigraph`, `--overwrite` ("only /revise-area passes
this" matches the script help), and `area_docx_creator.py check --file --expect present` (line 1533 to 1536) all
exist. The script refuses a Phase epigraph on a non-first-of-Phase Area (area_md_creator.py line 284), as the command
says. Rules cited verified: Part 38 Rules 9.1.1, 9.9.2, 6.1.1(b), 6.1.2 to 6.1.4, 9.1.3, 9.5.1, 9.5.2, 3.6.1,
9.4.3, 38.14, 10.3.1; Part 19 Rule 19.1.2.4; Part 39 Rules 39.4.3.1 and 39.4.3.2a; Part 28 Rule 20.8.4; Part 3
Rule 17.3.3 and Area 7.5; Part 2 P2-Area-1, P2-Area-2, Rules 6.4.5 and 7.4.3; Part 35 Area 4.1; Part 37 Thresholds
M-1, M-2, F-1; Part 41 Areas 5, 6, 9. Confirmation tokens, the Gate 1 presentation order, the 3-way Gate 2 split,
the one-Area-per-invocation rule, `[SKIP WRITE]` discard, the whole-built-Chapter refusal and the Build-mode rule
all agree with guardrail-command-law.md, guardrail-plan-then-auto-execution.md and Part 38. The sentence "A
`[REVISE AREA]` send-back goes through `/revise-area`" (line 297) is copied word for word from
guardrail-behavioral-authenticity.md line 123 and guardrail-audit-gate-law.md line 60, so it is not a
command-versus-guardrail disagreement (noted for CG01 below).
Path check: story-memory/cdl2-density-tracking/ does not exist now, which is correct (the command says the scorer
creates it at the Section's first scored Area; area-scorer.md line 63 agrees).
FINDINGS: none charged to this file.
READ IN FULL: .claude/commands/next-area.md (462 lines)

### 5. start-story.md (read in full; its cross-checks against create-chapter.md are completed under file 6)

Checks made: command code C-3 agrees with guardrail-command-law.md. Skills named exist (narration-novel-book-structure-law,
narration-novel-macro-story-law, narration-novel-creative-flexibility-law, spec-story-specification-law); guardrails
named exist; commands named (/section-spec, /part-spec, /chapter-spec, /create-chapter, /next-area, /create-image-phase,
/create-image-section 1 1 (argument-hint `<phase number> <section number>` matches), /hard-reset, /reset-story) exist.
Script/argument check: `python -c "import docx"` is an inline import probe, not a script; requirements.txt line 7
holds `python-docx>=1.1.0` and the install line `pip install -r .claude/tools/requirements.txt` names a file that
exists. `--phase-epigraph-file` and `--section-epigraph-file` exist in area_docx_creator.py, area_md_creator.py and
chapter_builder.py (lines 500 and 502). `--first-of-*` flags exist.
PRESENT-STATE TRACE (specs CONFIRMED, every Area PLANNED, no written file; checked against the registry
`_index.md`, which reads Section 1.1 CONFIRMED v1.10, Novel-Part 1.1.1 CONFIRMED v1.11, 1.1.2 CONFIRMED v1.0,
Chapter 1.1.1.001 to 009 and 1.1.2.001 CONFIRMED, all coverage 0/N):
- Step 0 and 0a: the two icon files exist (projects/novel-starward-saga/phase-1/phase-icon.png and
  phase-1/section-1/section-icon.png); step 1 finds no area-NN file. The command can start.
- Step 4 "A link that already exists is revised, never rebuilt blind" covers a CONFIRMED chain: section-spec.md and
  chapter-spec.md both say `build` over an existing spec runs as `revise`, and Part 38 Rule 9.2.1 says "If a link
  already stands (built ahead ... or kept through a reset ...), the command revises it, top-down". The chain rule
  (Rule 9.1.1) is satisfied at every step because each link is CONFIRMED before the next is revised. No
  self-contradiction at this point.
- Chapter 1.1.1.001's header reads `Build mode: by-area` (chapter-001-spec.md line 37), so step 5 takes the Area path
  (`/next-area`), not `/create-chapter`. next-area.md has no refusal for a by-area Chapter. The Area path is
  therefore the live path, which makes findings F02 and F03 below matter now.
- Epigraphs: Part 30 line 115 holds a Phase epigraph text, so both lines exist for step 6.
- Verified true: "Phase Day 1 is Year 1247, Ilovany, Orvil, Day 1 ... the third weekday" (worlds-calendar-law
  lines 3, 77, 146).

FINDING HC01-F02 (Minor; category 4; STRUCTURAL: no)
- File: .claude/commands/start-story.md lines 129 to 138 (step 5 "Area path" and step 6)
- Evidence: step 5: "Invoke **outline-planner** to plan Area 1 (the opening Area of Chapter 1)"; step 6: "Proceed exactly as
  `/next-area` from step 0 onward (the consultation, then draft".
- What is wrong: read in order, start-story plans Area 1 (step 5) before the consultation (step 6), and then runs
  next-area from step 0, which plans a second time at its own Step 1. next-area.md line 156 says "Never parallelized,
  ever: consultation answers precede the finalized plan; the plan precedes drafting", and next-area Step 0 is the
  Plan Mode of the Area. The two commands disagree on the order, on the path that Chapter 001's by-area Build mode
  makes live. Why Minor and not Major: step 6 says "exactly as /next-area from step 0 onward", which a careful
  executor will follow, so the extra planner call is the only harm.

FINDING HC01-F03 (Minor; category 4; STRUCTURAL: no)
- File: .claude/commands/start-story.md lines 116 to 119 and 195 to 196 (the [SKIP SPEC] description)
- Evidence: "the drafted spec is saved as `DRAFT` by its own command"; failure section: "the spec is saved `DRAFT`".
- What is wrong: with every link already CONFIRMED (the present state) each link goes through its `revise` flow, and
  chapter-spec.md line 557, section-spec.md line 343 and part-spec.md line 330 save a skipped revise as
  `AMENDED-PENDING-RECONFIRM` (Part 38 Rule 3.5.2), not `DRAFT`; start-story's text then says the next run "takes the
  saved `DRAFT` through the revise path". The end effect is the same (the chain stops at that level, the command is run
  again), so the wording only misdescribes the status the author will see in the registry. Minor.

FINDING HC01-F04 (Minor; category 4; STRUCTURAL: no)
- File: .claude/commands/start-story.md lines 8 to 9 and 35 to 36, and 193 (Failure/abort)
- Evidence: "Confirm `projects/novel-starward-saga/phase-1/` has no `area-NN.docx` or `area-NN.md` file anywhere under it".
- What is wrong: the default writer for a new Chapter Spec is `/create-chapter` (step 5), which writes no Area file
  (guardrail-command-law.md Hard rules: "They write no Area file: the only output is the Chapter file pair"). After a
  whole-built Chapter 001 exists, step 1 and the "written Areas already exist" failure test still find nothing, so a
  second `/start-story` is not stopped; it would revise and re-confirm three CONFIRMED specs before /create-chapter's
  own refusal (existing file, script `--overwrite` rule) stops it. Minor: the second lawful writer's own checks stop
  the loss of the written Chapter, but the precondition and the failure test do not name the Chapter file pair.
READ IN FULL: .claude/commands/start-story.md (200 lines)

### 6. create-chapter.md

Checks made: command code C-42 agrees with guardrail-command-law.md ("Command C-42, `[CREATE CHAPTER]`"). Agents named
(outline-planner, area-maker "Chapter mode" (area-maker.md has three mentions), chapter-editor (tools Read, Write, Edit,
Grep, Glob, SendMessage, so no Bash, as the command says), continuity-checker, area-scorer) exist. Commands named
(/status, /next-chapter, /start-story, /chapter-spec, /section-spec, /part-spec, /chapter-builder, /redraft-chapter,
/revise-chapter, /revise-area, /next-area, /character-behavior, /create-image-phase, /create-image-section,
/force-ledger-audit) exist; /force-ledger-audit does carry the "incomplete Gate 2" repair (force-ledger-audit.md
line 181). SCRIPT CALLS checked against chapter_builder.py (argparse lines 475 to 505): `measure --mode whole
--spec-file --text-file --phase --section --part --chapter` and `write --mode whole --spec-file --text-file
--output-root --phase --section --part --chapter --chapter-name --phase-name --section-name --novel-part-name
[--first-of-phase] [--first-of-section] [--phase-epigraph-file] [--section-epigraph-file] [--overwrite]` all exist;
the script has exactly two subcommands, measure and write, and `--mode whole` with no `--spec-file` is refused
(line 520), as the command assumes. Spec field labels the stop condition 2 parses (`Build mode:`, `Chapter pacing:`,
`Chapter size target (words):`, `Pacing (planned)`, `Size target`, `Budget stretch:`, `### 5.0`) all exist in the
Part 38 template (SKILL.md lines 174 to 176, 223, 239 to 241). Word band 55% to 60%, 0.55 T to 0.72 T and 72%
stretch agree with guardrails/_index.md, guardrail-authorized-scripts-only.md and Part 38 Rule 2.3.10. Tokens
(`[CONFIRM WRITE]`, `[REVISE CHAPTER]`, `[SKIP WRITE]`), the two mandatory stops (build plan with Cancel, staged text),
the three-lane Gate 2 in one message, one area-maker then one chapter-editor, and "writes no Area file" agree with
guardrail-command-law.md and guardrail-plan-then-auto-execution.md. Part 38 Rules 9.1.1, 9.5.1, 9.5.2, 9.9.2, 9.4.3,
3.6.1, 9.7.2, 38.14 and Part 40 Rule 40.6.2.2, Part 39 Rule 39.23.1.5 and Area 41.4, Part 28 Rules 19.4 and 20.9 and
Part 35 Area 4.1 exist. Cross-checks owed from earlier files, resolved here: chapter-spec.md line 273 ("/create-chapter or
/next-area Step 0" registers the collective code before drafting) is true of both commands; start-story.md step 5
(epigraph files, Build mode whole by default) agrees with create-chapter Step 7; create-chapter stop condition 2
refuses a `by-area` Chapter and points to /next-area, which matches start-story step 5's Area path for Chapter
1.1.1.001 (Build mode by-area).

FINDING HC01-F05 (Minor; category 4; STRUCTURAL: yes, because the fix touches a guardrail or a tool)
- File: .claude/commands/create-chapter.md line 316
- Evidence: "Read the written `.md` and `.docx` back (python-docx, the paragraph list)"
- What is wrong: guardrail-authorized-scripts-only.md says "Exactly six scripts are canon-authorized" and "Creating any
  additional or overlapping script is a Tier 0 Critical Violation". No authorized script reads a whole-built Chapter
  file back: chapter_builder.py has only `measure` and `write`, and `area_docx_creator.py check` reports the Area Title
  Block only (area_docx_creator.py lines 1108 to 1129). So this step can be done only with ad-hoc Python written on the
  spot, and the command names no script for it. The same root cause shows as inline `python -c "import docx"` probes.
  Why Minor and not Critical: the code is read-only, writes no Area, Chapter or ledger file (the guardrail names that as
  its purpose), and the author has run these probes through earlier cycles; the open question for the author is
  whether read-only inline Python falls under "Exactly six scripts". If the author reads it strictly this is Critical.
- Also at: .claude/commands/create-chapter.md line 67 (`python -c "import docx"`); .claude/commands/start-story.md line 27
  (`python -c "import docx"`). Seen outside my group, for another instance: commands/chapter-builder.md line 77
  ("open the `.docx` with python-docx"), the same ad-hoc read-back. (A Grep hit at commands/run-canon-audit.md
  line 32 was checked and is the authorized `manual_ledger_query.py validate` call, not inline Python.)

FINDING HC01-F06 (Minor; category 4; STRUCTURAL: no)
- File: .claude/commands/create-chapter.md lines 38 to 40 and 75 to 77 (Resolve the Chapter; Read set)
- Evidence: "A named Chapter is taken as named." and "the first Chapter of the story has none".
- What is wrong: there is no stop condition for a non-first Chapter whose previous Chapter is not written. The Pre-Area
  Read Mandate of guardrail-command-law.md reads the unit before in full "as written on disk", and /next-area builds
  that in (it reads the last Area of the previous Chapter). /create-chapter's default resolution picks the first
  unbuilt Chapter in story order, but a named Chapter overrides it, so `/create-chapter 5` with Chapter 4 unwritten would
  draft with no previous text and a ledger that lacks Chapter 4's state, and the four stop conditions would all pass.
  Minor: the default path is safe and /next-chapter gates the normal flow.
READ IN FULL: .claude/commands/create-chapter.md (392 lines)

### 7. next-chapter.md

Checks made: command code C-6 agrees with guardrail-command-law.md. Guardrails, skills and agents named exist
(guardrail-plan-then-auto-execution.md, guardrail-story-spec-law.md, spec-story-specification-law,
narration-content-density-law, narration-novel-book-structure-law; outline-planner, area-scorer, continuity-checker);
commands named (/chapter-spec, /create-chapter, /next-area, /next-part, /part-spec, /section-spec, /start-story) exist.
No script is called. Part 38 Rules 9.1.1, 9.1.2, 9.3.3, 9.4.5, 9.5.1, 9.5.2, 9.7.2, 11.3.2, 11.4.3, 11.5.2, 1.2.2, 3.6.1,
7.1.1, 9.9.3, 38.9 exist; Part 2 Rule 6.3.1 and 6.3.1a exist. Agreement with its neighbours: "Never advance with the
prior Chapter's spec not COMPLETED" matches chapter-spec.md lines 607 to 608 (owed cross-check from file 1,
resolved); "the Chapter Spec is already COMPLETED at Gate 2, so this command's completion step only checks it" matches
create-chapter.md step 8 and step 10 and Part 38 Rule 3.6.1; the completion write in one bottom-up step at the new
Chapter's [CONFIRM SPEC] matches chapter-spec.md Step 4 and Part 38 Rule 9.4.4; the "Not yet" stop matches the
`complete` flow. Plan Mode (steps 0 to 3) and Auto Mode (step 4), one confirm prompt at a time and the launch-together
wording agree with guardrail-plan-then-auto-execution.md. The `/next-area` call "with `--first-of-chapter`" names the
writer flag, which exists (area_docx_creator.py line 1513).
FINDINGS: HC01-F03 also shows here (lines 119 to 121 and 140 to 141: "the new spec is saved as `DRAFT`"; in the present
state every Chapter Spec 002 to 009 already exists CONFIRMED, so the build runs as `revise` (line 107 to 109) and a
skipped revise is `AMENDED-PENDING-RECONFIRM`). No other.
READ IN FULL: .claude/commands/next-chapter.md (154 lines)

### 8. next-part.md

Checks made: command code C-7 agrees with guardrail-command-law.md (and C-41 for /part-spec). Guardrails, skills, agents
and commands named exist (guardrail-plan-then-auto-execution.md, guardrail-story-spec-law.md, spec-story-specification-law;
outline-planner, area-scorer, continuity-checker; /part-spec, /chapter-spec, /next-area, /next-chapter, /next-section,
/section-spec). The only script-like argument is `--first-of-chapter` and the novel_part_name pass-through for
`/next-area` (flags `--first-of-chapter` and `--novel-part-name` exist in area_docx_creator.py lines 1509 to 1514).
Part 38 Rules 9.1.1, 9.2.2, 9.2.3, 9.4.2, 9.4.4, 9.4.5, 9.5.1, 9.7.2, 9.7.3, 9.7.4, 9.8.1, 7.1.1, 11.4.3, 11.7.1, 1.2.2,
3.6.1, 4.2.4, 38.13 exist. "Has this Novel-Part finished?" and the yes that also stands for the last Chapter's
confirmation match Part 38 Rule 11.7.1 and part-spec.md `complete`. Plan Mode (steps 0 to 3), Auto Mode (step 4),
one-open-prompt, top-down order, separate question streams and the launch-together list agree with
guardrail-plan-then-auto-execution.md and Part 38 Rule 9.9.3.

FINDING HC01-F07 (Major; category 4; STRUCTURAL: no)
- File: .claude/commands/next-part.md lines 153 to 158 (step 4); the frontmatter description (line 3), lines 40 to 43
  and 64 to 66 repeat the same assumption.
- Evidence: "Run `/next-area` for the new Novel-Part's opening Area, with `--first-of-chapter`".
- What is wrong: step 4 hard-codes `/next-area` as the writer. Since 2026-10-07 the default writer of a new Chapter is
  `/create-chapter` (guardrails/_index.md line 29: "`/create-chapter` (Command C-42, default)"; chapter-spec.md
  line 306: `whole` is the `(Recommended)` default), and next-area.md lines 49 to 52 refuses a Chapter whose Build mode is
  `whole` and is not yet built: "A Chapter whose Build mode is `whole` and that is not yet built is also not written
  here by default: name `/create-chapter`". next-chapter.md step 4 (lines 122 to 131) and start-story.md step 5 branch
  on the Build mode; next-part.md and next-section.md do not. This is not hypothetical: the Chapter this command opens
  next in the story, Chapter 1.1.2.001, reads `**Build mode:** whole` (part-2/chapter-001-spec.md line 52), so step 4
  would be refused by next-area.md after both specs have been revised and confirmed. Why Major: the default path of the
  command ends in a refusal and the author has to start the writer by hand. Nothing is lost (the specs are already
  written at their confirms).
- Also at: .claude/commands/next-section.md lines 45 to 49 and 224 to 232 (step 6: "Run `/next-area` for the new
  Section's opening Area, with `--first-of-section`"), and its description (line 3).
READ IN FULL: .claude/commands/next-part.md (182 lines)

### 9. next-section.md

Checks made: command code C-8 agrees with guardrail-command-law.md (C-39, C-40, C-41 named inside also agree). Guardrails,
skills, agents and commands named exist (guardrail-fcia.md, guardrail-alca.md, guardrail-threshold-consultation.md,
guardrail-plan-then-auto-execution.md, guardrail-story-spec-law.md; narration-novel-macro-story-law Area 2 is "Phase 1
Narrative Arc Map" (SKILL.md line 415); /create-image-phase N and /create-image-section N M match their argument-hints;
/next-phase, /revise-area, /next-area, /section-spec, /part-spec, /chapter-spec exist; agents outline-planner, area-scorer,
continuity-checker exist). Part 38 Rules 3.7.2, 4.2.4, 9.1.1, 9.1.4, 9.2.2, 9.2.3, 9.4.2, 9.4.4, 9.4.5, 9.5.1, 9.7.3,
9.7.4, 9.9.3, 10.4.2, 10.5.1, 10.6.1, 10.1.2, 11.1.2, 11.4.3, 1.2.2, 38.13 exist; Part 39 Rules 39.41.5.2, 39.44.4.1,
39.44.4.2 exist; Part 2 Rules 6.3.1b and 7.2.1a exist. Owed cross-check from section-spec.md lines 240 to 243, resolved:
next-section.md does have steps 2a, 2b and 2c, and states that the Check #21 ledger writes of 2a and the 2b report land
before the Section Spec's light audit. Lines 236 to 238 ("`/next-phase` runs the Section-close reviews and the
completions of Section 8 itself") agree with Part 38 Rules 9.1.4 and 9.7.3 and next-phase.md line 13, and so are the
third authority against section-spec.md line 613 and part-spec.md line 505 (HC01-F01).
FINDINGS: HC01-F07 also shows here (step 6); HC01-F03 also shows here (lines 221 to 223 and 244 to 246).

FINDING HC01-F08 (Minor; category 4; STRUCTURAL: yes, the fix is one clause in a guardrail)
- File: .claude/commands/next-section.md lines 165 to 168 (step 2c)
- Evidence: "this model applies to this one pass only and does not carry to later calls"
- What is wrong: guardrail-plan-then-auto-execution.md lines 63 to 67 ("Author override persistence") says an author-named
  model or effort "is authoritative for that agent from that point forward — every subsequent invocation of that agent
  in the session must carry the override, not silently revert". The command (and agents/area-scorer.md lines 213 to
  214, outside my group) scope the author's model to one pass, which the guardrail does not allow for. The two cannot
  both be followed for the next area-scorer call. Why Minor and not Critical or Major: the command's scoping is
  deliberate and safe (the later calls fall back to the pinned default), and nothing in the story data depends on
  it; the guardrail simply lacks the exception. The author should decide which one stands.
READ IN FULL: .claude/commands/next-section.md (257 lines)

## FINAL CONSOLIDATED RESULT (HC01, 2026-12-12)

FILES: read in full 9 of 9. NOT READ: none.
COUNTS: Critical 0 · Major 1 · Minor 7 · Info 1.
AL-6 (forbidden realm vocabulary): Grep of all ten forbidden terms (case-insensitive) over the whole commands folder, which
holds my nine files: no hit. A second, looser Grep (Nascent, Qi, Immortal, Mahayana, Dao, Golden): no hit.
No clock-based wording (seconds, minutes, interval, sleep, polling) in my nine files.
Command codes: C-39 chapter-spec, C-40 section-spec, C-41 part-spec, C-4 next-area, C-42 create-chapter, C-3 start-story,
C-6 next-chapter, C-7 next-part, C-8 next-section: all agree with guardrail-command-law.md and none is repeated inside the
group (HC02 owns the folder-wide table). Frontmatter: all nine carry `user-invocable: true` and none carries
`disable-model-invocation`, which agrees with guardrail-command-law.md (the flag list there names none of the nine).
Every agent named exists among the five in agents/. Every script call (area_docx_creator.py write and check,
area_md_creator.py write, chapter_builder.py measure and write with --mode whole) matches the scripts' argparse.

### Findings, in order of severity (full text in the file entries above)

- [Major] HC01-F07 next-part.md:153 | the opening-Area step hard-codes `/next-area`; next-area.md:49-52 refuses a Build-mode
  `whole` Chapter and Chapter 1.1.2.001 is `whole` | "Run `/next-area` for the new Novel-Part's opening Area, with `--first-of-chapter`" |
  STRUCTURAL no. Also at next-section.md:224 and 45-49, and both descriptions (line 3).
- [Minor] HC01-F01 section-spec.md:613 | says /next-phase does not complete Section 8; Part 38 Rules 9.1.4, 9.7.3, 11.7.1,
  next-phase.md:13, next-section.md:237-238 and guardrail-story-spec-law.md:4 say it does | "`/next-phase` does not complete it
  (Rule 9.1.4)" | STRUCTURAL no. Also at part-spec.md:505-509.
- [Minor] HC01-F02 start-story.md:129-138 | plans Area 1 before the consultation, then runs next-area from step 0 (which plans
  again); next-area.md:156 puts the consultation first | "Invoke **outline-planner** to plan Area 1" | STRUCTURAL no.
- [Minor] HC01-F03 start-story.md:116-117 | a skipped spec is described as saved `DRAFT`; on the revise path (every link
  exists now) the spec commands save `AMENDED-PENDING-RECONFIRM` | "the drafted spec is saved as `DRAFT` by its own command" |
  STRUCTURAL no. Also at start-story.md:195-196, next-chapter.md:119 and 140-141, next-part.md:150-152 and 173-174,
  next-section.md:221-223 and 244-245.
- [Minor] HC01-F04 start-story.md:35-36 | the fresh-start test looks only for area-NN files, but the default writer
  /create-chapter writes none | "has no `area-NN.docx` or `area-NN.md` file anywhere under it" | STRUCTURAL no.
- [Minor] HC01-F05 create-chapter.md:316 | a Chapter read-back by ad-hoc python-docx; no authorized script reads a Chapter file
  back | "Read the written `.md` and `.docx` back (python-docx, the paragraph list)" | STRUCTURAL yes. Also at
  create-chapter.md:67 and start-story.md:27 (inline `python -c "import docx"`); commands/chapter-builder.md:77 is HC02's.
- [Minor] HC01-F06 create-chapter.md:40 and 76-77 | no stop when a named non-first Chapter has no previous text on disk |
  "A named Chapter is taken as named." | STRUCTURAL no.
- [Minor] HC01-F08 next-section.md:165-168 | the author-named model is scoped to one pass; the guardrail says it persists for the
  agent | "this model applies to this one pass only and does not carry to later calls" | STRUCTURAL yes (one clause in
  guardrail-plan-then-auto-execution.md lines 63-67; also agents/area-scorer.md:213-214).
- [Info] HC01-I01 chapter-001-spec.md:37 | Chapter 1.1.1.001 reads `Build mode: by-area`; every other Chapter Spec reads `whole`.
  So `/start-story` takes its Area path (`/next-area`, step 5 and step 6), not `/create-chapter`, unless the author revises
  Chapter 001 to `whole` first. Rule 2.3.10 of Part 38 names Chapter 001 as a by-area Chapter, so this is by design.

### /start-story from the present state: verdict

It can run. Preflights pass on disk (python-docx is in requirements.txt; both icon files exist; no area-NN file). Every link
of the chain exists and is CONFIRMED, and the command's own paragraph "A link that already exists is revised, never rebuilt
blind" plus chapter-spec.md, section-spec.md and Part 38 Rule 9.2.1 send each link through `revise` top-down with its own
`[CONFIRM SPEC]`; the chain rule (Rule 9.1.1) holds at each step. I found no step that contradicts another step in a way that
stops the run. Three points that the author will meet on the way (F02 the plan-before-consultation order on the Area path,
F03 the DRAFT wording if a spec is skipped, and I01 the by-area Build mode of Chapter 001) are listed above; none blocks.
F04 does not apply to the present state (no Chapter file exists) and matters only for a later re-run.

### FOR ANOTHER INSTANCE

- CG01: guardrails/_index.md line 87 ("commands C-1 to C-43 with C-5, C-11 and C-12 vacant"), guardrail-deprecated-commands.md
  lines 37-46 (command set) and guardrail-plan-then-auto-execution.md lines 14-15 (human-only list) omit `/clean-slate`
  (Command C-44, guardrail-command-law.md line 174).
- CG01 and the Part 44 and Part 45 skill instances: "Applies to future writing only, starting with Chapter 006 ... Chapters
  001 to 005 are left as written" (guardrail-situational-combat-selection.md line 25; guardrail-audit-gate-law.md line 60;
  guardrails/_index.md lines 85 and 116) is stale after the clean slate, because Chapters 001 to 005 are now unwritten. As
  worded, Checks #23 and #24 would treat the rewrite of Chapters 001 to 005 as exempt. The author should rule. Repeated in
  next-area.md:305 and create-chapter.md:239.
- CG01 (Info): the sentence "A `[REVISE AREA]` send-back goes through `/revise-area`" (guardrail-behavioral-authenticity.md
  line 123; guardrail-audit-gate-law.md line 60; copied at next-area.md:297) sits beside guardrail-command-law.md line 86,
  which says the bare gate token returns a pending draft to drafting and `/revise-area` revises a written Area.
- HA (tools): tools/requirements.txt lines 2-4 say "exactly these 5 scripts are canon-authorized" and name five; the guardrail
  and the folder have six (chapter_builder.py is missing from the list).
- HA (loose files): story-memory/grep.exe.stackdump, story-memory/ledger-manuals/grep.exe.stackdump,
  story-memory/ledger-manuals/sh.exe.stackdump; .claude/temp/prose-facts.md, prose-facts-decisions.md and
  starward-codex-canon-paths.patch (the protocol file and the reset-story verification folder are known).
- HA (agents): agents/area-scorer.md lines 213-214 carry the same one-pass model scope as HC01-F08.
- HC02: commands/chapter-builder.md line 77 has the same ad-hoc python-docx read-back as HC01-F05.
- LP (spec instance for Novel-Part 1.1.1): chapter-001-spec.md line 37, `Build mode: by-area (Backfilled 2026-10-07
  (author-ruled; derived from the spec's existing Area blocks))`, puts a provenance note inside the body (Part 38 Rule 38.14,
  clean body) and records a written-history origin.

### Considered and not reported

- `python -c "import docx"` alone (start-story.md:27, create-chapter.md:67): folded into HC01-F05, not a separate finding.
- "Part 30 Check 11-2" (part-spec.md:262): the house citation Part 38 itself uses (Part 30 line 274 names Gate 1 Check 11).
- chapter-spec.md lines 301-320 (the Chapter word budget is asked before the Area targets it defaults to): follows Part 38
  Rule 2.3.9 ("T is the sum of the Area size targets ... by default"), so not a command fault.
- create-chapter.md lines 65-66 versus 312-313 (a stale Chapter file: "ask the author before going on", yet the write
  refuses without `--overwrite`): the author can move the file first; an edge case, not reported.
- next-part.md line 74-76 ("must already be COMPLETED") against Part 38 Rule 9.7.3 (a RETIRED Chapter Spec is also lawful):
  edge case, not reported.
- start-story.md says "every author-facing question is asked and resolved across [steps 3 and 4] before Auto Mode begins" while
  the writer's own Step 0 consults later: guardrail-plan-then-auto-execution.md itself allows the writer's Plan Mode and the
  mid-Auto-Mode stops, so not reported.
- next-area.md has no sentence for "the first Area of the story has no previous Area"; guardrail-audit-gate-law.md line 69
  covers it ("the first Area of the novel has none"). Not reported.

### Targeted passages read outside my group (to verify cross-references only)

Part 38 (`spec-story-specification-law`): the heading list and rule inventory by Grep, and lines 1-135, 371-379, 500-585,
697-709, 743-800, 898-950, 1457-1473 in full. next-phase.md lines 10-72; clean-slate.md lines 1-60; area-scorer.md lines
204-233; story-memory/phase-section-part-chapter-area-specs/_index.md in full; chapter_builder.py lines 1-110 and 470-545;
area_docx_creator.py lines 1495-1575 and 1108-1130 (by Grep); area_md_creator.py lines 395-440; guardrail-situational-combat-
selection.md line 25; guardrail-audit-gate-law.md lines 60 and 69; guardrail-behavioral-authenticity.md line 123; Part 30
lines 113-118; Part 41 (Rules 41.2.1.1, 41.3.1.3 and 41.3.1.4 by Grep); requirements.txt in full. Rule citations were
verified by Grep in the skills named in each file entry (all that I cite exist and say what the command claims).

