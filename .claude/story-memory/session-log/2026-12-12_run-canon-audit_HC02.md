# /run-canon-audit 2026-12-12 — instance HC02 log

- Instance: HC02
- Lane: Harness: commands (section F of the protocol)
- Category: 4 (Commands)
- Date: 2026-12-12
- Mode: read-only audit. This is the only file HC02 writes.
- File group (39 command files under `.claude/commands/`, each read in full): area-history, canon-check, chapter-builder, chapter-summary, character-behavior, character-sheet, clean-slate, compile-novel-md, compile-novel, compile-phase-md, compile-phase, consequence-audit, create-image-phase, create-image-section, find, force-ledger-audit, hard-reset, ideology-audit, load-canon, new-character, next-phase, pause, preview-chapter, redraft-area, redraft-chapter, reset-chapter, reset-ledgers, reset-phase, reset-story, restore-archive, review-ledger, revise-area, revise-chapter, rewind-to, run-canon-audit, status, threads, timeline, update-ledger
- Also owned: the command-number table for all 48 command files (compared with `guardrail-command-law.md` and `guardrail-deprecated-commands.md`), and the destructive-command checks (confirmation, preview or dry run, cancel route, `disable-model-invocation`, each script call against the script).

## Progress

(entries are added below as each file is finished)

### Pre-read facts (taken before the file reads)

- Guardrails read in full: `guardrails/_index.md` (138 lines), `audit/guardrail-canon-scorecard.md` (87), `commands/guardrail-command-law.md` (195), `commands/guardrail-deprecated-commands.md` (60), `commands/guardrail-plan-then-auto-execution.md` (142), `tools/guardrail-authorized-scripts-only.md` (83), `authority/guardrail-prohibited-creative-acts.md` (47).
- Command directory: 48 files (Glob). Line counts by Grep count: group of 39 = about 2,930 lines.
- Command-number sweep (Grep `C-[0-9]+` over all 48 files): each of the 41 numbered commands states its own number once, on its header line (line 6 to 10 of the file), and each equals the number in the `guardrail-command-law.md` table. No number is used by two files. The only unused numbers are C-5, C-11 and C-12, which the guardrail calls vacant. The 7 commands the guardrail lists as having no code (`new-character`, `character-behavior`, `find`, `timeline`, `threads`, `compile-novel-md`, `restore-archive`) carry none. 41 numbered plus 7 no-code equals 48 files. Table, files and guardrail agree. The two guardrail texts that do NOT agree with the table are logged as findings below (stale counts and a missing command in other guardrails).
- `disable-model-invocation: true` frontmatter (Grep over all 48 files): exactly the 11 files the command-law list names (`hard-reset`, `reset-ledgers`, `reset-story`, `clean-slate`, `reset-chapter`, `reset-phase`, `rewind-to`, `redraft-area`, `redraft-chapter`, `restore-archive`, `next-phase`). No other command carries it. Every file carries `user-invocable: true`.
- Script CLI surface (Grep and targeted Read of `.claude/tools/`): `reset_story.py` valid flags are exactly `--dry-run`, `--keep-specs`, `--keep-agent-memory`, `--ledgers-only` (an unknown flag exits). `chapter_builder.py` has subcommands `measure` and `write`, with `--mode {condensed,whole}`, `--spec-file`, `--text-file`, `--phase --section --part --chapter`, `--output-root` and, for write, `--chapter-name --phase-name --section-name --novel-part-name --first-of-phase --first-of-section --phase-epigraph(-file) --section-epigraph(-file) --overwrite`. `area_docx_creator.py` has `write` (adds `--area`, `--area-name`, `--first-of-chapter`), `assemble --scope {phase,novel} [--phase N] [--output-root] [--overwrite]` and `check --file F [--expect present|absent]`. `area_md_creator.py` has `write` only. `saga_image_creator.py` has `phase` (`--phase --name --prompt --mode {openai,stability,svg} --output-root --svg-param --description`) and `section` (adds `--section`). `manual_ledger_query.py` has `--root`, `--axis`, and lookup subcommands plus `validate`.

### Files

#### area-history.md
- Number C-33 and bracket form `[AREA HISTORY: N]` match the command-law table. Read-only listing, no script, no destructive step. Cross-references to check: Part 2 Rule 5.3.2a, Part 41 Rule 41.5.6.1 (result below under cross-reference checks).
- Findings: none so far.
READ IN FULL: .claude/commands/area-history.md (40 lines)

#### canon-check.md
- Number C-20 and `[CANON CHECK: passage]` match. Names `canon-manifest/skill-index.json`, `guardrail-domain-ownership.md`, agent `continuity-checker`: all exist (checked below). Read-only.
- Findings: none.
READ IN FULL: .claude/commands/canon-check.md (19 lines)

#### character-sheet.md
- Number C-19 and `[CHARACTER SHEET: name]` match. Read-only synthesis, names Sections 11 and 12 of the character ledger (Part 39 Area 41).
- Findings: none.
READ IN FULL: .claude/commands/character-sheet.md (12 lines)

#### chapter-builder.md
- Number C-24 and `[CHAPTER BUILDER]` match. Script calls checked against `chapter_builder.py`: `measure --text-file --phase --section --part --chapter` and `write ... --chapter-name --phase-name --section-name --novel-part-name [--first-of-phase] [--first-of-section] [--phase-epigraph-file] [--section-epigraph-file] [--overwrite]` use only flags the script defines; condensed mode is the script default. Agents `area-maker` and `continuity-checker` exist. Overwrite is asked before replacing. Retired `/export-chapter` named as replaced, which agrees with `guardrail-deprecated-commands.md`.
- Findings: none so far (spec path pattern, the date-line example names and the `/next-area` Step 5 epigraph claim are checked below).
READ IN FULL: .claude/commands/chapter-builder.md (95 lines)

