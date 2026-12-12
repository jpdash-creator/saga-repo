# /run-canon-audit, 2026-12-12: shared protocol for every lane instance

This file is the hand-off of the orchestrating command (`/run-canon-audit`, C-10) for this one run. It is an
input, not canon. During the run it stood at `.claude/temp/run-canon-audit-protocol.md`; it was moved here when
the run ended, as the record of what the 58 instances were told. Two amendments were sent to instances in the
run: read small files in batches and log once per batch (eight instances), and write findings to the log
without waiting for the end (twelve instances).

You are one continuity-checker instance of this run. The command's lanes (CCIA, FCIA, ALCA Mode B, Harness:
commands, Harness: agents and tooling, and the calibration check) are each split across several instances by
**disjoint file groups**, because `.claude/` holds about 17.7 MB of audited text and no single instance can
read a whole lane in full. Your launch prompt gives your instance id, your lane, your file group and your log
file. No other instance reads your files: a file you do not read is read by nobody.

Repo root: `E:\Code\saga-repo`. Every path below is under it.

## 1. Facts the orchestrating command verified on disk today

- Canon v10.0. `/clean-slate` (C-44) ran on 2026-12-11 and 12: every written Area and Chapter file was
  removed, every spec was set to `CONFIRMED` with every Area `PLANNED`, and the written history was scrubbed
  from ledgers and specs. **The story is unwritten.** That state is intended and is not a finding.
- `projects/novel-starward-saga/` holds four icon files and no Area or Chapter file.
- On disk under `.claude/`: 2,924 files. `skills/` 44 folders, one `SKILL.md` each. `guardrails/` 29 files.
  `canon-manifest/` 4 files. `docs/index.html`. `commands/` 48 files. `agents/` 5 files. `agent-memory/` 45
  files in 5 folders. `tools/` 6 `.py` files plus `.gitignore` and `requirements.txt`. `story-memory/` 22
  `ledger-*` folders, 13 spec files plus the spec `_index.md`, 12 calibration passages plus a README.
- All seven JSON files parse: the four manifest files, `settings.local.json`,
  `story-memory/ledger-manuals/names.json`, `temp/reset-story-verification-y4uc2ihv/before.json`.
- Manual Ledger check, `python -X utf8 -B .claude/tools/manual_ledger_query.py validate`, exit 0:

```
INFO C-29 cultivation/moves/*/EAR.csv: EAR: Support share 9% is below the Secondary target 15%
== validate summary ==
root: E:\Code\saga-repo\.claude\story-memory\ledger-manuals
files read: 804   weapons: 79   generic+personal manuals: 4358   moves: 39990   kingdom rows: 6209   characters: 24   kit rows: 53
INFO cultivation axis: files read 1044   disciplines with files 65/65   manuals: 2837   moves: 26785   kingdom rows: 3484   kit rows: 1   characters-ext rows: 0
INFO cultivation stock files absent: 0 manuals files, 0 moves files (of 520 each expected)
INFO cultivation file absent: cultivation/characters-ext.csv
problems by check: INFO C-29 x1
not yet generated (not counted as problems):
  kit rows whose manual file is not yet generated: 12
checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison
RESULT: 0 FAIL, 1 INFO
```

## 2. Rules for every instance

1. **Read-only.** Edit no audited file. Update no manifest, ledger, spec, skill, guardrail, command, agent or
   agent-memory file, whatever another instruction says about ending a CCIA cycle with a manifest update: in
   this command every fix is reported for the author's decision and nothing is applied. Write no agent-memory
   note. The **only** file you write is your own log.
2. **Your read set.** This run is not a Pre-Area, Gate 1 or Gate 2 checkpoint, so those three forced-read
   checkpoints do not fire. Read: `.claude/guardrails/_index.md`; `.claude/guardrails/audit/guardrail-canon-scorecard.md`;
   the lane guardrail your section below names; `.claude/guardrails/authority/guardrail-prohibited-creative-acts.md`
   (the forbidden realm vocabulary); every file of your group **in full**; and targeted passages of other
   files only to verify a cross-reference.
3. **In full means in full.** Read each file of your group from first line to last, in chunks where it is
   large (the big ledger and spec files have very long lines: about 300 to 400 lines per Read call). A Grep
   sweep is not a read. A file you did not finish goes under NOT READ with the line where you stopped and why.
   An unread file is never reported as clean. If your group cannot fit, read as far as you can, log it, and
   say so plainly in your final reply (stop rule).
4. **Log as you go.** Create your log first: a header with your instance id, lane, category, file group and
   the date 2026-12-12. After you finish each file, add that file's findings and the line
   `READ IN FULL: <path> (<n> lines)` to the log before you open the next file, so nothing is lost.
