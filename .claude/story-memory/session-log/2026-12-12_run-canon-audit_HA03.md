# /run-canon-audit 2026-12-12: instance HA03 log

- Instance: HA03
- Lane: Harness: agents and tooling (section G of the run protocol)
- Category: 6 (Tools and settings)
- Date: 2026-12-12
- Mode: read-only audit. Scripts are read, never run. The only file written is this log.
- File group (each read in full, under `E:\Code\saga-repo\.claude\tools\`):
  - `manual_ledger_query.py` (148 KB, 2,732 lines)
  - `reset_story.py` (31 KB, 757 lines)
- Checks assigned: (1) Glob `tools/` and confirm the `.py` files are exactly the six `guardrail-authorized-scripts-only.md` names; (2) `manual_ledger_query.py` is read-only (every call that could write, move or delete) and its `validate` checks match `ledger-manuals/_index.md` and Part 42, including the two it says it does not implement; (3) `reset_story.py`: every call from `.claude/commands/` and every flag and mode passed exists in the script, what each mode deletes or rewrites against what `hard-reset.md`, `reset-story.md`, `reset-chapter.md`, `reset-phase.md`, `reset-ledgers.md`, `rewind-to.md` and `clean-slate.md` promise is kept, nothing removable without the dry run and confirmation those commands require, every hard-coded path against the disk.

## Progress

(Findings and `READ IN FULL` lines are added below, file by file, as each is finished.)

### Check 1: the six authorized scripts (guardrail-authorized-scripts-only.md)

Glob `.claude/tools/*` returned eight files: `.gitignore`, `requirements.txt` and exactly six `.py`: `area_docx_creator.py`, `area_md_creator.py`, `reset_story.py`, `saga_image_creator.py`, `manual_ledger_query.py`, `chapter_builder.py`. Glob `.claude/tools/**/*.py` returned the same six (no nested `.py`). These are the six the guardrail names (1 area_docx_creator, 2 area_md_creator, 3 reset_story, 4 saga_image_creator, 5 manual_ledger_query, 6 chapter_builder). RESULT: PASS, no extra and no missing script. (`tools/__pycache__/` is a named "not audited" item and was not opened.)

Both group files read in full in this run: `manual_ledger_query.py` lines 1-2732 and `reset_story.py` lines 1-757.

Method note: the Grep tool's `glob` argument silently matched nothing for brace sets and for a glob that did not start with `**/`. Every negative result that a finding rests on was re-run with a positive control (glob `**/ledger-*/**/*.md` finds 138 ledger files; `**/EAR.csv` finds the cultivation files). Early "no match" results made with the broken globs were discarded.

---

## FILE 1: `.claude/tools/manual_ledger_query.py`

### 1a. Read-only proof (every call that could write, move or delete)

The file imports only `sys, argparse, csv, datetime, difflib, io, re` and `pathlib.Path`. It does not import `os`, `shutil`, `json`, `subprocess`, `tempfile`, `socket` or anything that opens a network or a process. A Grep of the whole file for each write-capable name found:

| Pattern searched | Hits | What each does |
|---|---|---|
| `open(` / `.open(` / `write_text` / `write_bytes` / `.write(` / `writelines` / `writerow` / `csv.writer` | 0 | none |
| `unlink` / `.remove(` / `rmdir` / `rmtree` / `.rename(` / `shutil` / `os` / `mkdir` / `makedirs` / `.touch(` / `chmod` / `copyfile` / `copytree` / `.move(` | 0 | none |
| `json` / `pickle` / `sqlite` / `tempfile` / `subprocess` / `system(` / `exec(` / `eval(` / `__import__` / `importlib` / `getattr(` / `setattr(` / `globals(` / `locals(` / `sys.path` / `input(` / `urllib` / `requests` / `socket` | 0 | none |
| `.replace(` | 4 (lines 216, 217, 219, 337) | `str.replace` on header-constant strings and on a name's apostrophes; no file |
| `file=sys.stderr` | 14 (lines 2071, 2234, 2237, 2245, 2254, 2283, 2292, 2302, 2319, 2323, 2489, 2564, 2703) | `print` of an error line to stderr; no file |
| `sys.dont_write_bytecode = True` | line 33 | switches OFF the `.pyc` write (the tool is read-only down to bytecode) |
| `stream.reconfigure(encoding="utf-8")` | line 2677 | sets stdout/stderr encoding; no file |
| `path.read_bytes()` | line 465 | the single file read (`read_table`); every other fs call is `is_file()`, `is_dir()`, `glob("*.csv")`, `resolve()`, which only read |

RESULT: the tool is read-only as the guardrail requires. No call can write, move or delete. Info only: `import io` (line 39) is unused.

### 1b. `validate` checks against Part 42 Rule 42.10.8.1 (C-1 to C-22), Rule 42.16.7.1 (C-23 to C-31), `_design-cultivation-axis.md` section 11 and `ledger-manuals/_index.md`

Part 42 `SKILL.md` lines 975-996 (C-1..C-22), 1008 (`validate` "runs checks C-1 to C-22"), 1504 (C-23..C-31). Script `validate()` lines 707-1272, `validate_cult()` 1497-2049.

| Check | In script | Note |
|---|---|---|
| C-1 headers, C-2 IDs, C-3 row counts, C-4 numbering, C-5 kingdom rows, C-6 composition, C-7 count range, C-8 move rows | yes | match the table text |
| C-9 realm | yes | band, form, window, unlock floor |
| C-10 requirements | PARTIAL | ladder codes and the M1 NONE rule only (lines 872-888). Not implemented and not disclosed: the affinity band cap (Rule 42.6.4.2; `A_BAND_CAP` is used only at line 1709 for C-26), `W` / SOV-CW only in a sword, hook-sword, butterfly-sword or unarmed manual (`SWORD_FAMILIES` etc. used only in `aligned_force`, line 2385), SOV-H / SOV-O placement (Rule 42.6.5.2). Disclosed gap: the per-grade default comparison |
| C-11 distribution | PARTIAL | Signature layout only (lines 1053-1067). Not implemented and not disclosed: Basic about half M1 / half M2, at most one Intermediate M1, M2 and XT each at least a third of Advanced, at most one Monarch-gated Elite per kingdom |
| C-12 move fields, C-13 names, C-14 plain text, C-15 references, C-16 status and first_area, C-17 institutions, C-18 personal, C-19 characters, C-20 kits | yes | |
| C-21 kit coherence (INFO) | yes | |
| C-22 registered rows (INFO) | NO | disclosed: line 1327 |
| C-23 to C-31 | yes | C-29 Support quota (INFO below target, FAIL below half), C-30 Move-Naming Law (4+ words FAIL, three-word share cap), C-31 cross-axis uniqueness |

The two checks the tool says it does not implement (line 1327, `"checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison"`) are both real checks of Part 42: C-22 at `SKILL.md:996` and the default comparison at `SKILL.md:984` and 404 (Rule 42.6.1.3). No skill, guardrail or `ledger-manuals` document says the tool omits them; `SKILL.md:1008` says it runs C-1 to C-22. The tool's own closing line is the only disclosure.

Cross-reference checks: commands calling the tool: `run-canon-audit.md:32` (`validate`) exists; `agents/outline-planner.md:743` names `find-name`, which exists. No other command calls it.

### 1c. Findings for file 1

HA03-F01 | Minor | category 6 | `.claude/tools/manual_ledger_query.py:1327` (C-10 block 872-888, C-11 block 1053-1067) | "checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison" | `validate` runs less of Part 42's check table than its closing line says. Besides C-22 and the per-grade default comparison it also omits, without saying so, three C-10 clauses (affinity band cap, W / SOV-CW weapon restriction, SOV-H / SOV-O placement) and four C-11 clauses (Basic M1/M2 split, one Intermediate M1, one-third of Advanced in M2 and XT, one Monarch-gated Elite per kingdom). Part 42 Rule 42.10.9.1 (`SKILL.md:1008`) says `validate` "runs checks C-1 to C-22". A reader who sees `RESULT: 0 FAIL` will take those clauses as verified. Taken as Minor, not Major: the tool discloses its two named gaps, and the Gate 2 writes that Rule 42.10.10.1 permits touch only `first_area`, `status`, `notes` and kit cells, which none of the missing clauses test. STRUCTURAL: no (extend the closing line or implement the clauses); yes if Part 42 Rule 42.10.9.1 is amended instead.

HA03-F02 | Minor | category 2 (owner of the wrong statement) | `.claude/guardrails/tools/guardrail-authorized-scripts-only.md:21` | "It reads no move-name length or situation" | The script reads move-name length: C-30 counts the words of every cultivation-axis move name (`manual_ledger_query.py:1998-2000`, `w = len(r["name"].split())`, FAIL at four or more words, FAIL over the three-word share). Part 42 Rule 42.16.7.1 (`SKILL.md:1504`) names C-30 as the Move-Naming Law check, so the script is right and the guardrail is stale; the guardrail's "the script is unchanged by that amendment" was true on 2026-10-08 and not after the cultivation axis of 2026-10-16. The same stale sentence stands at `ledger-manuals/_index.md:26` ("`validate` reads no length and is unchanged"). The guardrail also does not list `find-name`, `stats`, `affinity` or `--axis`, all read-only. Weapon-axis names are still not read, so agents still read the law by hand there; the harm is small. STRUCTURAL: yes (guardrail text).

Info (not scored):
- HA03-I01: `import io` at line 39 is unused. No effect.
- HA03-I02: Part 42 `SKILL.md:1435` still lists Q6 ("Approve the sixth read-only command `name TEXT`") as open, and Rule 42.10.9.2 still calls it a recommendation, while the tool ships `name` (alias of `find-name`) and `outline-planner.md:743` tells the Gate 1 checker to run it. Status text is stale; the command is read-only.

READ IN FULL: .claude/tools/manual_ledger_query.py (2732 lines)

---

## FILE 2: `.claude/tools/reset_story.py`

### 2a. Every call of the script in `.claude/commands/` and every flag passed

Grep `reset_story` over `commands/` (and the docs page `docs/index.html:1364-1416`) found these calls; the script accepts exactly four flags (`_VALID_FLAGS`, line 89) and refuses any other (lines 90-93):

| Flag | In script | Passed by |
|---|---|---|
| `--dry-run` | line 89, 95 | `hard-reset.md:41`; `reset-story.md:42`; `reset-ledgers.md:29-30`; `clean-slate.md:26` |
| `--keep-specs` | line 89, 96 | `reset-story.md:13,42,56`; `reset-ledgers.md:2,13,29-30,36`; `clean-slate.md:12,26,29` |
| `--keep-agent-memory` | line 89, 97 | same three commands |
| `--ledgers-only` | line 89, 98 | `reset-ledgers.md:2,13,29-30,36` only |
| (no flag) | full hard reset | `hard-reset.md:52` |

No command passes a flag or mode the script lacks. `reset-chapter.md`, `reset-phase.md` and `rewind-to.md` never call the script: `reset-chapter.md:20-21` and `reset-phase.md:17-18` say "These deletions run by hand, not through the script", and `rewind-to.md` moves files to `_archive`. The file names those two commands delete by hand (`Chapter NNN - *`, `phase-N-complete`, `starward-saga-complete`) equal the script's `EXPORT_NAME_RE` (line 116-117) and the names the compile tools write (`area_docx_creator.py:1440,1462`).

### 2b. What each mode deletes or rewrites, against what the commands promise is kept

| Step | `/hard-reset` (no flag) | `/reset-story`, `/clean-slate` (`--keep-specs --keep-agent-memory`) | `/reset-ledgers` (`--ledgers-only --keep-specs --keep-agent-memory`) |
|---|---|---|---|
| 1 Area and export files under `projects/novel-starward-saga/` incl. `_archive`; four icon files kept; empty folders pruned | runs | runs | skipped (line 695-696) |
| 2 `story-memory/session-log/` (README.md kept) | runs | runs | runs |
| 3 every spec file except `_index.md`, then `_index.md` tables emptied | runs | skipped (line 702-706) | skipped |
| 4 every `ledger-*/*.md` except `_index.md` cleaned (never deleted) | runs | runs | runs |
| 5 every `ledger-*/_index.md` cleaned | runs | runs | runs |
| 5b `first_area` cells of manual and move CSVs reset | runs | runs | runs |
| 6 `agent-memory/` notes deleted, MEMORY.md emptied to header | runs | skipped | skipped |

This agrees with `hard-reset.md:20-30`, `reset-story.md:26-31`, `reset-ledgers.md:16-20,33-35` and `clean-slate.md:14-20`: Areas, exports and `_archive` go in the three Area-clearing commands; specs go only with `/hard-reset`; agent memory goes only with `/hard-reset`; the session log goes in all four; no ledger entity file is deleted. What the commands say the script does not do, it does not do: the CDL-2 tracker, Section 12 clearing, `Total Entries`, spec status rollback (the script prints the reminder at lines 703-706). Paths the script can reach are only `projects/novel-starward-saga/`, `.claude/story-memory/` (session-log, specs folder, `ledger-*`) and `.claude/agent-memory/`; skills, guardrails, canon-manifest, agents, commands, docs and tools are never opened, as `hard-reset.md:56-57` says.

Checked on the disk today: the specs `_index.md` holds exactly three tables (Section Specs, Novel-Part Specs, Chapter Specs; separator rows at lines 89, 95, 102), so `empty_all_tables` (line 398) cannot empty any other table. The calendar ledger's tables under "Events Log" headings (lines 60, 187, 196, 205, 214, 223) are emptied and its Baseline and Planned Windows tables (lines 69-169) sit under headings that do not match `EVENTS_HEADING_RE`, as `hard-reset.md:27` says. Every `**Last Updated:**` line in the ledgers is a bare date (Grep for trailing text: none), so `refresh_last_updated` discards nothing. No ledger line today opens a table row with an Area reference and no `[RESET STORY]` row exists, so row deletion and footer dropping would remove nothing.

### 2c. Can anything be removed without the dry run and the confirmation?

Command side: all seven reset-family commands carry `disable-model-invocation: true` (frontmatter line 4 of `hard-reset`, `reset-story`, `reset-ledgers`, `clean-slate`; line 5 of `reset-chapter`, `reset-phase`, `rewind-to`), so no agent can start them. In `hard-reset.md:38-51`, `reset-story.md:39-55`, `reset-ledgers.md:28-35` and `clean-slate.md:24-28` the order is: commit-or-copy request (not in `reset-ledgers`, which the law does not require), the script with `--dry-run` and the same flags as the real run, counts shown, a plain statement of what goes, an `AskUserQuestion` whose confirming answer names the scope and which has a Cancel option; only then the real run (Step 2 in each). Each ends "Cancel, or any other answer, ends the command with nothing changed". This agrees with `guardrail-command-law.md:88-98`, with two points noted under FOR ANOTHER INSTANCE below (`clean-slate` and the backup list).

Script side: the script has no gate of its own (HA03-I03). Dry-run itself writes nothing: every write path is guarded (`os.remove` at line 314-315, prune at 329-330, `clear_dir_contents` at 282-290, `write_text` at 209-210, Step 6 at 655-656 and its `write_text`); the Step 5b CSV scan reads only. Writes use platform newlines (CRLF on Windows), which changes line endings of any file it does rewrite; nothing needs rewriting today.

### 2d. Hard-coded paths against the disk

| Path or name in the script | On disk |
|---|---|
| `projects/novel-starward-saga` (line 227) | exists; four files: `phase-1/phase-icon.png`, `phase-icon.svg`, `phase-1/section-1/section-icon.png`, `section-icon.svg` (the four `PRESERVED_FILENAMES`, lines 101-106, match exactly) |
| `.claude/story-memory` (231) | exists |
| `.claude/agent-memory` (235) | exists; 5 agent folders, 45 files, no subfolder (Step 6 `os.remove` would fail on a subfolder; none exists); each folder has a `MEMORY.md` |
| `phase-section-part-chapter-area-specs` (240) | exists, `_index.md` present |
| `session-log` and `README.md` (356-357) | both exist |
| `ledger-*` folders, `_index.md` (562-588) | 22 folders, each with `_index.md`; 138 `.md` files; none in a subfolder (Glob `**/ledger-*/*/*.md`: none), so the non-recursive listing at line 568 reaches every ledger `.md` |
| `ledger-manuals/manuals`, `moves`, `personal` (615-616) | exist (`personal/` holds 8 files: `aer`, `bsn`, `hrc`, `vrs`, manuals and moves) |
| `ledger-manuals/cultivation/manuals`, `cultivation/moves` (616) | exist (8 grade folders each) |
| `found/` and `cultivation/personal/` (not in the list) | no file on disk (reserved by Part 42 Rule 42.10.7.4) |
| `cdl2-density-tracking/` (not in the script; named by commands) | no file; `area-scorer.md:63` and `guardrail-content-density-law.md:27` create `phase-N/section-M-aggregate.md` at Section close, so none is expected in an unwritten story |
| `get_repo_root()` (216-223) | `.claude/tools/reset_story.py` three levels up is `E:\Code\saga-repo`, correct |

AL-6: no forbidden realm term in either script. Secrets: none in either file (the only `token` hits in `manual_ledger_query.py` are "COND token" text).

### 2e. Findings for file 2

HA03-F03 | Minor | category 6 (script and the text that describes it) | `.claude/tools/reset_story.py:615-616` | "for sub in ('manuals', 'moves', 'personal', ... os.path.join('cultivation', 'moves')):" | The scope of Step 5b is stated three ways and none is complete. The script resets `first_area` in `manuals/`, `moves/`, `personal/`, `cultivation/manuals/`, `cultivation/moves/`. Part 42 Rule 42.10.10.4 (`SKILL.md:1022`) says it restores "every `first_area` cell of the CSV files under `manuals/`, `moves/` and `personal/`" (no cultivation folders). `ledger-manuals/_index.md:23` still says the script "is to be changed" (it was, `SKILL.md:1436`). The script's own docstring step list (lines 21-57) has no Step 5b and its command table (lines 14-19) omits `/clean-slate`. Also not covered although both carry a `first_area` column and the validator loads them: `found/found-manuals.csv`, `found/found-moves.csv` (Part 42 Rule 42.10.7.4) and `cultivation/personal/*.csv`. None of these files exists today, so nothing is left behind now; the first found manual or cultivation personal manual written will keep its `first_area` provenance through a later reset. STRUCTURAL: yes (Part 42 Rule 42.10.10.4 text); the script and its docstring can be fixed without it.

HA03-F04 | Minor | category 6 | `.claude/tools/reset_story.py:119-121` | "# five parts; or Chapter-only (four parts) for whole-built Chapters" | The script's Area-reference pattern also matches the four-group form `P.S.N.CCC`, so a plan reference to a spec ("Chapter Spec 1.1.1.004") counts as an Area reference. Today the ledgers hold 253 matching lines in 52 files, all four-group, none five-group (positive-controlled Grep). `hard-reset.md:78-80` verifies with "the pattern is five dot-separated numeric groups, Phase.Section.Novel-Part.Chapter.Area ... expected count is zero", which would read zero while the script's REVIEW REQUIRED report would list those lines; and `clean-slate.md:63-65` says references to a spec as a plan "stay", yet `reset-story.md:61-64` and `hard-reset.md:62-66` tell the checker to "keep the fact, drop the provenance" on every flagged line, so a `/reset-story` run after `/clean-slate` invites the checker to drop plan references of a spec that is kept. The script itself loses nothing: a line it cannot fully strip is kept and flagged (lines 546-552); a plan reference sits in the same line as the strip-able `(Ref: ...)` citations at `max-pryce.md:10`, so those lines are kept whole and flagged. Taken as Minor: no data is lost today, the flag-and-ask path is the safe one. STRUCTURAL: yes (the review instruction in two commands, or the script's four-group rule).

Info (not scored):
- HA03-I03: the script has no gate of its own. `python reset_story.py` with no flag is the full hard reset (docstring line 6) and starts at once; `--ledgers-only` alone does not imply `--keep-specs` or `--keep-agent-memory` (Steps 3 and 6 still run, lines 702-717). Every protection (human-only invocation, backup request, dry run, confirmation with Cancel) lives in the command text, which passes the right flags in all four commands.
- HA03-I04: the dry run does not preview the empty-folder prune (`if DRY_RUN: continue`, lines 329-330), so it always prints "0 empty folders" (line 348), against the usage text "report every change, write nothing" (line 7); and it lists every ledger file whose `Last Updated` date is not today as "cleaned:" (a date refresh counts as a change), so the file count the commands show the author is higher than the number of files that hold anything to clean. Folders pruned are empty ones only; no data is involved.

READ IN FULL: .claude/tools/reset_story.py (757 lines)

---

## FOR ANOTHER INSTANCE (seen while verifying cross-references; files outside HA03's group, not audited by me)

1. `.claude/commands/clean-slate.md:27-28` ("An author answer already given in the current request that names the scope and the backup satisfies this step") lets an earlier message stand for the `AskUserQuestion` with a Cancel option, and `.claude/guardrails/commands/guardrail-command-law.md:88-98` does not list `clean-slate` among the commands that must confirm that way (it lists the other reset commands; `clean-slate` appears only at line 116). Commands instance and CG01.
2. `.claude/commands/hard-reset.md:39-41` and `guardrail-command-law.md:96-98` ask the author to commit or copy `projects/` and `story-memory/` only; `/hard-reset` also deletes the notes in `.claude/agent-memory/` (45 files). The confirming answer does name "all agent memory", so the author is told; only the backup request omits the folder. Commands instance and CG01.
3. `.claude/agents/outline-planner.md:743` says a Named Move name "is scanned by Grep over `ledger-manuals/`"; Part 42 Rule 42.10.9.3 (`SKILL.md:1012`) says "No agent searches the CSV text for a fact that an ID or a command returns" and the tool's `find-name` returns exactly that. Agents instance.
4. `.claude/docs/index.html:1416` has an unclosed parenthesis ("(it empties the calendar ledger's recorded tables and Current Position row and keeps its Baseline tables."). Docs instance (CM01).
5. Stray crash dumps: `.claude/story-memory/grep.exe.stackdump`, `.claude/story-memory/ledger-manuals/grep.exe.stackdump`, `.claude/story-memory/ledger-manuals/sh.exe.stackdump`. Loose-file / ledger instance. Reported, not deleted.
6. `.claude/story-memory/ledger-manuals/_rename-map/` and `.../cultivation/_rename-map/` hold 700 or more CSV work files (for example `BAS-SHS.csv`, `ADV-HRT.csv`); no skill, guardrail or `.md` file in `ledger-manuals/` names them and the tool never reads them. Ledger instance.
7. Ledger lines still carry `(Ref: 1.1.1.0NN` citations, the form `clean-slate.md:51` lists for removal: `ledger-character-side/gunnar-stavik.md:9`, `kellan-rothe.md:1093`, `magnus-dalsen.md:9` and `:501`, `max-pryce.md:10`. They sit beside "Chapter Spec 1.1.1.0NN" plan references; the ledger instances judge each.

---

## SUMMARY

Files: read in full 2 of 2; NOT READ: none.
Check 1 (six scripts): PASS. `manual_ledger_query.py` read-only: PASS (no write-capable call). `validate` against Part 42 and the Manual Ledger index: C-1 to C-9, C-12 to C-21 and C-23 to C-31 present; C-10 and C-11 partial, C-22 absent (HA03-F01). `reset_story.py`: every flag the commands pass exists; each mode deletes what its command says and keeps what its command says (HA03-F03 and F04 are description gaps, no data loss); no removal path without dry run and confirmation in the commands (the script has no gate of its own, HA03-I03); every hard-coded path exists on disk.
Counts: Critical 0 | Major 0 | Minor 4 (HA03-F01, F02, F03, F04) | Info 4 (HA03-I01, I02, I03, I04).

