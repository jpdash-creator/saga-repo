---
description: Display an entity's current ledger state in full.
argument-hint: <entity name>
user-invocable: true
---

# `/review-ledger`

## Canon graph (required)

**Find it through the graph.** Start with `names.tsv` (the entity's record and every mention). Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[REVIEW LEDGER: entity]` (C-14). Read-only.

## Sequence

1. Locate the entity's ledger file across `.claude/story-memory/ledger-*/` (use the relevant
   `_index.md` registries, or `.claude/canon-manifest/ledger-architecture-map.json` if the folder
   isn't obvious).
2. Read and display the file in full, noting which fields are Baseline (B) vs Living (L)
   per `.claude/guardrails/ledger/guardrail-ledger-schema-law.md`.
3. Flag anything marked "not yet established" so it's visible as a gap, not silently omitted.