#### chapter-summary.md
- Number C-32 and `[CHAPTER SUMMARY]` match. Read-only. Cites Part 38 Rules 3.6.1, 3.7.1, 9.7.2, 9.7.3, 10.6.1, 11.7.1 (checked below) and `guardrail-session-log-not-canon.md` (exists).
- Findings: none so far.
READ IN FULL: .claude/commands/chapter-summary.md (54 lines)

#### compile-novel-md.md
- No command code, as the command-law guardrail says. Names `/compile-phase-md` (C-26, correct) and Part 2 Rule 5.3.5. The join is "a plain file-concatenation step" with no script; the replace-after-confirmation step is present. Names `/chapter-builder` as the only remedy for a missing or stale Chapter file (see candidate finding CF-1 on the compile family).
READ IN FULL: .claude/commands/compile-novel-md.md (28 lines)

#### compile-novel.md
- Number C-27 and `[COMPILE NOVEL]` match. Script call `python .claude/tools/area_docx_creator.py assemble --scope novel [--overwrite]` uses only flags the script defines. `--overwrite` only after the author confirms. Names `/chapter-builder` as the only remedy (CF-1).
READ IN FULL: .claude/commands/compile-novel.md (29 lines)

#### compile-phase-md.md
- Number C-26 and `[COMPILE PHASE MD]` match; names C-24 for `/chapter-builder`, correct. Plain concatenation; replace only after the author confirms. Says the Chapter files are "made by `/chapter-builder` ... from the per-Area `.md` files" (CF-1).
READ IN FULL: .claude/commands/compile-phase-md.md (26 lines)

#### compile-phase.md
- Number C-25 and `[COMPILE PHASE]` match. Script call `assemble --scope phase --phase N [--overwrite]` uses only flags the script defines. Names `/chapter-builder` as the only remedy (CF-1).
READ IN FULL: .claude/commands/compile-phase.md (30 lines)

#### consequence-audit.md
- Number C-18 and `[CONSEQUENCE AUDIT]` match. Read-only audit by `continuity-checker`. Names skill `character-consequence-law`, Part 27 Standard N27-6, Part 27 Area 1.3, CSS-3+ and CSS-7+, ledger Section 10 (all checked below). It says the Post-Write Ledger Update prompts the author to run it for CSS-7+ events (checked in `guardrail-ledger-update-law.md` below).
READ IN FULL: .claude/commands/consequence-audit.md (31 lines)

#### ideology-audit.md
- Number C-17 and `[IDEOLOGY AUDIT]` match. Read-only. Names skill `character-ideology-law` and folders `ledger-character-{hero,side,villain}` (checked below).
READ IN FULL: .claude/commands/ideology-audit.md (23 lines)

#### find.md
- No command code, as the guardrail says. Read-only. Cites Part 2 Rule 5.3.2a (exists), Part 38 Rule 1.3.2 (checked below), `guardrail-session-log-not-canon.md` (exists). Related commands named all exist.
READ IN FULL: .claude/commands/find.md (47 lines)

#### Batch: create-image-phase.md, create-image-section.md
- create-image-phase: number C-36 and `[CREATE IMAGE: PHASE N]` match. Script call `saga_image_creator.py phase --phase N --name "<name>" --mode <svg|openai> --prompt "<confirmed prompt>" [--svg-param KEY=VALUE ...]` uses only flags the script defines (`stability` is also a script mode and is simply not offered). Asks through `AskUserQuestion` before running and before replacing an existing icon. Claims to be checked against the script: default `--mode openai`, default output root anchored to the script's own location, `phase-icon.png`/`phase-icon.svg` names, `cairosvg` need, `OPENAI_API_KEY`.
- create-image-section: number C-37 and `[CREATE IMAGE: SECTION N]` match. Script call `section --phase N --section M --name "<name>" --mode <svg|openai> --prompt "<confirmed prompt>" [--svg-param KEY=VALUE ...]` uses only defined flags. Same confirmation and replacement questions. Claims to check: `section-icon.*` names.
- Findings so far: none.
READ IN FULL: .claude/commands/create-image-phase.md (40 lines)
READ IN FULL: .claude/commands/create-image-section.md (39 lines)

