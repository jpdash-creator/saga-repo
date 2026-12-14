---
name: source-command-new-character
description: "Build the baseline record of a new hero, villain, Tier A or Tier B character, or a monster Kind or monster Individual, before they first appear. An AskUserQuestion interview that writes Character Ledger Sections 1 to 10 and then points to /character-behavior (characters) or to the Part 40 trait review (monsters)."
---

# /new-character

Use for /new-character. Read [.claude/commands/new-character.md](../../../.claude/commands/new-character.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
