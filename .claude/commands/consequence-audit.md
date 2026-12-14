---
description: Audit a character's consequence arc against the Part 27 Consequence Severity Scale to verify no consequence has been silently evaded.
argument-hint: <character name>
user-invocable: true
---

# `/consequence-audit`

## Canon graph (required)

**Find it through the graph.** Start with `names.tsv` (the entity's record and every mention) and `areas.tsv` `Part 27 Area <M>`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[CONSEQUENCE AUDIT]` (C-18).

## Sequence

1. Read `character-consequence-law` — the primary single-file read for all of Part 27
   (Consequence Severity Scale, Consequence Propagation Mechanics, Resolution Pathways).
2. Read the character's ledger entry for its Consequence Arc section.
3. Invoke **continuity-checker**, starting from the character's Canon Events Log rows (ledger
   Section 10) and reading each cited Area under its Area window (not every written Area), or,
   where a row cites a Chapter built whole (`P.S.N.CCC`), its `Chapter NNN - <Name>.md` file, to
   verify every consequence event those rows establish has either an ongoing state or a
   canon-compliant resolution pathway shown on the page — never a silent disappearance (`.claude/guardrails/authority/guardrail-prohibited-creative-acts.md`,
   Consequence Evasion; Part 27 Standard N27-6 applies even to the protagonist).
   Never read, list or count files under `_archive`; read each window file by its exact
   path.
4. Report any evaded or under-resolved consequence. List, as information only, each open CSS-3+ event
   whose IC class window (Part 27 Area 1.3) has passed with no effect shown on the page. The IC
   classes say when a consequence usually shows up; they are not a deadline. The story and the
   Chapter Spec decide when a consequence lands, and nothing here blocks an Area.

## When it runs

The author runs it. The Post-Write Ledger Update lists each CSS-7+ event written to a ledger and
prompts the author to run `/consequence-audit <character>`. It is never run automatically.
