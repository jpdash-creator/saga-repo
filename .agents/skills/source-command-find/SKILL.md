---
name: source-command-find
description: "Search the written Areas and the ledgers for a name or phrase and list every place it appears, with references. Read-only."
---

# /find

Use for /find. Read [.claude/commands/find.md](../../../.claude/commands/find.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