#### Batch: review-ledger.md, pause.md, preview-chapter.md, update-ledger.md, load-canon.md, next-phase.md
- Image script claims for the two create-image commands, checked against `saga_image_creator.py`: file names `phase-icon.png/.svg` and `section-icon.png/.svg` (lines 45-48), `OPENAI_API_KEY` (57), default `--mode openai` (648, 665), `cairosvg` need and the over-1-KB check (383-441), default output root anchored in `_default_output_root()` (73). All true. Both create-image commands: no findings.
- review-ledger: C-14, `[REVIEW LEDGER: entity]` match; read-only; `ledger-architecture-map.json` and `guardrail-ledger-schema-law.md` exist. No findings.
- pause: C-34, `[PAUSE]` match. Text speaks only of the by-Area pipeline (`/next-area` Step 0, Steps 6 and 7, "the two Area files") and says nothing of the whole-Chapter build (`/create-chapter`, staged text in `.claude/temp/`). Candidate CF-3 (Info or Minor, stale scope). Names `/status` listing "incomplete Gate 2" (checked when status.md is read) and `/force-ledger-audit`.
- preview-chapter: C-31, `[PREVIEW CHAPTER]` match; read-only; already covers whole-built Chapters. No findings.
- update-ledger: C-15, `[UPDATE LEDGER: entity]` match; in the guardrail's in-scope list and its Step 2 is the guardrail's own Plan Mode example; confirmation step present; Baseline contradiction halts for a Canon Amendment. Rename pass cites Part 28 Rules 18.4.4 and 18.3.4 (checked below). Its last sentence says `/revise-area` is needed "only for a Chapter name" and does not name `/revise-chapter` for a whole-built Chapter (see CF-4, Info).
- load-canon: C-35, `[LOAD CANON]` match; in the in-scope list; read-only; two-wave parallel read described. Cites Part 38 Rules 9.7.4, 9.9.2, 9.1.1 and Part 2 Rule P2-Area-1 (checked below).
- next-phase: C-9, `[NEXT PHASE]` match; `disable-model-invocation: true` present in frontmatter as the guardrail's list requires. Step 5 says "Run `/next-area` for the new Phase's opening Area, with `--first-of-phase`, `--first-of-section` and `--first-of-chapter`" and never names `/create-chapter`, while the Chapter Spec default Build mode is `whole` and `/next-area` refuses a whole-built Chapter (command-law Hard Rules). Candidate CF-2 (checked below against `next-chapter` and `start-story`).
READ IN FULL: .claude/commands/review-ledger.md (18 lines)
READ IN FULL: .claude/commands/pause.md (21 lines)
READ IN FULL: .claude/commands/preview-chapter.md (17 lines)
READ IN FULL: .claude/commands/update-ledger.md (48 lines)
READ IN FULL: .claude/commands/load-canon.md (69 lines)
READ IN FULL: .claude/commands/next-phase.md (71 lines)

#### Batch: status.md, threads.md, timeline.md, reset-ledgers.md, reset-phase.md, reset-chapter.md
- Cross-reference results so far: Part 38 Rules 1.2.2, 7.1.1, 9.1.1, 9.1.4, 9.7.4, 9.9.2, 10.3.1, 3.6.1, 3.7.1, 6.1.4, 7.1.2, 7.2.1, 9.7.2, 9.7.3, 9.8.1, 10.6.1, 11.7.1, 1.3.2 all exist in `spec-story-specification-law`. Part 2 Rules 5.2.6, 5.3.1 to 5.3.5, 6.3.1b, 10.8.1, 10.9.3, Area 7 and P2-Area-1 exist in `narration-novel-book-structure-law`. Part 41 Rule 41.5.6.1 and the Phase Day 3285 figure exist in `worlds-calendar-law`. Part 28 Rules 18.3.4 and 18.4.4 exist. The Canon Amendment procedure and the `Amended <date>:` changelog line exist in `guardrail-ledger-schema-law.md`. `incomplete Gate 2` is a real term used in status, create-chapter, force-ledger-audit and pause. Skills `character-consequence-law`, `character-ideology-law`, `worlds-calendar-law` exist (44 skill folders listed).
- status: C-13, `[STATUS]` match; read-only; asks nothing. Spec-chain and whole-built Chapter handling present. Cites several rules still to check (Part 38 Rule 38.9, 6.2.1, 9.4.5, 11.4.3, 9.4.2, 10.1.2, 11.1.2, 3.7.2; Part 2 Rules 9.3.1 and 9.13.1; Part 39 Area 44.2; Part 41 Areas 3, 4, 9 and "Phase Day 1 is the third weekday"). Reads `cdl2-density-tracking/phase-N/section-M-aggregate.md` and says what to do when it does not exist yet (to confirm the folder state below).
- threads: no code, as the guardrail says; read-only; cites Part 38 Rules 9.5.4, 10.3.4, 11.3.2, 11.3.6, 2.4.5, 2.4.10 and Part 36 Rules 23.2.5, 26.4.4 and Areas 21 to 23 (to check below); names Section Spec "block 4" and Novel-Part Spec "block 3" for Threads, Setups and Payoffs (to check against the spec template).
- timeline: no code; read-only; cites Part 38 Rules 2.4.8 to 2.4.10, 9.3.1, 9.3.2, 9.4.5, 10.3.1, 1.3.1, 1.3.2, Part 30 section 1.3.2a, Part 41 Areas 4, 6, 9 and rules R1, R2 (to check below).
- reset-ledgers: Command C-2, `[RESET LEDGERS]` match; frontmatter `disable-model-invocation: true` present. Script calls `reset_story.py --dry-run --ledgers-only --keep-specs --keep-agent-memory` and the real run use only flags the script defines. Preview (dry run with count), `AskUserQuestion` with Cancel, scope-naming confirming answer, and "Cancel, or any other answer, ends the command with nothing changed" are all present. Says it also deletes the session log; the script table says `/reset-ledgers` clears the session log, to confirm in code below. No "commit or copy" prompt, which the command law requires only of the four Area-deleting commands, and `--ledgers-only` deletes no Area file.
- reset-phase: C-23, `[RESET PHASE: N]` match; flag present. Two `AskUserQuestion` stops with Cancel (commit or copy, then scope), file list with counts shown first, scope-naming example, Cancel ends with nothing changed. Deletion is by hand and not by script (stated). Step 3 and 4 run `continuity-checker` and `area-scorer` together. It has no whole-built Chapter paragraph (reset-chapter has one); its rollback line says `WRITTEN` to `PLANNED` and does not mention `WRITTEN(P.S.N.CCC)` or the single CDL-2 block of a whole-built Chapter (candidate CF-5, Info).
- reset-chapter: C-22 matches, but the bracket form is `[RESET CHAPTER]` where the table has `[RESET CHAPTER: ref]` (candidate CF-6, Info, with `[COMPILE PHASE]` in compile-phase.md vs table `[COMPILE PHASE: N]`). Flag present; both asks with Cancel; scope-naming example equals the guardrail's; whole-built Chapters paragraph present; recovery path for "deleted, not reconciled" given.
READ IN FULL: .claude/commands/status.md (134 lines)
READ IN FULL: .claude/commands/threads.md (89 lines)
READ IN FULL: .claude/commands/timeline.md (99 lines)
READ IN FULL: .claude/commands/reset-ledgers.md (60 lines)
READ IN FULL: .claude/commands/reset-phase.md (60 lines)
READ IN FULL: .claude/commands/reset-chapter.md (74 lines)

