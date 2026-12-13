# /run-canon-audit 2026-12-13 (second run): instance HC01 log

- Instance: HC01
- Lane: Harness: commands (protocol section F)
- Category: 4 (Commands)
- Date: 2026-12-13
- Mode: read-only. This file is the only file HC01 writes.

## File group (under `.claude\commands\`), all read in full
- READ IN FULL: .claude/commands/chapter-spec.md (631 lines)
- READ IN FULL: .claude/commands/section-spec.md (645 lines)
- READ IN FULL: .claude/commands/part-spec.md (534 lines)
- READ IN FULL: .claude/commands/next-area.md (461 lines)
- READ IN FULL: .claude/commands/create-chapter.md (418 lines)
- READ IN FULL: .claude/commands/start-story.md (206 lines)
- READ IN FULL: .claude/commands/next-chapter.md (155 lines)
- READ IN FULL: .claude/commands/next-part.md (191 lines)
- READ IN FULL: .claude/commands/next-section.md (269 lines)

Lane guardrails read: _index.md, guardrail-canon-scorecard.md, guardrail-command-law.md,
guardrail-deprecated-commands.md, guardrail-plan-then-auto-execution.md,
guardrail-authorized-scripts-only.md, guardrail-prohibited-creative-acts.md.
AL-6 grep of commands/ for the forbidden realm terms: no hits.
Checked and clean: command codes C-3, C-4, C-6, C-7, C-8, C-39 to C-42 agree with command-law; frontmatter
flags agree with the classification; confirm tokens present; chapter_builder.py and area writer subcommands
and flags named by these commands exist. Story unwritten by design.

## Findings

### HC01-F01 · Major · category 4 · STRUCTURAL: yes
- File: .claude/commands/chapter-spec.md:313-320, 367-384
- Evidence: "The default offered is the sum of the Area size targets" (:314); stretch "`none` (`(Recommended)`...)
  plus SKIP, which records `none`" (:377-381).
- Against: skills/spec-story-specification-law/SKILL.md:376 (Rule 2.3.9, Canon Amendment 2026-12-12): unless the
  author states another figure, a `whole` Chapter takes 3,000 words per Area block with `Budget stretch: up to
  0.72 of target` on every block.
- Wrong: the build command never offers the standing figure; it offers 1,600/1,800/2,000 and stretch none, and a
  SKIP records none. A new whole Chapter Spec (the default mode) would be built against the author's standing figure.
- Also at (size wording): start-story.md:89, next-chapter.md:98-99, next-part.md:139, next-section.md:208.

### HC01-F02 · Minor · category 4 · STRUCTURAL: yes
- File: .claude/commands/section-spec.md:329-334 vs :339
- Evidence: "outline-planner, at this command's direction, writes the spec file ... and updates the Section Specs
  row" against "The registry row and the session-log line are written by this command, not by outline-planner."
- agents/outline-planner.md:311-312 agrees with the second sentence.
- Also at: part-spec.md:306-315 vs :318-319.

### HC01-F03 · Minor · category 4 · STRUCTURAL: yes
- File: .claude/commands/create-chapter.md:66-67 vs :328-330 and :395-396
- Evidence: "stale or foreign file: show it and ask the author before going on; nothing is replaced without
  `--overwrite`" against "`--overwrite` is given only by `/revise-chapter` ... here a file already on disk is a refusal."
- Wrong: after the author says go on, the whole draft and Gate 1 run and the write is then refused, with no stated
  way to clear the file. The failure step "remove the file the script may have written" (:395) does not exclude
  the file that was there before.

### HC01-F04 · Minor · rule owner is Part 38 (category 1) · STRUCTURAL: yes
- File: .claude/commands/section-spec.md:139-141 "Never here: tone, voice, pacing" vs :88-89 and :480-488
  (Novel-Part Pacing asked and stored).
- Root: skills/spec-story-specification-law/SKILL.md:1177 (Rule 10.3.8 "Pacing, which is decided in the Chapter
  Spec for each Area") beside Rule 10.3.9 (:1160). "Area pacing" is the evident meaning; the word is unqualified.

### HC01-F05 · Info
- chapter-spec.md:333-334: doubled "The ... The planner proposes" (edit residue).

### HC01-F06 · Info
- section-spec.md:159-164 names `/next-section`, `/next-area` as readers of the Epigraph and omits
  `/create-chapter`, which passes it for a whole-built Chapter (create-chapter.md:322-327).

## For another instance
- Part 38 Rule 10.3.8 vs 10.3.9 (SK instance for spec-story-specification-law); see F04.
- next-section.md:133-165 follows guardrail-fcia.md:30-35, area-scorer.md:206-222 and Part 38 Rule 3.7.2 in
  naming only "Areas" for the Section-close reviews; none says how a whole-built Chapter (no Area files, the
  default) is read for the reader pass's "three Areas" (agents and guardrail instances).

## Not read
None.
