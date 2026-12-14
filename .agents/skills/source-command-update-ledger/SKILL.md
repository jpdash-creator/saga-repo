---
name: source-command-update-ledger
description: "Manually update a specific entity's ledger entry outside the normal post-write flow (e.g. to correct or enrich a field directly)."
---

# /update-ledger

Use for /update-ledger. Read [.claude/commands/update-ledger.md](../../../.claude/commands/update-ledger.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
