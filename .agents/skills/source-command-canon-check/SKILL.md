---
name: source-command-canon-check
description: "Check a specific passage or claim against canon without running a full audit -- a targeted, single-question version of /run-canon-audit."
---

# /canon-check

Use for /canon-check. Read [.claude/commands/canon-check.md](../../../.claude/commands/canon-check.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
