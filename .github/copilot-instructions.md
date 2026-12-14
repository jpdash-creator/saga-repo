# Starward Saga: instructions for GitHub Copilot

Read [AGENTS.md](../AGENTS.md) and follow it in full; it is the entry point for every tool here. The
tracked `.claude/` tree is the source of truth: a Saga command is `.claude/commands/<command>.md`, a
canon rulebook is `.claude/skills/<skill>/SKILL.md`, a role is `.claude/agents/<role>.md`. Where one
of them names a Claude-only tool, use Copilot's equivalent; keep every approval gate.

## Canon graph (required, every tool)

`.claude/guardrails/tools/guardrail-canon-graph.md` binds Claude Code, Codex and GitHub Copilot alike. In short:

1. Before choosing what to read, search the text lookups in `canon-graph/lookup/` for the Parts,
   Rules, names, ids or files the task touches. Lines are `key<TAB>relation<TAB>file:line`.
2. The graph points; the files decide. It is never canon.
3. After anything writes to the repository, run `python -X utf8 canon-graph/scripts/refresh.py` once
   and review its result before reporting the work done.
4. After a completed Chapter, run the changed-files AI pass (section 4 of the guardrail).
