---
name: source-command-rewind-to
description: "Roll the story back to the end of a specific prior Area, Chapter or Section, archiving everything written after it as non-canonical. Destructive. Human-invocation only."
---

# /rewind-to

Use only when the author explicitly invokes /rewind-to. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/rewind-to.md](../../../.claude/commands/rewind-to.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
