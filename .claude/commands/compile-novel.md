---
description: Assemble every completed Phase into a single full-novel compiled document.
argument-hint: "[no argument: every completed Phase is joined]"
user-invocable: true
---

# `/compile-novel`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[COMPILE NOVEL]` (C-27). The largest-scope compile — confirm
this is genuinely intended (most sessions will use `/chapter-builder` or `/compile-phase`
instead) before running.

## Sequence

1. Confirm every Phase to be included has an up-to-date compiled document from `/compile-phase`:
   test each existing `phase-N-complete.docx` by Part 2 Rule 5.3.5 (a per-Area file or Chapter
   file of the Phase newer than it, by file modification time only, makes
   it stale) (Canon Amendment 2026-12-15). Compile any Phase that has none, recompile any stale one first, and report which were regenerated. Compiling a Phase stops when a Chapter
   file is missing or stale; the remedy is the one `/compile-phase` names for each Chapter (`/chapter-builder`
   for a Chapter built by Area; for one built whole, `/create-chapter` while the Chapter is unbuilt, or `/restore-archive` when its file pair was archived), never a silent build here.
2. Assemble the full novel with the join function of `.claude/tools/area_docx_creator.py`
   (`assemble_novel_docx`), run as `python .claude/tools/area_docx_creator.py assemble --scope novel`
   (add `--overwrite` only after the author has been asked and has confirmed replacing an existing
   `starward-saga-complete.docx`, Part 2 Rule 10.9.3). It joins, in Phase order, the already-compiled Phase-level documents
   produced by `/compile-phase` into `starward-saga-complete.docx` at the root of
   `projects/novel-starward-saga/`. It also builds the novel's contents page (Part 2 Rule 10.8.1) from the
   Chapter names of every Phase (Chapters only, no Area lines); the page follows the title page of the first Phase and replaces
   the contents page of each Phase document. The script stops, naming the Phase, if a Phase file is
   missing or stale.
3. Report the output path, `projects/novel-starward-saga/starward-saga-complete.docx`.
