---
name: source-command-character-sheet
description: "Produce a readable summary character sheet for a named character, synthesized from their ledger entry across all applicable sections."
---

# /character-sheet

Use for /character-sheet. Read [.claude/commands/character-sheet.md](../../../.claude/commands/character-sheet.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
