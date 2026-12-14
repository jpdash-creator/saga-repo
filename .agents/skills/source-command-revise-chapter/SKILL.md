---
name: source-command-revise-chapter
description: "Revise one whole-built Chapter in place (a targeted change request): chapter-editor edits the written Chapter text, Gate 1 re-runs, the author confirms, the old pair is archived and the new pair is written with --overwrite."
---

# /revise-chapter

Use for /revise-chapter. Read [.claude/commands/revise-chapter.md](../../../.claude/commands/revise-chapter.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.

Canon graph, required: follow [.claude/guardrails/tools/guardrail-canon-graph.md](../../../.claude/guardrails/tools/guardrail-canon-graph.md) — search `canon-graph/lookup/` before choosing what to read, and run `python -X utf8 canon-graph/scripts/refresh.py` after any write.
