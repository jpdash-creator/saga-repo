---
name: source-command-status
description: "Report the current position in the Starward Saga (Phase/Section/Novel-Part/Chapter/Area), the story clock (the date of the last written Area), the spec chain's statuses (Section Spec, Novel-Part Spec, Chapter Spec) with the current Novel-Part's Chapter-list progress, open ledger obligations, and Section density trend."
---

# /status

Use for /status. Read [.claude/commands/status.md](../../../.claude/commands/status.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