#### Batch: reset-story.md, hard-reset.md, clean-slate.md
- More cross-reference results: Part 38 Rules 1.3.1, 2.4.5, 2.4.8, 2.4.9, 2.4.10, 3.7.2, 6.2.1, 9.3.1, 9.3.2, 9.4.2, 9.4.5, 9.5.4, 10.1.2, 10.3.4, 11.1.2, 11.3.2, 11.3.6, 11.4.3 exist. Part 2 Rules 9.3.1 and 9.13.1 exist. Part 36 Rules 23.2.5 and 26.4.4 and Areas 21 to 23 exist. Part 39 Rules 39.41.6.1, 39.41.6.2, 39.44.4.1, 39.44.4.2 and Areas 41 and 44 exist. Part 41 Areas 3, 4, 6, 9, rules R1 and the "third weekday" statement exist. Part 30 section 1.3.2a exists. `ledger-worlds-calendar/_index.md` has the "Events Log" headings the reset commands describe and the Baseline and Planned tables they keep. `cdl2-density-tracking/` holds no file on disk now (status.md already says what to report before the tracker exists).
- reset-story: C-21, `[RESET STORY]` match; flag present. Script calls `--dry-run --keep-specs --keep-agent-memory` and `--keep-specs --keep-agent-memory` use only valid flags. Scope table agrees with the script docstring table (areas yes, session log yes, specs kept, ledgers yes, agent memory kept). Commit-or-copy `AskUserQuestion` with Cancel, dry-run counts, scope-naming confirming answer, Cancel ends with nothing changed: all present. Rule 7.2.2 cited (checked below).
- hard-reset: C-1, `[HARD RESET]` match; flag present. Script calls `--dry-run` and no flag use only valid flags. Commit-or-copy ask, dry-run counts, scope-naming answer with Cancel, "Do not proceed on an inferred or implied yes", Cancel ends with nothing changed: all present. The table row on exported files says "`/chapter-builder` and `/compile-phase` make them again from new Areas" and omits `/create-chapter` (part of CF-1).
- clean-slate: C-44, `[CLEAN SLATE]` match; flag present. Script calls `--dry-run --keep-specs --keep-agent-memory` and `--keep-specs --keep-agent-memory` use only valid flags. Preview and Cancel present. Step 1 adds: "An author answer already given in the current request that names the scope and the backup satisfies this step." That is the only destructive command of the family that can skip the `AskUserQuestion` with Cancel. The command law (lines 88-98) does not list `/clean-slate` among the commands that confirm through `AskUserQuestion` or among the four Area-deleting commands that first ask for a commit or copy, although it lists `/clean-slate` in its `disable-model-invocation` list and its table as C-44. Candidate CF-7 (severity to settle with the whole family).
READ IN FULL: .claude/commands/reset-story.md (86 lines)
READ IN FULL: .claude/commands/hard-reset.md (93 lines)
READ IN FULL: .claude/commands/clean-slate.md (89 lines)

#### Batch: rewind-to.md, restore-archive.md, redraft-area.md, redraft-chapter.md
- Script check (reset_story.py main(), lines 680-737): with `--ledgers-only` Step 1 (Areas) is skipped and Step 2 (session log) always runs, so `/reset-ledgers` saying it deletes the session log is true; `--keep-specs` skips the spec step and prints that the status rollback is owed by the invoking command, which reset-story, clean-slate and reset-ledgers each assign (reset-ledgers: none needed); `--keep-agent-memory` skips Step 6. The script also runs `step5b_reset_manual_ledger` (first_area cells of `ledger-manuals` CSVs set to "Not yet established"); no command names it, but each says every `ledger-*/` file has its story record cleared, so no finding.
- Part 38 rules 38.9 and 38.13 exist.
- rewind-to: C-16, `[REWIND TO: ref]` match; flag present. `AskUserQuestion` with Cancel and scope-naming answer present; archive by move to `_archive/<date-time>/`; Cancel ends with nothing changed; "moved, not reconciled" recovery given; whole-built Chapter paragraph present (an Area reference inside a whole-built Chapter is refused). Defect: Step 3 ends "keeps its status.. Invoke" (line 50) and the next line starts "**area-scorer**": the marker of a Step 4 is lost, so the area-scorer instruction is fused into Step 3 and carries no "launched together with Step 3" wording that the sibling commands have. Candidate CF-8 (Minor).
- restore-archive: no command code, as the guardrail says; flag present. Confirm through `AskUserQuestion` with Cancel and scope-naming answer; stops before moving anything if a destination exists; "restored, not reconciled" recovery given. The text covers only `area-NN` file pairs, `WRITTEN` rows and per-Area scores. The scripts guardrail names `/restore-archive` as the move back for `/revise-chapter` and (via rewind-to and redraft-chapter) Chapter file pairs; rewind-to and redraft-chapter archive `Chapter NNN - <Name>` pairs for a whole-built Chapter. Candidate CF-9 (Minor): no Chapter-pair, `WRITTEN(P.S.N.CCC)` or single-CDL-2-block handling. Also says it "lists paths under `_archive/`", while the command law's Pre-Area Read bullet says the archive is "never read, listed or counted" (to read Rule 5.3.2a for the exception).
- redraft-area: C-29, `[REDRAFT AREA: ref]` match; flag present. Scope confirmation through `AskUserQuestion` with Cancel, scope in words; archive first by move; `/next-area` run once; reconciliation preview waits for confirmation. No refusal rule for an Area reference inside a whole-built Chapter (rewind-to has one) (CF-9, also at).
- redraft-chapter: C-30, `[REDRAFT CHAPTER]` match; flag present; whole-built branch present and consistent with command-law ("archives it and runs `/create-chapter` again"). One stale example: "(Amended 2026-10-07, for example Chapter 002)" cites a Chapter that is not written now (Info, CF-10).
READ IN FULL: .claude/commands/rewind-to.md (81 lines)
READ IN FULL: .claude/commands/restore-archive.md (76 lines)
READ IN FULL: .claude/commands/redraft-area.md (140 lines)
READ IN FULL: .claude/commands/redraft-chapter.md (161 lines)

