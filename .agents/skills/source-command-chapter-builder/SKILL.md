---
name: source-command-chapter-builder
description: "Condense a finished Chapter's Areas into one Chapter .md and .docx (50% to 60% of the Areas' characters), staged in .claude/temp for the author's review and then written into the Novel-Part folder."
---

# /chapter-builder

Use for /chapter-builder. Read [.claude/commands/chapter-builder.md](../../../.claude/commands/chapter-builder.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