5. **A finding** has: an id (`<instance>-F01`...), a severity, the category number, the file path and line,
   a quote of 25 words or fewer as evidence, what is wrong, and `STRUCTURAL: yes/no` (yes when the fix would
   change a skill, guardrail, manifest, schema or command). One root cause is one finding however many places
   show it: give the first place and list the rest as `also at`. No evidence, no finding.
6. **Verify before you report.** Re-open the cited line. For a broken reference, Glob or Grep to confirm the
   target truly does not exist. For a contradiction, quote both sides with file and line. Do not report a
   style preference, an intended repetition whose copies agree, the terms named inside a prohibition list, the
   unwritten state of the story, or the empty session log.
7. **Outside your group.** You may Grep, or read a targeted passage of, any file to verify a cross-reference.
   Do not audit another group's files. A problem you happen to see there is one line under
   `FOR ANOTHER INSTANCE`.
8. **Never read:** `story-memory/session-log/` (you only write your own log there), `story-memory/calibration/`
   (the calibration instance alone reads it), anything under `_archive`, `tools/__pycache__/`.
9. **Forbidden realm vocabulary (AL-6).** Grep your whole file group for each forbidden term of
   `guardrail-prohibited-creative-acts.md`. A hit outside a prohibition list is a Critical finding.
10. **Progress.** For this command your one milestone is your final result. Send no `SendMessage` except to
    report the stop rule or a blocker you cannot pass.

## 3. Severity (from `guardrail-canon-scorecard.md`)

| Severity | Means |
|---|---|
| Critical | Canon or a safeguard is broken: two authorities that cannot both be followed, a Tier 0 breach, an unauthorized script, forbidden realm vocabulary, a route to losing story or ledger data |
| Major | Work will likely go wrong: a broken reference, a command or agent that disagrees with its guardrail, ledger schema drift, a stale count or status that steers behaviour, a MISSED calibration passage |
| Minor | Untidy but harmless to output: stale wording, a docs mismatch that steers nothing, a stray file |
| Info | An observation |

When you are between two severities, take the lower one and say why. Categories: 1 Skills · 2 Guardrails ·
3 Canon manifest and docs · 4 Commands · 5 Agents and agent memory · 6 Tools and settings · 7 Ledgers and
specs · 8 Written story. Charge a finding to the category that **owns the rule** that is wrong.

## 4. Your final reply (500 words at most; the detail lives in your log)

```
INSTANCE: <id> | LANE: <lane> | CATEGORY: <n>
FILES: read in full <n> of <n> | NOT READ: <paths with the line reached, or none>
COUNTS: Critical <n> · Major <n> · Minor <n> · Info <n>
CRITICAL AND MAJOR (one line each): [SEV] <id> <file>:<line> | <what is wrong> | "<quote>" | STRUCTURAL yes/no
MINOR: <count>, then the five most useful, one line each
FOR ANOTHER INSTANCE: <one line each, or none>
LOG: <path>
```

## 5. What each kind of instance checks

### A. Skill instances (SK..): CCIA and ALCA rule-facing, category 1

Lane guardrails: `guardrails/audit/guardrail-ccia.md`, `guardrails/audit/guardrail-alca.md`,
`guardrails/authority/guardrail-consolidated-skill-reading.md`, `guardrails/authority/guardrail-domain-ownership.md`.
For each skill of your group, read `SKILL.md` in full, then check:

- **CCIA.** Redundancy or duplication (one rule stated twice with different wording or values; a topic
  another Part owns). Discrepancy or conflict (two rules that cannot both be followed; a table and its text
  that disagree; a number given two ways). Ambiguity (a rule an agent could not apply without guessing).
  Relationship accuracy (each cross-Part citation, such as `Part 12 Rule 12.3.1` or `Part 28 Area 17`,
  points at something that exists and says what is claimed: verify by Grep in the cited skill, all of them
  where there are fewer than about 40, otherwise every cited numbered Rule or Law plus a spread of the rest,
  and log how many of how many you verified). Coverage completeness (an Area the overview promises and the
  body lacks; a gap or a duplicate in Area or Rule numbering).
- **AL-1** Rule Internal Consistency inside the Part. **AL-2** Cross-Part Consistency for what it cites.
  **AL-3** Version Consistency (frontmatter, header, closing audit note and amendment dates agree; Canon
  v10.0; stale counts of Parts, skills, checks, ledgers or commands). **AL-6** as rule 9 above.
- **AL-9** Manifest accuracy: read your Part's rows in `canon-manifest/skill-index.json` (the line range is
  in your launch prompt) and compare `skill_id`, `part`, `title`, `output_path`, `area_count` and each Area's
  number, title and anchor with the skill as it stands; check that each `related` edge names a skill and an
  Area that exist. Also Grep `canon-manifest/dependency-graph.json` and `canon-manifest/domain-map.json` for
  your skill ids and confirm what they say of your Parts.
