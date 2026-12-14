---
name: source-command-load-canon
description: "Read-only session initialization -- load the guardrails, the canon manifest, the story-memory ledger indexes, the story-spec registry, the active Section Spec, Novel-Part Spec and Chapter Spec (each in full), and the current position with its current Area window and last Chapter (all other written Areas are listed by file name) to establish full current state."
---

# /load-canon

Use for /load-canon. Read [.claude/commands/load-canon.md](../../../.claude/commands/load-canon.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
