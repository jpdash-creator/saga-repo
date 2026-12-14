# Guardrail: Forced-Read Discipline (Never Recall the Canon Manifest From Memory)

**Source:** this guardrail (the manifest has no skill file) · Canon v10.0
**Applies to:** all 5 agents, but binds the Continuity Checker most directly

## The rule

The canon manifest (`.claude/canon-manifest/*.json`, the canon's
knowledge graph) must be **physically re-read from disk**, never answered from memory or
from what a prior turn's summary said, at three fixed checkpoints:

1. **Pre-Area Read** — by the Continuity Checker, run beside the drafting and finished
   before the draft is evaluated.
2. **Gate 1 Audit Pass** — when the Continuity Checker consults the dependency graph to
   verify cross-Part consistency.
3. **Gate 2 Audit Pass** — when the Continuity Checker re-verifies against the manifest a
   second time, after the file is written, not just once before drafting.

**What a checkpoint read consists of.** Each read is targeted, and it is still a real
re-read from disk, never from memory:

- `dependency-graph.json`, `domain-map.json` and `ledger-architecture-map.json` are read in
  full (about 4300 lines together; the figure changes when the manifest is rebuilt, and the read is in full whatever the size).
- `skill-index.json` is read only for the Part and Area rows the Area touches, found by
  searching the file in that turn.
- At checkpoints 1 and 2, canon skills and ledgers are read by the routed rule of
  "Gate 1 source reads" below. At checkpoint 3 (Gate 2), every Part skill and every ledger it
  checks is still read in full.
