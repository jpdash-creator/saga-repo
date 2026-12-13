# Starward Saga

The tracked `.claude/` tree is the project source of truth. In Codex, treat
`.agents/skills/source-command-*/SKILL.md` as command discovery entries. When a
Saga command is invoked, read the current matching `.claude/commands/<command>.md`
and its prerequisites. For a Saga canon skill, read the matching
`.claude/skills/<skill>/SKILL.md`. Use the tracked `.claude/agents/<role>.md`
for current role instructions and the local Codex entries for runtime setup.
Resolve migrated references such as `.Codex/tools/`, `.Codex/guardrails/`,
`.Codex/story-memory/`, and `.Codex/canon-manifest/` under `.claude/`.

For routine writing, follow the invoked command's scoped read set. Use the
current Chapter Spec, the preceding prose and current ledger state it calls for,
and the relevant entries in `.claude/canon-manifest/skill-index.json` to locate
governing canon. Read the authoritative sections and any full documents that
the command requires. Use `/load-canon` for a full-state refresh and
`/run-canon-audit` for a full canon audit.
