---
description: Preview the current Chapter's written Areas assembled together, without exporting a final file.
user-invocable: true
---

# `/preview-chapter`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv` for the spec and ledger files in scope, `names.tsv` for each entity they name. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[PREVIEW CHAPTER]` (C-31). Read-only — assembles the current
Chapter's already-written Areas (`chapter-NNN/area-NN.md`) in order for review (never the `_archive` folder), without writing/concatenating the
Chapter's per-Area files into an output document (see `/chapter-builder` for the condensed Chapter file).
The Areas are shown as the reader will see them: each Area under its Area Title Block (icon, title
and reference code) and its date line, in Area order, as the Areas stand in their per-Area files (the Chapter file made by `/chapter-builder` has no Area Title Blocks). If an Area file lacks its title block,
name the file and show it as written. A Chapter built whole by `/create-chapter` has no Area files: the preview then shows the written Chapter
file (`Chapter NNN - <Name>.md` in the Novel-Part folder) as it stands, with its hidden `<!-- AREA NN -->`
markers shown as small `Area NN` labels so the joins can be read, and reports the Chapter-level word count
against its band; there is no Area list. The preview ends by noting whether the Chapter is still open
(an Area row of the Chapter Spec is not yet `WRITTEN` or `DROPPED`; this is the Area row status, not the spec status).
