# /run-canon-audit 2026-12-13 (second run) — instance HC02 log

- Instance: HC02
- Lane: Harness: commands (section F of the base protocol)
- Category: 4 (Commands)
- Date: 2026-12-13
- Mode: read-only audit. This is the only file HC02 writes.
- File group (39 command files under `.claude/commands/`, each read in full): area-history, canon-check, chapter-builder, chapter-summary, character-behavior, character-sheet, clean-slate, compile-novel-md, compile-novel, compile-phase-md, compile-phase, consequence-audit, create-image-phase, create-image-section, find, force-ledger-audit, hard-reset, ideology-audit, load-canon, new-character, next-phase, pause, preview-chapter, redraft-area, redraft-chapter, reset-chapter, reset-ledgers, reset-phase, reset-story, restore-archive, review-ledger, revise-area, revise-chapter, rewind-to, run-canon-audit, status, threads, timeline, update-ledger
- Also owned: the command-number table for all 48 command files, and the destructive-command checks.
- Note: the log was written once, after all 39 files had been read (files were read in one parallel batch).

## Files read in full (lines)

All under `E:\Code\saga-repo\.claude\commands\`:
READ IN FULL: area-history.md (40), canon-check.md (19), chapter-builder.md (99), chapter-summary.md (54), character-behavior.md (152), character-sheet.md (12), clean-slate.md (92), compile-novel-md.md (29), compile-novel.md (30), compile-phase-md.md (30), compile-phase.md (34), consequence-audit.md (31), create-image-phase.md (40), create-image-section.md (39), find.md (47), force-ledger-audit.md (208), hard-reset.md (95), ideology-audit.md (23), load-canon.md (69), new-character.md (182), next-phase.md (76), pause.md (26), preview-chapter.md (17), redraft-area.md (144), redraft-chapter.md (161), reset-chapter.md (74), reset-ledgers.md (60), reset-phase.md (72), reset-story.md (87), restore-archive.md (94), review-ledger.md (18), revise-area.md (172), revise-chapter.md (177), rewind-to.md (82), run-canon-audit.md (79), status.md (134), threads.md (89), timeline.md (99), update-ledger.md (48).

NOT READ: none.

## Checks that passed

- Command numbers: all 48 command files agree with `guardrail-command-law.md`; no duplicate; C-5, C-11, C-12 vacant.
- `disable-model-invocation: true`: exactly the 11 commands the guardrail lists.
- Destructive commands: each has an AskUserQuestion confirmation with Cancel and a scope-naming answer; the five deleting commands ask the commit-or-copy question first.
- Script calls: `reset_story.py` flags, `area_docx_creator.py assemble`, `chapter_builder.py` measure/write/check arguments and `saga_image_creator.py` subcommands and arguments exist in the scripts.
- Forbidden realm vocabulary: Grep of `.claude/commands/` returns no hit.
- Deprecated batch commands: none reintroduced.
- Cross-references: paths, agents, skills and guardrails named exist. Part, Area and Rule citations were spot-checked (Part 39 4.1 and 45, Part 2 5.3.2a/5.3.5/10.x, Part 38 2.3.8, Part 40 rules used by /new-character, Part 18/19 rules), not every citation.

## Findings

### HC02-F01 | Major | category 4 | STRUCTURAL: yes
`.claude/commands/find.md:16-17`
Quote: "**Areas.** The `.md` file of every written Area under `projects/novel-starward-saga/`"
Wrong: several commands reach written text only through `area-NN` files. A Chapter built whole (the default Build mode, Part 38 Rule 2.3.8) has none, so `/find` never searches it.
Also at: `load-canon.md:60` (reads "the Areas of the last completed Chapter"); `run-canon-audit.md:43-44` (FCIA lane reads "the written Areas", while `guardrail-fcia.md:8` says "written Areas and Chapters"); `consequence-audit.md:17` and `ideology-audit.md:17` ("reading each cited Area under its Area window"); `update-ledger.md:33` (offers only `/revise-area`); `timeline.md:82` (one date line per written `.md`).

### HC02-F02 | Major | category 4 | STRUCTURAL: yes
`.claude/commands/force-ledger-audit.md:75`
Quote: "Regenerate each folder's `_index.md` registry from its entity files."
Wrong: only the calendar ledger is excepted. `ledger-named-items/` and `ledger-named-moves/` are index-only; Tier C persons live only as entries in the character `_index.md` files (`ledger-character-side/_index.md:11`); `ledger-manuals/_index.md` is documentation. Regenerating from entity files would drop those rows. The Step 5 preview gates the write, so Major and not Critical.

### HC02-F03 | Major | category 4 | STRUCTURAL: yes
`.claude/commands/load-canon.md:40`
Quote: "Read `.claude/canon-manifest/skill-index.json` (and the other manifest files) in full."
Wrong: `skill-index.json` is 88,041 lines since the fix pass added cross-Part links. A full read cannot fit a session with the other reads of Steps 1 to 4, so the command cannot finish as written. `guardrail-forced-read-discipline.md:24` uses a targeted read for this one file at its checkpoints.

### HC02-F04 | Major | category 4 | STRUCTURAL: yes
`.claude/commands/redraft-chapter.md:28` (and `:39`)
Quote: "Then Step 2 archives the Chapter's per-Area files, not a file pair"
Wrong (by-area to whole): the `/chapter-builder` condensed pair `Chapter NNN - <Name>.md/.docx` is not archived. `:37` says the write needs no `--overwrite`, but `chapter_builder.py` refuses an existing file and `create-chapter.md:329` gives `--overwrite` only to `/revise-chapter`, so the Gate 2 write fails.
Wrong (whole to by-area, lawful by Part 38 Rule 2.3.8): the text covers only "Build mode stays by-area"; "as written below" moves per-Area files, of which there are none, so the whole-built pair stays in the Novel-Part folder.
Also at: `rewind-to.md:26-30` (condensed Chapter files of rewound Area-built Chapters stay in place).

### HC02-F05 | Minor | category 4 | STRUCTURAL: yes
`.claude/commands/clean-slate.md:31-32`
Quote: "Run `.claude/tools/reset_story.py --keep-specs --keep-agent-memory`. Return the density"
Wrong: `reset_story.py` does not touch the calendar ledger's `Total Entries` header line. `/hard-reset`, `/reset-story` and `/reset-ledgers` each set it to 0 by hand; `/clean-slate` has no such step, so a stale count can remain.

### HC02-F06 | Minor | category 4 | STRUCTURAL: yes
`.claude/commands/restore-archive.md:10`
Quote: "The way back from `/rewind-to`, `/redraft-area`, `/redraft-chapter` and `/revise-chapter`"
Wrong: `/revise-area` also moves the old pair to `_archive` (`revise-area.md:120-121`) and is left out.

### HC02-F07 | Minor | category 4 | STRUCTURAL: yes
`.claude/commands/run-canon-audit.md:55`
Quote: "a sixth continuity-checker agent, launched in the same message,"
Wrong: stale count. The same file says each lane is split across many instances (`:35-37`, 58 in the last run).

### HC02-F08 | Info | category 4 | STRUCTURAL: no
`.claude/commands/reset-ledgers.md:16-20`
Quote: "`--ledgers-only` skips the Area-file pass entirely, so written Areas"
Observation: `reset_story.py` step 5b also restores every `first_area` cell of the Manual Ledger CSVs; no reset command says so, and after `/reset-ledgers` (text kept) the recommended `/force-ledger-audit` step does not say it rebuilds those cells.

## FOR ANOTHER INSTANCE

- none

## Counts

Critical 0 · Major 4 · Minor 3 · Info 1. Unread: none.