#### Batch: revise-area.md, revise-chapter.md, run-canon-audit.md
- Cross-reference results: Part 2 Rule 5.3.2a (SKILL.md:628) says the archive is "never read, listed or counted by any command (except that `/restore-archive` lists paths under it)", so restore-archive's listing is lawful; the reset commands that list and count archived pairs before deleting them are not named in that exception (Info for the Part 2 instance). Part 2 Rule 5.3.5 (SKILL.md:639, amended 2026-10-07) says a Chapter file "is rebuilt only by `/chapter-builder`" and that the compile commands "leave the rebuild to /chapter-builder": the four compile commands and the hard-reset table follow that text, so the root of CF-1 is shared with Part 2 Rule 5.3.5 and `guardrail-command-law.md` lines 113-114, and a whole-built Chapter file is made by `/create-chapter` (script 6 whole mode). Part 38 Rules 3.5.2, 7.2.2, 7.3.1, 9.2.3, 9.3.3, 9.7.1, 11.4.2 exist. Part 41 section 9.5 is headed "Resets, Rewinds and Housekeeping" and its Rule 41.9.5.1 names `/reset-story`, `/reset-ledgers` and `/hard-reset`, matching the commands.
- revise-area: C-28, `[REVISE AREA: ref]` match; no `disable-model-invocation` and none is required. Refuses a whole-built Chapter with the message the guardrails expect. Tokens `[CONFIRM WRITE]`/`[REVISE AREA]`/`[SKIP WRITE]` match the command law. Archive-by-move before `--overwrite` write; the Area scripts' `--overwrite` is passed by this command only (matches the script help). Step 2 restates what several Gate 1 checks look for (8-V, 18, 22-D); the copies agree with `_index.md` today (Info, CF-11: command law last Hard Rule says a command does not restate what Gate 1 checks).
- revise-chapter: C-43, `[REVISE CHAPTER]` match. Script calls `chapter_builder.py measure --mode whole --spec-file ... --text-file ... --phase --section --part --chapter` and `write --mode whole ... --output-root ... --chapter-name --phase-name --section-name --novel-part-name [--first-of-phase] [--first-of-section] [--phase-epigraph-file] [--section-epigraph-file] --overwrite` use only flags the script defines. Archives the old pair by plain move first; `[SKIP WRITE]` leaves everything as it was; failed-write recovery given. Line 111 says "this command and `/redraft-chapter` are the only ones that pass" `--overwrite`, but redraft-chapter.md line 37 says its write "needs no `--overwrite`" (candidate CF-12, Minor), and `/chapter-builder` passes it too after a confirmed replace.
- run-canon-audit: C-10, `[RUN CANON AUDIT]` match. Calls `python -X utf8 -B .claude/tools/manual_ledger_query.py validate` (subcommand exists; the orchestrator ran it). Names five lanes plus a conditional calibration agent, all guardrail and agent paths exist. Step 1 says "five continuity-checker agents ... five Agent calls" while this run splits each lane over many instances by file group (protocol, introduction); the command does not describe the split (Info, CF-13).
READ IN FULL: .claude/commands/revise-area.md (172 lines)
READ IN FULL: .claude/commands/revise-chapter.md (160 lines)
READ IN FULL: .claude/commands/run-canon-audit.md (77 lines)

#### Batch: character-behavior.md, force-ledger-audit.md, new-character.md
- More cross-reference results: the gate law has the section "Re-audit after fixes" (cited by revise-area and revise-chapter); Part 38 Rules 6.1.1, 6.1.2, 6.1.3, 9.1.3 exist; Part 41 Area 6 is headed "Dating Rules and the Check"; "Runs in from" exists in the Part 38 spec template; `create-chapter.md` Step 0 has "Register new collective and location codes" (cited by revise-chapter); `restore-archive` is named consistently in command-law (no code), deprecated-commands, plan-then-auto and authorized-scripts.
- character-behavior: no command code, as the guardrail says; in the in-scope list; Plan Mode is the interview, Auto Mode the write. Cites `character-behavioral-synthesis-law`, `ledger-schema-law`, `guardrail-behavioral-authenticity.md` (all exist) and many Part 39 rules and counts (291 dimensions, 288 live, 36 Layers, tier table) to check below. No script, no destructive step, writes only after the digest is accepted.
- force-ledger-audit: C-38, `[FORCE LEDGER AUDIT AND UPDATE]` match. Step 5 preview through `AskUserQuestion` with Cancel and scope-naming answer is exactly the "Step 5 preview of force-ledger-audit" the command law lists; no write before it in standalone mode; Gate 2 mode is confirmed by `[CONFIRM WRITE]`. The heading "Gate 2 and destructive-command invocations" that six other commands cite exists. Parallel fan-out per ledger folder stated. The text is Area-centric ("the new Area", "Area status to WRITTEN") and has no whole-built Chapter wording; the whole-built handling sits in its callers (reset-chapter, rewind-to, redraft-chapter, revise-chapter) (see CF-9 `also at`).
- new-character: no command code; in the in-scope list; argument-hint roles equal the Modes table; Plan Mode is the interview, Auto Mode the write; stops if the name already has a ledger and points to `/update-ledger`; "written in full or not at all". Cites many Part 17 to 19, 37, 40 rules to check below; `Threshold C-1` at line 61 is the ledger threshold, not a command number (noted in the sweep). Names `agents/area-maker.md` (exists).
READ IN FULL: .claude/commands/character-behavior.md (152 lines)
READ IN FULL: .claude/commands/force-ledger-audit.md (188 lines)
READ IN FULL: .claude/commands/new-character.md (182 lines)