- At Gate 1 the read belongs to the 24-check instance. The Area flow review instance
  (Check #16 dimension 16-J) checks no cross-Part edge and makes no manifest re-read.
- **Spec reads are not part of this manifest rule, and one exception to the read-in-full rule
  applies to them (Part 38 Rule 9.9.2).** The
  per-Area agents (Area Maker, Area Scorer, both Gate 1 checker instances, and the Outline
  Planner when it plans one Area) read the Chapter Spec in full and, from its Novel-Part Spec,
  only the header block and the closing-state block; the Section Spec is not read. That is an
  explicit exception to "every mandatory read stays in full", and it cuts nothing down: those
  upper-spec reads are simply not mandatory for a per-Area agent, because the Chapter Spec
  carries what it needs from above, each item's source recorded in its Audit and Settlement Notes. An agent that BUILDS or
  audits a spec still reads the whole chain above that spec in full.

Omission of any of these three reads is a **blocking FAIL / Critical Violation**, not a
minor note. This is the single most load-bearing anti-hallucination rule in the whole
system: it exists specifically because an agent's confident recollection of "what the
knowledge graph probably says" is exactly the failure mode this project was restructured to
eliminate (see the "skill grain" decision — the same principle, applied to the manifest itself).

## Gate 1 source reads (routed; Author ruling, 2026-12-14)

This section owns what the Gate 1 checker reads, at checkpoints 1 and 2, in the Area pipeline, in
the Whole-Chapter Gate 1 and in every re-audit. It replaces the older "every Part skill and every
ledger is read in full" for Gate 1 only. It does not change what a drafting, editing, scoring,
planning, spec-audit, Gate 2 or canon-audit pass reads.

### Kept in every Gate 1

- The text under audit is read in full (the whole staged Chapter, or the Area with its Area
  window), with the confirmed Chapter Spec in full, the Novel-Part Spec's header and closing-state
  blocks, and the required preceding prose.
- All 24 checks run, and every canon Part (2–33 and 35–45) gets an explicit Triggered,
  Not Triggered or N/A result.
- The guardrail files that define the checks are read as before. They are the checks, not the
  sources being routed.
- The full chapter audit is printed in chat before `[CONFIRM WRITE]`
  (`guardrails/commands/guardrail-command-law.md`, Gate 1 Chat Delivery format).

### Route through the manifest and the index

Never route from memory or from a guessed folder name, Part number or file name.

1. **Parts.** `domain-map.json` names what each Part governs. Read it against the text and the
   spec to give every Part its result. A Not Triggered or N/A result may rest on the manifest and
   index rows alone; where those rows leave doubt, read the section and then decide.
2. **Sections.** For each scene (each Area block) and each of the 24 checks, find the governing
   Part and Area in `skill-index.json` (`part`, `areas[].area`, `title`, `anchor`, `output_path`).
   The Part, Area and Rule citations in the check's own definition are the minimum. Add the targets
   of `related[]` edges and `dependency-graph.json` rows whose topic is on the page, following
   `HARD` edges first; an edge whose topic is not on the page is not read.
3. **Read the section.** Search the skill file for the Area's `## Area N` heading and read from it
   to the next `## ` heading that is not inside a code block, with the file's opening overview. Never cut a section by the index's
   `line_count`, which is approximate. A check with no Area of its own (a form rule, a count) is
   read from its guardrail and the Rules it cites.
4. **Ledger records.** `ledger-architecture-map.json` names the folder, and that folder's
   `_index.md` names the entity's file or row. Read the record of everything the chapter actually
   uses: every person, Named Move, named item, place, collective, monster and agreement that the
   text names or the Chapter Spec plans, on the page or off it, and the calendar ledger's Current
   Position block and Open Chapter row. An entity file is read whole; a shared registry is read by
   its matching rows. Name-collision and register scans stay searches across every registry they
   cover. For Chapter 001 this includes Varys, Valia, both named moves, the palace, the Peg Room
   and the calendar; that list is an example, and the text and spec decide the list each time.

### The canon graph (lookup aid)

The lookup step is required and is owned by `.claude/guardrails/tools/guardrail-canon-graph.md`; the Source Map names the lookups made. Text lookups are in `canon-graph/lookup/`.

`canon-graph/graph.json` is a generated graph in graphify's format: a node for every
sentence, table row, code line and CSV row id in the repository, linked to the Parts, Areas, Rules,
checks, commands, files and ledger names it cites. Each `skill-index.json` Area also carries
`start_line`, `end_line` and `cites` (the other Parts and Areas its text names). Use them to find
sources to route to; a `cites` entry is a candidate, read when its topic is on the page. The graph
is never read whole and is never canon: a result rests on the text of the skill or ledger itself.
Links marked `INFERRED` or `AMBIGUOUS` are leads to check. A graph that disagrees with a file is
stale, and the file stands. `canon-graph/unresolved.tsv` beside it lists references that lead nowhere; one that
the chapter's routed sources carry is an expansion trigger.

### Expand to whole documents

Read the whole of every document involved (the Part skill, the ledger file or registry, the spec
or the guardrail) when any of these is true:

1. **Rules conflict:** two routed sources, or a source and the text or spec, cannot both hold.
2. **A reference cannot be resolved:** an index row, anchor, edge, cited Rule or ledger name leads
   nowhere or to something other than what it says. A name the text introduces for the first time is
   not this; it is handled by the naming checks.
3. **A canon change affects the chapter:** a routed skill, guardrail or ledger record changed after
   the Chapter Spec's `Confirmed` date. The orchestrating command, which has a shell, passes the
   checker the changed files (`git log --since="<Confirmed date>" --name-only` and
   `git status --porcelain` over `.claude/skills`, `.claude/guardrails`, `.claude/canon-manifest`
   and `.claude/story-memory/ledger-*`). The checker also searches the routed files for
   `Canon Amendment` and `Author ruling` dates on or after that day. When no list was passed, ask
   for it before auditing.

A conflict or an unresolved reference that survives the whole-document read is reported and put to
the author, never settled by the checker. A wrong manifest or index row is a CCIA finding.

### Report the routing

The Post-Draft Audit Report carries a **Source Map**: each check and each scene with the sections
read for it (`skill §Area N`), the ledger records read, and one line for every ledger folder
(records read, or not used). Every expansion is highlighted on its own line, above the map, as
`**EXPANDED:** <document>: <reason 1, 2 or 3>: <what was found>`; when there was none, say
`Expansions: none`. A source not in the map was not read, and no result may rest on it.

## Hard rules

- A cross-reference cited in a skill's "Cross-References" table, an agent's reasoning, or an
  audit report must trace back to an actual row read from `canon-manifest/dependency-graph.json`,
  `domain-map.json`, or `skill-index.json` in *that same turn* — not to a remembered impression of it.
- The Symbolic layer (formal dependency/edge facts) always prevails over any semantic/
  similarity-style inference in a conflict — semantic similarity is advisory only, never
  authoritative.

## Escalation

If the manifest appears stale, incomplete, or contradicts what a skill file says, that is a
CCIA-worthy finding — report it, don't silently patch around it.
