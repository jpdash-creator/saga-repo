---
name: source-command-hard-reset
description: "Full wipe -- clears all written Areas, deletes every spec (Section Specs, Novel-Part Specs and Chapter Specs), empties every ledger's event log while keeping its description, and wipes agent memory. Ledger entity files are never deleted. Destructive. Human-invocation only."
---

# /hard-reset

Use only when the author explicitly invokes /hard-reset. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/hard-reset.md](../../../.claude/commands/hard-reset.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