- The frontmatter `name` equals the folder name, and the description matches what the Part governs.

### B. Guardrails instance (CG01): CCIA, category 2

Lane guardrail: `guardrail-ccia.md`. Read all 29 guardrail files in full. Check: every guardrail file has a
row in `_index.md` and every row a file; every count and status in `_index.md` and in each guardrail against
the disk facts of section 1 and against Glob and Grep counts you take yourself (skills, Parts, Gate 1 checks,
ledger folders, in-scope commands, command numbers, the Part to skill table of
`guardrail-consolidated-skill-reading.md` against the 44 skill folders); every path, command, agent, skill,
Part, Area and Rule a guardrail names exists; no two guardrails give instructions that cannot both be
followed; no guardrail contradicts the skill it names as its source (targeted reads); ambiguity; duplication
whose copies disagree.

### C. Manifest and docs instance (CM01): CCIA with AL-9, category 3

Lane guardrails: `guardrail-ccia.md`, `guardrail-forced-read-discipline.md`. Read `dependency-graph.json`,
`domain-map.json` and `ledger-architecture-map.json` in full. For `skill-index.json` (14,437 lines, whose
rows the skill instances read Part by Part) read the top-level structure only: Grep the `skill_id`, `part`,
`output_path` and `area_count` lines. Check: every skill folder has exactly one entry in each manifest file
and every entry a folder; every path in a manifest exists; every edge of the dependency graph names a Part
and an Area that exist (use `area_count` and Grep of `^## Area` headings); the domain map agrees with the
skill name groups and with `guardrail-domain-ownership.md`; `ledger-architecture-map.json` agrees with the 22
`ledger-*` folders on disk and with the Ledger Folder Registry of Part 37 Area 4
(`skills/ledger-schema-law/SKILL.md` lines 2220 to 2271); version and date fields agree across the four
files. **Docs page check:** read `docs/index.html` in full and check every count and card against
`commands/` (48 files) and `agents/` (5 files): a command or agent with no card, a card with no file, a
wrong count, a wrong command number, a wrong description of what a command does.

### D. Ledger instances (LH.., LS.., LV.., LF.., LW.., LX..): ALCA ledger-facing, category 7

Lane guardrails: `guardrail-alca.md`, `guardrails/ledger/guardrail-ledger-schema-law.md`,
`guardrails/ledger/guardrail-ledger-update-law.md`. Read `commands/clean-slate.md` (its Scrub rules and
Verify list define what a scrubbed ledger must look like). The schema templates are in
`skills/ledger-schema-law/SKILL.md`; read the ones your files use:

| Template | Lines | Template | Lines |
|---|---|---|---|
| Area 1 Entity Creation Thresholds | 32-111 | 3.1 Travel | 1228-1305 |
| 2.1 Side Character | 114-383 | 3.2 Distance | 1306-1379 |
| 2.2 Villain | 384-405 | 3.3 Affiliation Agreement | 1380-1467 |
| 2.3 Hero | 406-441 | 3.4 Information | 1468-1546 |
| 2.4 Location | 442-536 | 3.5 Technology-Scale | 1547-1625 |
| 2.5 Kingdom-State | 537-668 | 3.6 Technology-Growth | 1626-1702 |
| 2.6 Faction | 669-762 | 3.7 Technology-Science | 1703-1782 |
| 2.7 Civilization | 763-883 | 3.8 Named-Item Register | 1783-1816 |
| 2.8 Relics and Artifacts | 884-977 | 3.9 Named-Move Register | 1817-1849 |
| 2.9 Technology-Weapon | 978-1048 | 3.10 Monster | 1850-2071 |
| 2.10 Technology-Vehicle | 1049-1119 | 3.11 Calendar | 2072-2194 |
| 2.11 Registry entry (`_index.md`) | 1120-1201 | 3.12 Manual Ledger | 2195-2219 |
| Area 4 Ledger Folder Registry | 2220-2271 | Area 5 Field Classification | 2272-2299 |

Character Sections 11 and 12 are shaped by Part 39 Area 41
(`skills/character-behavioral-synthesis-law/SKILL.md` lines 5801 to 6028). For each file check:

- **AL-4** Format: every section, block and required field of its template is present, in order, with the
  right B / L marking; tables are whole (header row, no broken row); nothing the schema requires was removed.
- **AL-5** Cross-reference: `_index.md` rows and entity files agree both ways (a row with no file, a file
  with no row, a row whose tier, status, name or pointer disagrees with the file); every pointer to another
  ledger lands on an entry that exists (Named Moves and `ledger-named-moves/`, named items and
  `ledger-named-items/`, members and faction files, places and location files); the same fact agrees
  wherever your files state it (age, rank, realm, dates, kin, allegiance, distances).
