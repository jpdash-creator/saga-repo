---
description: Assemble an entire Phase's Chapters into a single compiled Markdown file.
argument-hint: <phase number, default the current Phase>
user-invocable: true
---

# `/compile-phase-md`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[COMPILE PHASE MD]` (C-26). Markdown counterpart to
`/compile-phase`: the compiled file is produced by concatenating the per-Chapter
Chapter `.md` files (`Chapter NNN - <Chapter Name>.md`) in the Novel-Part folders — themselves made by `/chapter-builder` (C-24)
from the per-Area `.md` files (`chapter-NNN/area-NN.md`), per Part 2 Area 7, or by `/create-chapter` (C-42) for a Chapter built whole — for every Chapter in
the target Phase, in Section, Novel-Part and Chapter order (numbers sorted as integers). It never condenses.
`area_md_creator.py` writes only the per-Area `area-NN.md` substrate and has no chapter- or
phase-level function; the aggregation itself is a plain file-concatenation step.

## Sequence

1. Confirm every Chapter in the target Phase has an up-to-date `Chapter NNN - <Chapter Name>.md`
   in its Novel-Part folder, made by `/chapter-builder` or, for a Chapter built whole, by
   `/create-chapter` (stale by the test of Part 2 Rule 5.3.5). Do not
   build any on the fly: if a Chapter file is missing or stale, STOP, list those Chapters, and name the
   command for each by its Chapter Spec's Build mode. For `by-area` it is `/chapter-builder` (it needs
   the author's confirmation). `/chapter-builder` refuses a Chapter built whole, whose Chapter file is
   its only text: for `whole` name `/create-chapter` while the Chapter is unbuilt, or `/restore-archive`
   when its file pair was archived. Then run this command again.
2. Concatenate the Chapter `.md` files from the Novel-Part folders for the target Phase, in Section, Novel-Part and Chapter order (numbers sorted
   as integers), into `phase-N/phase-N-complete.md`. If that file already exists, replace it
   only after the author has been asked and has confirmed (Part 2 Rule 10.9.3).
3. Report the output path, `phase-N/phase-N-complete.md`.
