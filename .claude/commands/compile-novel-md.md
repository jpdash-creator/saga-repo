---
description: Assemble every completed Phase's Markdown file into a single full-novel compiled Markdown file.
argument-hint: "[no argument: every completed Phase is joined]"
user-invocable: true
---

# `/compile-novel-md`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Markdown counterpart to `/compile-novel`. It has no command code. The compiled file is produced by
joining the Phase-level Markdown files `phase-N-complete.md` (themselves made on demand by
`/compile-phase-md`, C-26), in Phase order, into `starward-saga-complete.md` at the root of
`projects/novel-starward-saga/`. `area_md_creator.py` writes only the per-Area `chapter-NNN/area-NN.md`
substrate and has no Phase- or novel-level function, so the join itself is a plain
file-concatenation step, as in `/compile-phase-md`. This is the largest-scope compile: confirm it is
genuinely intended (most sessions will use `/chapter-builder` or `/compile-phase-md` instead)
before running.

## Sequence

1. Confirm every Phase to be included has an up-to-date `phase-N-complete.md` from
   `/compile-phase-md`: test each existing file by Part 2 Rule 5.3.5 (a Chapter file or per-Area
   file of the Phase newer than it, by file modification time only, makes it
   stale) (Canon Amendment 2026-12-15). Compile any Phase that has none, recompile any stale one first, and report which were regenerated (`/compile-phase-md` stops when a Chapter
   file is missing or stale; the remedy is the one it names for each Chapter: `/chapter-builder` for a Chapter
   built by Area; for one built whole, `/create-chapter` while the Chapter is unbuilt, or `/restore-archive` when its file pair was archived). Nothing is condensed here. The `_archive` folder is never read.
2. Join the Phase files, in Phase order (numbers sorted as integers), into
   `projects/novel-starward-saga/starward-saga-complete.md`. If that file already exists, replace it
   only after the author has confirmed.
3. Report the output path.
