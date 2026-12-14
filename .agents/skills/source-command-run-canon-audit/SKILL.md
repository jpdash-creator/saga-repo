---
name: source-command-run-canon-audit
description: "Run a full canon audit (CCIA + FCIA + ALCA + harness) across everything under .claude and the written Areas of the Chapter or Section you name, ending in a scorecard. The escalation target whenever an agent or command detects an unresolved conflict."
---

# /run-canon-audit

Use for /run-canon-audit. Read [.claude/commands/run-canon-audit.md](../../../.claude/commands/run-canon-audit.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