All 39 files of the group are now read in full.

## Checks completed (summary)

### Command-number table, all 48 files
- 41 numbered commands each state their own number once, and each equals its row in `guardrail-command-law.md`: C-1 hard-reset, C-2 reset-ledgers, C-3 start-story, C-4 next-area, C-6 next-chapter, C-7 next-part, C-8 next-section, C-9 next-phase, C-10 run-canon-audit, C-13 status, C-14 review-ledger, C-15 update-ledger, C-16 rewind-to, C-17 ideology-audit, C-18 consequence-audit, C-19 character-sheet, C-20 canon-check, C-21 reset-story, C-22 reset-chapter, C-23 reset-phase, C-24 chapter-builder, C-25 compile-phase, C-26 compile-phase-md, C-27 compile-novel, C-28 revise-area, C-29 redraft-area, C-30 redraft-chapter, C-31 preview-chapter, C-32 chapter-summary, C-33 area-history, C-34 pause, C-35 load-canon, C-36 create-image-phase, C-37 create-image-section, C-38 force-ledger-audit, C-39 chapter-spec, C-40 section-spec, C-41 part-spec, C-42 create-chapter, C-43 revise-chapter, C-44 clean-slate.
- No duplicate; C-5, C-11, C-12 vacant as the guardrail says; the 7 no-code commands carry none; every command-law row has a file and every file has a row. The one stray `C-n` hits are `Threshold C-1` (new-character.md:61) and `Threshold C-2` (force-ledger-audit.md:103, next-area.md:350).
- Bracket forms: 39 of 41 equal the table. Differences: compile-phase.md:9 `[COMPILE PHASE]` (table `[COMPILE PHASE: N]`), reset-chapter.md:10 `[RESET CHAPTER]` (table `[RESET CHAPTER: ref]`) (HC02-F09).
- Stale registries: `guardrails/_index.md:87` (C-1 to C-43) and `guardrail-deprecated-commands.md:37-46` (47 names, no `/clean-slate`) (HC02-F02).

### Destructive commands against `guardrail-command-law.md` (lines 88-98, 115-120)
| Command | `disable-model-invocation` | AskUserQuestion + Cancel | Scope named in words | Preview or dry run | Commit-or-copy ask (the four) |
|---|---|---|---|---|---|
| hard-reset | yes | yes | yes | `--dry-run` + counts | yes |
| reset-story | yes | yes | yes | `--dry-run` + counts | yes |
| reset-ledgers | yes | yes | yes | `--dry-run` + count | not required |
| reset-chapter | yes | yes | yes | file list with counts | yes |
| reset-phase | yes | yes | yes | file list with counts | yes |
| rewind-to | yes | yes | yes | archive list stated + reconciliation preview | not required |
| redraft-area | yes | yes | yes | reconciliation preview (force-ledger-audit Step 5) | not required |
| redraft-chapter | yes | yes | yes | same | not required |
| restore-archive | yes | yes | yes | file-pair list, stops if a destination is taken | not required |
| clean-slate | yes | yes, but Step 1 lets a pre-stated answer stand in (HC02-F01) | yes | `--dry-run` + counts | yes (same relaxation) |
| force-ledger-audit Step 5 | not flagged (not in the list) | yes | yes | full preview | not required |
- All 11 files the guardrail lists as `disable-model-invocation` carry it; no other command does; `user-invocable: true` everywhere.

### Script calls against `.claude/tools/`
- `chapter_builder.py` measure and write (chapter-builder, revise-chapter): all flags exist; `--mode whole` needs `--spec-file`, which revise-chapter passes. `area_docx_creator.py assemble --scope phase|novel [--phase N] [--overwrite]` (compile-phase, compile-novel) and `write`/`check --expect` (revise-area): valid. `area_md_creator.py write --overwrite` (revise-area): valid. `saga_image_creator.py phase|section` with `--phase --section --name --mode --prompt --svg-param` (create-image-*): valid; file names, default mode, key name and cairosvg behaviour as the commands say. `reset_story.py` with `--dry-run`, `--keep-specs`, `--keep-agent-memory`, `--ledgers-only` (hard-reset, reset-story, reset-ledgers, clean-slate): only valid flags; behaviour of each combination agrees with the script's own table and with `main()`. `manual_ledger_query.py validate` (run-canon-audit): exists. Condensed band 0.50 to 0.60 and whole bands 0.55 to 0.60, stretch 0.72 as the commands quote. No command names a script outside the authorized six. No new script created by any command.

