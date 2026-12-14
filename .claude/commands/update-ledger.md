---
description: Manually update a specific entity's ledger entry outside the normal post-write flow (e.g. to correct or enrich a field directly).
argument-hint: <entity name>
user-invocable: true
---

# `/update-ledger`

## Canon graph (required)

**Find it through the graph.** Start with `names.tsv` (the entity's record and every mention). Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[UPDATE LEDGER: entity]` (C-15). See
`.claude/guardrails/commands/guardrail-plan-then-auto-execution.md` for this command's Plan
Mode → Auto Mode execution shape.

## Plan Mode → Auto Mode

Step 2 (the correction confirmation) is this command's **Plan Mode** — the exact example
named in the guardrail itself: whether this is a routine enrichment or actually contradicts
a Baseline field (requiring a Canon Amendment instead of a routine update) is asked and
resolved here before anything is applied. Once resolved, Step 3 runs in **Auto Mode** — but
Auto Mode never waives the Step 2 stop itself: a Baseline-field contradiction still halts
for an explicit amendment decision every time, never silently proceeds
(`guardrails/commands/guardrail-plan-then-auto-execution.md`).

## Sequence

1. Invoke **continuity-checker** to read the entity's current ledger file. If the author's
   message did not state the change, ask the author for it before going on.
2. Confirm the proposed change: enrichment of a blank/Living field is fine; contradicting an
   existing Baseline (B) field requires a formal Canon Amendment, not a routine update
   (`.claude/guardrails/ledger/guardrail-ledger-schema-law.md`) — stop and ask if that's what's
   being requested. Three further rules apply: a Section 12 entry is never edited (append a
   superseding entry); a change to Section 11.2, 11.3 or 11.6, which are Baseline, goes through a
   Check #21 ruling or a Canon Amendment; and if the new value differs from what a written Area
   or a whole-built Chapter file (`Chapter NNN - <Name>.md`) shows, name that Area and offer
   `/revise-area` for it, or name that Chapter and offer `/revise-chapter` (the ledger beats the text on conflict,
   so it would otherwise win with no follow-up).
3. Show each field changed as old to new, then apply the change and append the old value to the
   file's changelog line (`Updated <date>: <old> to <new>, <reason>`). Update `Last Updated` /
   `Ledger Version`, and regenerate the folder's `_index.md` entry for this file. An agreed Canon
   Amendment is applied by the Canon Amendment procedure in
   `.claude/guardrails/ledger/guardrail-ledger-schema-law.md`, which appends `Amended <date>: ...`
   to the same changelog.

## Rename pass (Part 28 Rule 18.4.4)

Retitling a delivered Chapter or Area is one pass of this command with the container as the entity. The author names the old and the new name, and that ruling is the Canon amendment Step 2 asks for. The pass rewrites the old name to the new one in every ledger event row that carries one of the container's Reference Codes and the old name (a row holds the code and that unit's title only, Part 28 Rule 18.3.4, Canon Amendment 2026-12-15) and changes nothing else. For an Area rename and a Chapter rename alike, `/revise-area` is then needed for every written Area file whose Area Title Block (an Area name) or Chapter Header Block (a Chapter name) carries the old name. How the file pair of a Chapter built whole (one Chapter file and no Area files) takes a new name is `OPEN-AUTHOR`: no route is set, and the author rules it when such a rename is first needed (author, 2026-12-12).

## Final step: graph update and review (required)

After the last ledger write, a rename pass included. This run is not reported complete until it passes.

```powershell
python -X utf8 canon-graph/scripts/refresh.py
```

Then review it (`guardrails/tools/guardrail-canon-graph.md`, section 3a): the run exits clean;
`canon-graph/unresolved.tsv` has no new line (fix it, or put it to the author); and each file, name
and id this run wrote is found by a search of `canon-graph/lookup/`. Report one line:
`Graph: refreshed; unresolved <n>; checked <what>`.

## Failure/abort

Never silently contradict a Baseline field — surface it as an amendment decision instead.
