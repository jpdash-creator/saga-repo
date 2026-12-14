---
description: Run a full canon audit (CCIA + FCIA + ALCA + harness) across everything under .claude and the written Areas of the Chapter or Section you name, ending in a scorecard. The escalation target whenever an agent or command detects an unresolved conflict.
argument-hint: "[chapter or section for the FCIA pass]"
user-invocable: true
---

# `/run-canon-audit`

## Canon graph (required)

**Find it through the graph.** Start with `rules.tsv`, `areas.tsv`, `parts.tsv` and `canon-graph/unresolved.tsv`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[RUN CANON AUDIT]` (C-10). This is the general escalation
target referenced throughout the guardrails ("escalate via `/run-canon-audit`") — invoke it
whenever a conflict needs full-system verification rather than a narrow single-unit check.

## Preconditions

- See `.claude/guardrails/commands/guardrail-plan-then-auto-execution.md` for this
  command's Plan Mode → Auto Mode execution shape, default agent model/effort, mandatory
  parallelism, and progress-checkpoint relay.

## Plan Mode → Auto Mode

This command has no pre-work consultation step — it launches straight into the
audits with no author-facing questions, so Plan Mode is trivial/immediate here. Everything
from Step 1 onward runs in Auto Mode; the one mandatory stop this command preserves is the
Failure/abort escalation below, and Auto Mode never waives it — a finding that implies a
structural change is still reported for explicit decision, never auto-applied
(`guardrails/commands/guardrail-plan-then-auto-execution.md`).

## Sequence

0. **Inventory** (`.claude/guardrails/audit/guardrail-canon-scorecard.md`). The orchestrating command lists every
   file under `.claude/`, assigns each to a category, and runs the read-only Manual Ledger check
   (`python -X utf8 -B .claude/tools/manual_ledger_query.py validate`). Each lane is handed its file list, and
   the ALCA lane also gets the check output. It first runs
   `python -X utf8 canon-graph/scripts/refresh.py` and hands the CCIA lane `canon-graph/unresolved.tsv`: each
   line is a broken reference to report. Every lane instance is also handed
   `.claude/guardrails/audit/accepted-findings-register.md`: a finding that matches an entry is not raised.
1. Launch the **continuity-checker instances of every lane in parallel** (single message, one Agent
   call per instance); the lanes are independent and read-only. Each lane's file list (Step 0) is split
   across as many instances as its files need, by disjoint file groups (no file belongs to two
   instances); the run of 2026-12-12 over the whole folder used 58 instances. Every instance reports its
   findings with a severity, a file and line, and the files it did not read:
   - **CCIA** (`.claude/guardrails/audit/guardrail-ccia.md`) — governance/structure
     integrity across skills, guardrails, and the canon manifest. The Continuity Checker runs
     the CCIA docs-page check (`.claude/docs/index.html` against `commands/` and `agents/`) in
     the CCIA lane.
   - **FCIA** (`audit/guardrail-fcia.md`) — the written Areas of the Chapter or Section the
     author names (the current Section when none is named), and the Chapter file
     (`Chapter NNN - <Name>.md`) of each of its Chapters built whole, read in full from
     `projects/novel-starward-saga/` (never the `_archive` folder).
   - **ALCA Mode B** (`audit/guardrail-alca.md`) — the full AL-1–AL-10 pass: its
     ledger-facing dimensions read `.claude/story-memory/ledger-*/`, its rule-facing
     dimensions (Rule Internal Consistency, Cross-Part Consistency, Version Consistency,
     Canon-Manifest Accuracy) read the consolidated skills and `.claude/canon-manifest/`.
   - **Harness: commands** (`audit/guardrail-canon-scorecard.md`, The harness lanes) — every
     `.claude/commands/*.md` file.
   - **Harness: agents and tooling** (same section) — `agents/`, `agent-memory/`, `tools/`, `settings*.json`,
     `temp/` and loose files.
   - **Calibration check** (only when this audit follows a change to an agent file in
     `.claude/agents/` or to Part 28, 29, 36 or 39; when it is not known whether such a change
     happened, it runs) — a sixth continuity-checker agent, launched in the same message,
     runs the checker over each passage in `.claude/story-memory/calibration/`. It treats each
     passage as the Area under audit for the one check its header names, reads nothing but
     that passage and the Part the header names, and reports the passage as CAUGHT or MISSED as
     `.claude/story-memory/calibration/README.md` defines. A MISSED passage means the checker
     no longer sees that fault: it is reported for the author's decision (Failure/abort below)
     and nothing is edited to make it pass. The passages are test material: the FCIA lane never
     reads them, no ledger is updated from them, and a folder with no passages ends this lane
     at once.
   Each instance logs its own timestamped file to `.claude/story-memory/session-log/`
   (distinct files — no write conflict). This parallel launch is a binding
   requirement under `.claude/guardrails/commands/guardrail-plan-then-auto-execution.md` —
   the audits are never issued one at a time "for simplicity," and the calibration
   check, when it applies, goes in the same message.
2. Once all the agents return, produce a Unified Audit Summary from their reports (the
   calibration check adds one CAUGHT or MISSED line per passage). Merge findings that share a root cause, then
   score it as `guardrail-canon-scorecard.md` sets out: the overall score and band, a row per category, the
   findings most severe first, and the files not audited. Print it and log it to
   `.claude/story-memory/session-log/`.

## Final step: graph update and review (required)

After the Unified Audit Summary is logged, and again after every round of fixes that follows from
it, however those fixes are made. This run is not reported complete until it passes.

```powershell
python -X utf8 canon-graph/scripts/refresh.py
```

Then review it (`guardrails/tools/guardrail-canon-graph.md`, section 3a): the run exits clean;
`canon-graph/unresolved.tsv` has no new line (fix it, or put it to the author); and each file, name
and id this run wrote is found by a search of `canon-graph/lookup/`. Report one line:
`Graph: refreshed; unresolved <n>; checked <what>`.
A broken reference still open is a finding of the audit and goes into the Summary.

## Failure/abort

Any finding that implies a structural change (new skill, guardrail edit, manifest change,
schema change) is reported for explicit decision, never auto-applied.
