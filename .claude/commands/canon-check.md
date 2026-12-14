---
description: Check a specific passage or claim against canon without running a full audit -- a targeted, single-question version of /run-canon-audit.
argument-hint: <passage or claim to check>
user-invocable: true
---

# `/canon-check`

## Canon graph (required)

**Find it through the graph.** Start with `rules.tsv`, `areas.tsv`, `names.tsv` and `concepts.tsv` for the claim's terms. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[CANON CHECK: passage]` (C-20).

## Sequence

1. Identify which Part(s) govern the subject of the passage via
   `.claude/canon-manifest/skill-index.json` and `.claude/guardrails/authority/guardrail-domain-ownership.md`.
2. Invoke **continuity-checker** to read each governing Part's consolidated skill
   (named `<group>-<title>`, the one skill covering all of that Part's Areas) plus
   any relevant `.claude/story-memory/ledger-*/` entries, and verify the passage against them.
3. Report VALID / INVALID with the specific rule cited — never a vague impression. If
   genuinely ambiguous or a true Joint Domain case, say so rather than forcing a verdict.