### Other checks
- Names that exist: every guardrail path, skill (`character-consequence-law`, `character-ideology-law`, `worlds-calendar-law`, `narration-novel-book-structure-law`, `spec-story-specification-law`, `character-behavioral-synthesis-law`, `ledger-schema-law` and the rest), agent (`area-maker`, `area-scorer`, `outline-planner`, `continuity-checker`, `chapter-editor`), ledger folder, spec path layout and manifest file a command names was confirmed on disk. Every `/command` name in all 39 files is one of the 48.
- Numbered rules and areas cited by the 39 files (Parts 2, 6, 17 to 20, 27, 28, 30, 36 to 41) were Grepped in the cited skills: all found (the Part 6 rule is at `cultivation-move-taxonomy-law` section 6.5). Spec block numbers named by threads and timeline (Section Spec blocks 0, 3, 4; Novel-Part Spec blocks 0, 2, 3; the Chapter Spec field names) match the current spec files. `/next-area` Steps 0 to 8 exist and Steps 5, 6, 7 are what pause, chapter-builder and revise-area say.
- AL-6 forbidden realm vocabulary: Grep of all 48 command files for the ten terms, case-insensitive: no hit.
- Residue of written history: no command states a written fact that is false now, apart from one stale example (HC02-F10). Example strings such as "Chapter 12, 5 Areas" are hypothetical and fine.

## Findings

Severity rule used: between two severities the lower is taken and the reason is stated.

### HC02-F01 | Minor | category 4 | STRUCTURAL: yes
- File: `.claude/commands/clean-slate.md:27-28`. Also at `guardrails/commands/guardrail-command-law.md:89-90` and `:95-96`, `guardrails/commands/guardrail-plan-then-auto-execution.md:13-15`.
- Evidence: "An author answer already given in the current request that names the scope and the backup satisfies this step."
- What is wrong: `/clean-slate` (C-44) clears every written file, the session log and density scores and edits every ledger and spec, yet it is the one destructive command that may skip the `AskUserQuestion` with a Cancel option, and the pre-stated answer comes before the dry-run counts are shown. The command law lists the commands that confirm through `AskUserQuestion` (nine names, lines 89-90) and the four Area-deleting commands that first ask for a commit or copy (lines 95-96): `/clean-slate` is in neither, although the same guardrail has it in its table and its `disable-model-invocation` list. The plan-then-auto out-of-scope list of flagged commands (`hard-reset`, `reset-*`, `rewind-to`, `restore-archive`, `next-phase`) omits it too. So the rule neither covers the command nor forbids the relaxation.
- Why Minor and not Major: the human-only flag stays, and the relaxation needs the author's own words naming scope and backup; the standard path (backup ask, dry run, counts, scope-naming answer, Cancel) is present.
- For the author: either name `/clean-slate` in the three guardrail lists and drop or formally except the relaxation sentence.

### HC02-F02 | Minor | category 2 (the guardrails own the registries) | STRUCTURAL: yes
- File: `.claude/guardrails/_index.md:87`. Also at `.claude/guardrails/commands/guardrail-deprecated-commands.md:37-46`.
- Evidence: "commands C-1 to C-43 with C-5, C-11 and C-12 vacant" and "The Canon v10.0 commands are exactly those in the table".
- What is wrong: the command-law table runs to C-44 and 48 command files exist; the `_index.md` count stops at C-43, and the deprecated-commands list (47 names) omits `/clean-slate` while claiming to equal the table. Table and files agree with each other. Same root cause as part of F01 (C-44 added to the table and flag list only), but a separate registry fix; CG01 will probably also find it.

### HC02-F03 | Minor | category 4 | STRUCTURAL: yes
- File: `.claude/commands/compile-phase.md:13-18`. Also at `compile-phase-md.md:11` and `:19-22`, `compile-novel.md:18-19`, `compile-novel-md.md:23-24`, `hard-reset.md:23`; same wording in `skills/narration-novel-book-structure-law/SKILL.md:639` and `guardrails/commands/guardrail-command-law.md:113-114`.
- Evidence: "STOP, list those Chapters, and tell the author to run `/chapter-builder` for each"
- What is wrong: the compile commands name `/chapter-builder` as the only maker of Chapter files and the only remedy for a missing or stale one. Since the 2026-10-07 amendment the default Build mode is `whole`, Chapter files are made by `/create-chapter`, and `/chapter-builder` refuses a whole-built Chapter (`chapter-builder.md:44-49`, command-law line 105). For a missing whole-built Chapter file the remedy cannot work. The compile commands agree with Part 2 Rule 5.3.5 as it stands, so the stale text is shared with that rule.
- Why Minor: the test of staleness still works for whole-built Chapters and the stop-and-list step is right; only the named remedy is wrong.

### HC02-F04 | Minor | category 4 | STRUCTURAL: no
- File: `.claude/commands/next-phase.md:60-65`.
- Evidence: "Run `/next-area` for the new Phase's opening Area, with `--first-of-phase`, `--first-of-section` and `--first-of-chapter`"
- What is wrong: Step 5 has one route, the Area pipeline, and no `/create-chapter` route. The Chapter Spec default Build mode is `whole`, and `/next-area` refuses a Chapter built whole (command-law line 105). `next-chapter.md` and `start-story.md` give both routes in their descriptions.
- Why Minor: the refusal is clean, the command is human-only and rare, and no Phase 2 spec chain exists yet. See FOR ANOTHER INSTANCE for `next-part` and `next-section`.

