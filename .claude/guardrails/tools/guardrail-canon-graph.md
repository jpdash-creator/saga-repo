# Guardrail: The Canon Graph

**Source:** this guardrail (the graph has no skill file) · Author ruling, 2026-12-14
**Applies to:** every agent, command and skill entry, in every tool that works in this repository
(Claude Code, Codex, GitHub Copilot)

## 1. Look up first (required first step)

Before you choose what to read for a task, search the lookup files under `canon-graph/lookup/` for
the Parts, Areas, Rules, names, ids, checks, commands or files the task touches. This comes after the
instruction you were invoked with and before any canon skill or ledger read.

The lookups are plain text, one hit per line: `key<TAB>relation<TAB>file:line`. Search them with a
text search (Grep) on the key at the start of the line. Never read a lookup file whole.

| To find | Search this file | For a line starting |
|---|---|---|
| Where a Rule is defined and who cites it | `rules.tsv` | `Part 44 Rule 44.3.1` |
| An Area, its citations and related Areas | `areas.tsv` | `Part 44 Area 4` |
| A Part and what it depends on | `parts.tsv` | `Part 44` |
| A person, place, item or move: its record and mentions | `names.tsv` | `Varys` |
| A manual, move, weapon or character id | `ids/<first segment>.tsv` | `CMV-ADV-HEA-006-02` |
| Who cites a file | `files.tsv` | the repository path |
| A Gate 1 check, a command, an agent | `checks.tsv`, `commands.tsv`, `agents.tsv` | `Check 23`, `/next-area` |
| Law, threshold, layer, element, chapter reference, amendment date | `codes.tsv` | `law P30-L8` |
| A concept from the AI pass and what it connects to | `concepts.tsv` | the concept name |

`graph.json` is the full graph. It is not committed and not searchable by text; a tool with graphify
installed may also use `graphify query`, `path` or `explain` on it.

## 2. The graph points; the files decide

The graph is never canon. A hit tells you where to look: open the file at that line and read the
section the task needs. A result, a finding or a sentence of prose never rests on a lookup line.
`(inferred)` marks a link from the AI pass that the text does not state. When a lookup and a file
disagree, the file stands and the graph is stale: refresh it. A lookup never narrows a read that
another rule requires (the Gate 1 kept reads and expansion triggers, a full ledger file, a spec chain).

Name what you looked up in your report: one line, `Graph lookups: <keys searched>`, and at Gate 1 in
the Source Map. A lookup that was not made is noted in the report; it is not a check failure.

## 3. After anything writes to the repository

Whoever launched the writer refreshes the graph, once, after all its writers have finished and before
it reports the work done. This covers Gate 2, ledger updates, spec builds, canon audit fixes, resets
and any other write.

```powershell
python -X utf8 canon-graph/scripts/refresh.py
```

It takes about a minute, uses no AI and needs only Python. Then review: it must end without a failed
check, and a new line in `canon-graph/unresolved.tsv` is a broken reference to fix or to put to the
author. An agent that has no shell does not run it: it lists the files it wrote in its report.
Several parallel writers are followed by one refresh, never one each. Commit the refreshed
`canon-graph/` files together with the change that caused them.

## 4. AI links for changed files, after each Chapter

After a Chapter is written and its ledger update is done (`/create-chapter`, `/chapter-builder`,
`/revise-chapter`, `/redraft-chapter`, or the last Area of a Chapter by `/next-area`), and once per
invocation:

1. `python -X utf8 canon-graph/scripts/ai_delta.py plan` prints the chunk numbers and their size.
2. For each chunk number, one agent on the session's model at medium effort carries out
   `canon-graph/scripts/prompt_delta.md` with `CHUNK` replaced by the number; the chunks run in parallel.
3. `python -X utf8 canon-graph/scripts/ai_delta.py done`, then the refresh of section 3.

Tell the author the token estimate the plan printed. If the pass cannot run or a chunk fails, finish
the command, say which chunks are missing, and leave `done` unrun so the next pass picks them up.

## 5. Entry points

`AGENTS.md`, `.github/copilot-instructions.md`, `.codex/agents/`, `.agents/skills/`,
`.claude/agents/` and `.claude/commands/` point here. The 44 canon skills carry no note: the rule
binds whoever reads them.
