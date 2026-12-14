---
description: Interrupt an in-progress command sequence cleanly, without writing a partial file or a partial ledger update.
user-invocable: true
---

# `/pause`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv` for the files of the interrupted run. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[PAUSE]` (C-34). The sole mid-execution interrupt.

## Behavior

Stop the current sequence at the next safe boundary (never mid-file-write). If a Gate 1
audit was already shown but not yet confirmed, leave it pending rather than discarding it.
A pending draft is held only in this conversation (no file holds it), so it survives only
inside the same conversation, where the author can still confirm it or abandon it. A new
session starts again at `/next-area` Step 0; answers given before Gate 2 are held only in the
conversation and are asked again in a new session, because the Chapter Spec records them at the
Gate 2 as-built sync. Running `/next-area` again abandons the pending draft.
If the two Area files are already written, finish the Step 6 and 7 lanes before stopping, or leave
the Area to be repaired by `/force-ledger-audit` (`/status` lists it as `incomplete Gate 2`).
A Chapter being built whole by `/create-chapter` is paused the same way. Its pending text is staged
in `.claude/temp/` (an input, not a Chapter file), and nothing is written or updated for it until
`[CONFIRM WRITE]`; a new session starts again at `/create-chapter`. If the Chapter file pair is
already written, finish the three Gate 2 lanes (its Step 8) before stopping, or leave the Chapter to
be repaired by `/force-ledger-audit` (`/status` lists it as `incomplete Gate 2 at P.S.N.CCC`).
Do not perform a ledger update for anything not yet confirmed at Gate 2.