### HC02-F05 | Minor | category 4 | STRUCTURAL: no
- File: `.claude/commands/restore-archive.md:13-14`. Also at `reset-phase.md:42-48`, `redraft-area.md` (whole file), `force-ledger-audit.md:101-136`, `update-ledger.md:44`.
- Evidence: "puts that folder's file pairs (`area-NN.docx` and `area-NN.md`) back at the paths they came from"
- What is wrong: the whole-built Chapter path (no Area files, rows `WRITTEN(P.S.N.CCC)`, one CDL-2 block per Chapter) is written out in reset-chapter, rewind-to, redraft-chapter, revise-chapter and status, but not here. `/restore-archive` is the named way back for archives that hold `Chapter NNN - <Name>` pairs (`rewind-to.md:31` and `:63-66`, the scripts guardrail line 57-58) yet it speaks only of Area pairs, `WRITTEN` rows and per-Area scores. `/reset-phase` rolls rows back from `WRITTEN` and removes per-Area scores only. `/redraft-area` has no refusal for an Area reference inside a whole-built Chapter (`/rewind-to` has one). The Gate 2 steps of `/force-ledger-audit` are Area-only. `update-ledger.md:44` says "`/revise-area` is needed only for a Chapter name" with no `/revise-chapter`.
- Why Minor: a file move works for any pair, and the command law's Escalation says to stop and report when a documented sequence cannot be completed.

### HC02-F06 | Minor | category 4 | STRUCTURAL: no
- File: `.claude/commands/rewind-to.md:50-51`.
- Evidence: "a spec that ends at or before the target keeps its status.. Invoke" (the next line starts "**area-scorer** to remove the scores")
- What is wrong: the numbered marker of a Step 4 is lost. The area-scorer instruction is fused onto the end of Step 3 after a double full stop and lacks the "launched together with Step 3" wording that reset-chapter, reset-phase, reset-story and restore-archive give their area-scorer step. The file's own recovery text speaks only of Steps 2 and 3.

### HC02-F07 | Minor | category 4 | STRUCTURAL: no
- File: `.claude/commands/revise-chapter.md:111`.
- Evidence: "with `--overwrite` (this command and `/redraft-chapter` are the only ones that pass it)"
- What is wrong: `redraft-chapter.md:37` says its write "needs no `--overwrite`", and `chapter-builder.md:74`, `compile-phase.md:21`, `compile-novel.md:22` pass it after a confirmed replace. The script accepts the flag in each case, so this is wording only.

### HC02-F08 | Info | category 4
- `.claude/commands/pause.md:16-21`: "A new session starts again at `/next-area` Step 0 ... finish the Step 6 and 7 lanes". It describes only the by-Area pipeline and says nothing of a `/create-chapter` build (staged text in `.claude/temp/`, Gate 2 lanes). The general first sentence still applies.

### HC02-F09 | Info | category 4
- Display forms: `compile-phase.md:9` "`[COMPILE PHASE]` (C-25)" against table `[COMPILE PHASE: N]`; `reset-chapter.md:10` "`[RESET CHAPTER]` (C-22)" against table `[RESET CHAPTER: ref]`; `area-history.md:3` `argument-hint: <N>` while `:15` says "N defaults to 5 when absent". No behaviour depends on them.

### HC02-F10 | Info | category 4
- `.claude/commands/redraft-chapter.md:27`: "(Amended 2026-10-07, for example Chapter 002)". The story is unwritten, so that Chapter no longer exists. Harmless example.

### HC02-F11 | Info | category 4
- `.claude/commands/revise-area.md:71-72` and `revise-chapter.md:78-79` restate what Check #8 (8-V), #18 and #22 (22-D) look for. `guardrail-command-law.md:121-123` says a command "does not restate what Gate 1 checks". The copies agree with `guardrails/_index.md` and the gate law today; they are copies that can drift.

### HC02-F12 | Info | category 4
- `.claude/commands/run-canon-audit.md:34-35`: "Launch **five continuity-checker agents in parallel** (single message, five Agent calls)". This run splits each lane over many instances by file group (protocol introduction), which the command does not describe; the "files it did not read" and PARTIAL rules still cover a lane that cannot read everything.

### HC02-F13 | Info | category 4
- `.claude/commands/compile-phase-md.md:14-15` and `compile-novel-md.md:12-14`: the `.md` joins are "a plain file-concatenation step" with no script. `guardrail-authorized-scripts-only.md` script 1 covers only the `.docx` `assemble`, and its prohibition names Area and Chapter output files, not `phase-N-complete.md` or `starward-saga-complete.md`. Neither authorised nor forbidden.

### HC02-F14 | Info | category 4
- `.claude/commands/run-canon-audit.md:3`: `argument-hint: [chapter or section for the FCIA pass]` is unquoted, so YAML reads it as a one-item list. Every other command with a bracketed hint quotes it (`"[chapter reference]"` and the rest).

## FOR ANOTHER INSTANCE
- HC01: `next-part.md` and `next-section.md` have no mention of `/create-chapter` (Grep count 0 each) while their descriptions say they write the opening Area; same pattern as HC02-F04.
- Skill instance for Part 2: `skills/narration-novel-book-structure-law/SKILL.md:639` (Rule 5.3.5, amended 2026-10-07) says a Chapter file "is rebuilt only by `/chapter-builder`"; stale beside script 6 whole mode (root of HC02-F03).
- Skill instance for Part 2: `SKILL.md:628` (Rule 5.3.2a) says the archive is "never read, listed or counted by any command (except that `/restore-archive` lists paths under it)", but `/reset-chapter`, `/reset-phase`, `/reset-story` and `/hard-reset` list and count archived pairs before deleting them, which the same rule says a reset does.
- CG01: `guardrails/_index.md:86` says "43 skills" and `:95` says "42 in total"; the disk holds 44 skill folders (Glob, and the protocol's own count). Not checked further.

## NOT READ
None. All 39 files of the group were read in full, first line to last.

## Counts
Critical 0 · Major 0 · Minor 7 · Info 7