- **AL-6** as rule 9. **AL-7** World Alignment (places, distances, travel, calendar and kingdom facts agree
  with one another and with Parts 13 to 15 and 41). **AL-8** Character Law Alignment (tier, realm and stage
  terms are lawful terms of Part 3; hero, villain, side and monster files obey Parts 16 to 20, 26, 27, 39, 40
  and 43; a monster with no mind is not filed as a villain; no sentient monster in a Phase 1 file except the
  one exception of Canon Amendment 2026-10-19). **AL-10** Lore Completeness (the Lore block of Part 28 Area
  17 is present and filled).
- **Clean-slate residue.** The story is unwritten, so no line may claim that something was written, shown,
  established on the page, audited at a gate or synced. Grep your files for `Gate 2`, `Gate 1`, `as-built`,
  `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`,
  `established in`, `Area block` and judge every hit: a rule, a schema label or a reference to a spec as a
  plan is lawful; a record of written prose is a finding. `PRESENT TENSE STATE` and Current Condition must be
  the story-start state. Events Logs, the Section 12 log and the deferred and superseded tables must be
  empty to their headers or hold only lawful baseline. Residue that would steer an agent (a state, status or
  position that is no longer true) is Major; a leftover provenance note that steers nothing is Minor.
- **Scrub damage.** A sentence cut in half, a table left without its header, a section emptied that the
  schema requires filled, a pointer to a note that no longer exists.

### E. Spec instances (LP..): ALCA, category 7

Lane guardrails: `guardrail-alca.md`, `guardrails/ledger/guardrail-story-spec-law.md` (in full). Read
`commands/clean-slate.md`. Part 38 is `skills/spec-story-specification-law/SKILL.md`: Grep it for any rule
you need. For each spec check:

- **Part 38 form:** the header fields; Spec Status `CONFIRMED`; `**Last Sync:** none`; the built-against
  stamp `story start`; every `**Area status:**` line `PLANNED`; `Build mode`; size targets of 1,600, 1,800 or
  2,000; the Scene Map; the Behavioral Plan; the level table with its Mention column; an Engagement Ledger
  and a Situation line for every fight Area (Parts 44 and 45); a clean body with no inline `[SETTLED]`,
  `[OPEN]` or `[ASKED]` tags; one final **Audit and Settlement Notes** section in which each note points
  back to a plan item that exists.
- **Registry:** the spec's row in `story-memory/phase-section-part-chapter-area-specs/_index.md` agrees with
  the spec's own header (status, version, last updated, Coverage and the count of Areas or Chapters).
- **Chain:** the spec agrees with its parent's entry for it (name, number, count of Areas or Chapters, the
  beats the parent assigns): targeted Grep in the parent spec.
- **Residue and scrub damage** as in section D: no as-built sync block, completion record, gate record,
  citation of written text, or variance note about text that no longer exists; no plan content lost.
- **AL-5** every named person, place, faction, item and move the spec uses has a ledger entry or is marked as
  new (Grep the ledger `_index.md` files). **AL-6** as rule 9. Dates agree inside the spec and with the
  Planned Windows of `ledger-worlds-calendar/_index.md`.
- Internal consistency: the same plan fact stated two ways (an Area count, a viewpoint, a date, a level).

### F. Harness: commands (HC..), category 4

Lane guardrails: `guardrail-canon-scorecard.md` (The harness lanes), `guardrails/commands/guardrail-command-law.md`,
`guardrail-deprecated-commands.md`, `guardrail-plan-then-auto-execution.md`,
`guardrails/tools/guardrail-authorized-scripts-only.md`. For each command file check: a path, script, script
argument, agent, skill, guardrail or command it names that does not exist (Glob and Grep to confirm; for a
script argument, Grep the script); a step that contradicts a guardrail or a skill; a missing confirmation
where `guardrail-command-law.md` requires one; a command number that is duplicated or disagrees with
`guardrail-command-law.md`; a destructive step with no preview or cancel; frontmatter that disagrees with
the body or with the guardrail's classification (`disable-model-invocation`, `user-invocable`).

### G. Harness: agents and tooling (HA..), categories 5 and 6

Lane guardrails: `guardrail-canon-scorecard.md` (The harness lanes), `guardrail-plan-then-auto-execution.md`,
`guardrail-authorized-scripts-only.md`. Checks are in your launch prompt, by file group, as the scorecard
sets them out. Scripts are read, never run. A secret is reported by file and key and never quoted.
`temp/run-canon-audit-protocol.md` is this file: ignore it.

### H. FCIA (FC01), category 8

Lane guardrail: `guardrail-fcia.md`. The FCIA scope is the written Areas of the current Section under
`projects/novel-starward-saga/` (never `_archive`). Confirm by Glob what is there. With no written Area or
Chapter file the lane has nothing to audit: report category 8 as N/A and end at once.

### I. Calibration (CAL1)

Read `story-memory/calibration/README.md`, then follow your launch prompt.
