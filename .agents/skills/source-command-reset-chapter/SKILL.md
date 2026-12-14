---
name: source-command-reset-chapter
description: "Delete all written Areas in one Chapter only (the named Chapter, default the current one), then re-open it for a fresh draft. Destructive within scope. Human-invocation only."
---

# /reset-chapter

Use only when the author explicitly invokes /reset-chapter. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/reset-chapter.md](../../../.claude/commands/reset-chapter.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
