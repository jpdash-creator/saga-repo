---
description: Produce a readable summary character sheet for a named character, synthesized from their ledger entry across all applicable sections.
argument-hint: <character name>
user-invocable: true
---

# `/character-sheet`

## Canon graph (required)

**Find it through the graph.** Start with `names.tsv` (the entity's record and every mention) and `ids/` for its kit. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[CHARACTER SHEET: name]` (C-19). Read-only synthesis of
`/review-ledger`'s raw data into a human-friendly summary (identity, classification, power/
capability, ideology, psychology, consequence arc, relationships, resources, narrative role,
behavioral signature (Section 11), the drift log (Section 12), recent canon events) — does not alter the ledger.
