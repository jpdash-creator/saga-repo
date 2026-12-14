---
name: source-command-restore-archive
description: "Move the Area files (or the Chapter file pair of a whole-built Chapter) of one archive folder back to their original places, then reconcile the ledgers, set the spec Area blocks back to WRITTEN and score the restored Areas again. Human-invocation only."
---

# /restore-archive

Use only when the author explicitly invokes /restore-archive. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/restore-archive.md](../../../.claude/commands/restore-archive.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
