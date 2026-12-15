---
description: Clean slate for a rewrite. Clears all written Chapters, the session log and density scores, scrubs the written history out of every ledger and spec, and leaves every spec CONFIRMED with all Areas PLANNED. Keeps every spec, every ledger entity file, every settled ruling and all agent memory. Destructive. Human-invocation only.
user-invocable: true
disable-model-invocation: true
---

# `/clean-slate`

## Canon graph (required)

**Find it through the graph.** Start with `files.tsv` (every place that cites a file to be moved or cleared) and `codes.tsv` `chapter_ref <P.S.N.CCC>`. Open each hit at its line
and read that section, not the whole file, unless a rule of this command asks for the whole file.

Per `.claude/guardrails/tools/guardrail-canon-graph.md`: first search `canon-graph/lookup/` for what this run touches, and have every agent you
launch do the same. If anything in the repository was written, by you or an agent, run
`python -X utf8 canon-graph/scripts/refresh.py` once after the last write, review its result and
`canon-graph/unresolved.tsv`, and only then report the work done.

Corresponds to canon command `[CLEAN SLATE]` (Command C-44). It is `/reset-story` followed by a
**history scrub**: `/reset-story` removes the written files and rolls statuses back, but leaves
the notes about what was written inside the ledgers and specs. This command removes those too.
It creates no script; it uses `.claude/tools/reset_story.py` with the `/reset-story` flags.

| | `/hard-reset` | `/reset-story` | `/clean-slate` |
|---|---|---|---|
| Written Areas and Chapter files, session log, density scores | cleared | cleared | cleared |
| Specs | deleted | kept, statuses rolled back | kept, statuses rolled back, history removed |
| Ledger entity files | kept | kept | kept |
| Written history in ledgers (prose notes, citations) | partly | partly | removed |
| Agent memory | wiped | kept | kept |

## Sequence

1. Confirm as `guardrails/commands/guardrail-command-law.md` requires. Ask the author, through
   `AskUserQuestion` with a Cancel option, to commit or copy `projects/` and `story-memory/`.
   Then run `.claude/tools/reset_story.py --dry-run --keep-specs --keep-agent-memory`, show the
   counts (Area files, archived pairs and exported files; the paths under `_archive` are archived files,
   two to a pair), and ask through `AskUserQuestion` with a Cancel option; the confirming answer names the
   scope in words. Both questions are always asked, as in `/hard-reset`; do not proceed on an
   inferred or implied yes.
2. Run `.claude/tools/reset_story.py --keep-specs --keep-agent-memory`. Return the density
   tracker to its empty template (**area-scorer**, only if it holds a score row).
3. Scrub, with **continuity-checker** calls launched in parallel over disjoint file groups
   (no file belongs to two calls). Each call follows the Scrub rules below. Specs, character
   ledgers (hero; side; villain and monster), location ledgers, and the other ledgers are
   separate groups.
4. Part 38 spec rollback (Rules 7.2.1 and 9.8.1): every Area `PLANNED`, every spec that was
   `COMPLETED` back to `CONFIRMED`, `_index.md` Coverage cells refreshed.
5. Verify (see below) and report counts, plus anything left for the author to decide. Stop.
   Do not chain into `/start-story` or `/create-chapter`.

## Scrub rules

**The test for every line: is this about the world or the plan, or about prose that was
written?** World and plan stay. Written history goes.

**Remove**

- Notes that report what a written page showed, wrote or counted ("the page writes...",
  "established in Area block 03", "shown on page at Chapter 5").
- Gate 1 and Gate 2 records, post-write update notes, version footers that record a write,
  as-built sync blocks, completion records, reset and rollback blocks, `Last Sync` histories.
- Citations that point at written text: `(Ref: 1.1.1.005)`, `(Ref: 1.1.1.001.02)`, "Gate 2 of
  Chapter 009, 2026-10-23".
- Behavioral drift entries (Part 39 Rule 39.41.6.2): first return a Permanent drift's prior
  value to Section 11 from the superseded-behaviors table, then empty the Section 12 log, the
  Deferred table and the superseded table to their headers.
- Section 14 Evolution Entries of every character ledger (Part 39 Rule 39.41.6.2; Canon Amendment 2026-12-15): remove
  every entry, each Reset note line recording the date and the entries removed.

**Keep**

- Every descriptive fact about a person, place, group or technology, including facts first set
  down in written prose. Drop only the provenance attached to it.
- Every author ruling and settled answer. Keep what was ruled and its date; drop the account of
  the write or audit it arose in.
- References to a **spec** as a plan ("Chapter Spec 1.1.1.004, Area 05, plans a duel"). These
  are plan references and stay. Where a ledger said something was "established" by a Chapter
  that no longer exists on disk, keep the fact and drop the claim that it was shown.
- The whole plan content of every spec: Area blocks, scene anchors, settled, deferred, skipped,
  open and variance entries that concern the plan, and names.
- Calendar Baseline and Planned windows tables. Canon skills, guardrails, canon manifest,
  calibration, agent memory, `ledger-manuals/` CSVs.

**Rewrite**

- `PRESENT TENSE STATE` that written Chapters produced (a wound, a loss, a changed rank earned
  on page) returns to the story-start state. A change the plan schedules stays in the spec only.
- Spec header: built-against stamp `story start`; `Last Updated` today; on a Chapter Spec also
  `**Last Sync:** none` (a Section Spec and a Novel-Part Spec hold no such line, Part 38 Rule 11.3.1).

When a line cannot be sorted by these rules, keep it and list it for the author. Never delete a
file. Edit by line; do not rewrite whole files.

## Verify

- No `area-NN` or `Chapter NNN - *` file under `projects/novel-starward-saga/`.
- Every `**Area status:**` line reads `PLANNED`.
- Grep the ledgers and specs for `Gate 2`, `as-built`, `rollback` and `(Ref: 1.1.` and report
  every remaining hit with the reason it stays.

## Failure/abort

Cancel, or any answer that is not the confirming one, ends the command with nothing changed.
