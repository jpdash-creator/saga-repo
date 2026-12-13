---
name: source-command-reset-story
description: "Reset written Areas/output AND all story-memory ledgers via `.claude/tools/reset_story.py --keep-specs --keep-agent-memory`. Every spec (Section Spec, Novel-Part Spec and Chapter Spec) survives with statuses rolled back (Part 38); agent memory and the canon layer are untouched. Destructive to written Areas and ledger data. Human-invocation only."
---

# /reset-story

Use only when the author explicitly invokes /reset-story. Follow the source command's confirmation and cancellation rules. Read [.claude/commands/reset-story.md](../../../.claude/commands/reset-story.md) in full before acting. Follow its current prerequisites, read scope, approval gates and failure handling. Carry the user's arguments into the source workflow. Use the available runtime equivalents for its named tools.
