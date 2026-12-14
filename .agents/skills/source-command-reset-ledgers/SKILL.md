---
name: source-command-reset-ledgers
description: "Reset all story-memory ledgers, leaving written Areas untouched, via `.claude/tools/reset_story.py --ledgers-only --keep-specs --keep-agent-memory`. Destructive to ledger data. Human-invocation only."
---

# /reset-ledgers

Use only when the author explicitly invokes /reset-ledgers. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/reset-ledgers.md](../../../.claude/commands/reset-ledgers.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
