---
name: source-command-redraft-area
description: "Discard and completely redraft one Area (a full rewrite from the Chapter Spec's plan; see /revise-area for a targeted in-place revision). Destructive within scope. Human-invocation only."
---

# /redraft-area

Use only when the author explicitly invokes /redraft-area. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/redraft-area.md](../../../.claude/commands/redraft-area.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
