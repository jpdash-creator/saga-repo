# Canon fix verification, instance VF01 (kind VERIFY)

- Date of run: 2026-12-13. Log only; not canon.
- Verified: the logs CG01, CM01, FC01, CAL1, the 31 Major findings and the 9 Info notes of the UNIFIED-SUMMARY.
- Mode: read-only apart from this file. No `_archive` and no `story-memory/calibration/` file was read (CAL1 has no MISSED passage, and D93 changes nothing there). No git history was available to this instance.
- A finding that stands in a lane log and also in the unified summary is counted once in each list.

## Counts

| Severity | CLOSED | BY-RULING | OPEN | NEW |
|---|---|---|---|---|
| Critical | 0 | 0 | 0 | 0 |
| Major | 33 | 3 | 0 | 0 |
| Minor | 19 | 1 | 0 | 1 |
| Info | 13 | 13 | 1 | 1 |
| Total | 65 | 17 | 1 | 2 |

FC01 logged no finding. Category 8 is still N/A: Glob finds no `.md` or `.docx` file under `projects/`.

## OPEN

### I-5 (Info). `reset_story.py`: flag scope and the dry run
- File: `.claude/tools/reset_story.py`, lines 340 to 345 and 98.
- Current text: in the folder-prune loop, `if DRY_RUN:` / `continue`, so a dry run reports no folder that would be pruned. `--ledgers-only` is still an independent flag, so given alone it does not keep specs or agent memory.
- No D ruling and no Open note was found for it. Every command that passes `--ledgers-only` passes the two keep flags (`commands/reset-ledgers.md:13`), so nothing is at risk today.
- To close: report the folders a real run would prune, or record the note as left.

## NEW

### NEW-1 (Minor). Part 42 Rule 42.12.2.3(g) says two things
- File: `.claude/skills/manual-and-weapon-style-law/SKILL.md:1204`.
- Current text: "(g) **Replacing a name; no name is grandfathered.** A stock name made before this amendment that does not meet this law and was not replaced in the rename pass of 2026-10-08 (Rule 42.10.11.1) stands until the author orders another pass, and `validate` does not fail a weapon-axis name for it ... No name is grandfathered (Canon Amendment 2026-12-12)."
- Defect: the added heading and sentence say nothing is grandfathered, while the first sentence lets older stock names stand against the law (which D71 keeps).
- To close: say what "no name is grandfathered" covers (a name used in prose or held by a person) and that the unreplaced stock names of D71 stay.

### NEW-2 (Info). Domain map: missing space after the D69 insertion
- File: `.claude/canon-manifest/domain-map.json:150`.
- Current text: "... its value and spread as a consequence are Part 27's),intelligence assets, Tier I Sovereign Secrets".
- Lines 84 and 126 carry the same slip ("interaction,climate", "IS-5),IE events"); whether those two predate the fix could not be checked.
- To close: add the space.

## CG01 (one line each)

- CG01-F01 Major: CLOSED (`guardrail-ccia.md` lines 21 to 26).
- CG01-F02 Major: CLOSED (ledger-schema and story-spec guardrails; Part 39 Rule 39.41.6.2; Part 38 Rule 9.8.1).
- CG01-F03 Major: CLOSED (Checks #23 and #24 apply to the rewritten Chapters 001 to 005 everywhere searched).
- CG01-F04 Minor: CLOSED (no "all 4 agents" line left in `guardrails/`).
- CG01-F05 Minor: CLOSED (43 Parts, one reference skill, 44 folders).
- CG01-F06 Minor: CLOSED (`/clean-slate` in the command, deprecated, plan-then-auto and index lists).
- CG01-F07 Minor: CLOSED (no stale "22" or "23" check count found).
- CG01-F08 Minor: CLOSED (date 2026-12-12; Parts 40 to 45).
- CG01-F09 Minor: CLOSED (22-D listed).
- CG01-F10 Minor: CLOSED (both structural limits named).
- CG01-F11 Minor: CLOSED (`--accept-out-of-band`, D14).
- CG01-F12 Minor: CLOSED (whole-Chapter note in the density guardrail).
- CG01-F13 Minor: CLOSED (C-30 name length stated).
- CG01-F14 Minor: CLOSED (ALCA reads the Chapter file's date lines).
- CG01-F15 Minor: CLOSED ("about 2,700 lines", with a rebuild caveat; disk now 2,844).
- CG01-F16 Info: CLOSED (default "current Section" stated).
- CG01-F17 Info: CLOSED (authorized-scripts line 32 names `measure`, `write` and `check` as subcommands).
- CG01-F18 Info: BY-RULING (entity-naming half fixed; `guardrail-battle-plausibility.md:12` "Chapter 3 failed that way" left by proposal PG02 Note 8, the dated origin of the rule).
- CG01-F19 Info: CLOSED (folder name "kept by the author's approval").

## CM01

- CM01-F01 Major: CLOSED (the 8 to 33 edge now states the Rule 15.8.4 table use).
- CM01-F02 Major: CLOSED (Part 11 and Part 3 rows corrected; no "CPM Grade 1–20" or CPM edge to Part 4 left in the manifest).
- CM01-F03 Minor: CLOSED (the soul-system edges are off Part 9).
- CM01-F04 Minor: CLOSED.
- CM01-F05 Minor: CLOSED (`area_count` 16; Area 16 row; axis named in both maps).
- CM01-F06 Minor: BY-RULING (tier now null; the rest is Open point 1 of log `2026-12-12_canon-fix_MF02.md`).
- CM01-F07 Minor: CLOSED (5 agents; chapter-editor card).
- CM01-F08 Minor: CLOSED (48 commands, 11 human-only, both cards, date).
- CM01-F09 Minor: CLOSED.
- CM01-F10 Minor: CLOSED.
- CM01-F11 Info: CLOSED (44 rows carry `canon_version`).
- CM01-F12 Info: BY-RULING (MF02 Open point 2: the 23rd row is deliberate).
- CM01-F13 Info: BY-RULING (Manual Ledger ruling 11; domain "cultivation" is the guardrail's grouping).
- CM01-F14 Info: BY-RULING (MF02 Open point 2; PG01 note 8).

## CAL1

- 12 of 12 passages CAUGHT; no defect logged against the harness.
- CAL1 test-weakness observations 1 to 8 (Info each): BY-RULING (D93, nothing changes in calibration now).
- CAL1 hand-off (a), Part 36 stale check counts, Info: CLOSED.
- CAL1 hand-off (b), Part 29 against Part 36 on a voice departure, Info: CLOSED (D46b; 16-G now REPORTED).

## UNIFIED Major

- 1.1 CLOSED (Part 6 3.7.4 and 3.7.5 present).
- 1.2 CLOSED (counts, answered questions, rename, Area 16, `validate` text; see NEW-1).
- 1.3 CLOSED (Part 38 Rules 6.1.1(b) and 6.1.2, gate law, story-spec guardrail).
- 1.4 CLOSED (Part 19 Rule 19.9.1.3).
- 1.5 CLOSED (Parts 19, 39, 43 and the behavioral guardrail agree).
- 1.6 CLOSED (Part 31 CCT-11 row and Part 21 notes follow D9).
- 1.7 CLOSED (`Debts and limits` in Part 37, Part 27, and the character files).
- 1.8 CLOSED.
- 1.9 CLOSED (waiver removed).
- 1.10 CLOSED (Move-Naming Law cited).
- 2.1 CLOSED (includes D13: both questions always asked).
- 2.2 CLOSED.
- 2.3 CLOSED.
- 2.4 CLOSED.
- 3.1 CLOSED.
- 3.2 CLOSED (see NEW-2).
- 4.1 CLOSED (the rename of a whole-built Chapter pair stays OPEN-AUTHOR, D78).
- 4.2 CLOSED (`chapter_builder.py check` in the commands; no inline Python found).
- 6.1 CLOSED (look-behind in `reset_story.py`; numbered spec references present in the ledgers; not compared with commit 6ca480a).
- 7.1 CLOSED.
- 7.2 CLOSED.
- 7.3 CLOSED (flags (a) to (c) as D24).
- 7.4 CLOSED (hero fields, Section 14 in all 35 character files, location fields; older faction layouts stay by D19(d)).
- 7.5 CLOSED.
- 7.6 CLOSED (Varya and Aegon off the three rows; two faction files point back).
- 7.7 BY-RULING (D20, D21; a dated Deferred note found in all nine specs).
- 7.8 CLOSED (D22).
- 7.9 CLOSED (D23).
- 7.10 CLOSED (the notes now say fill the Area reference, append none).
- 7.11 BY-RULING (D25; Deferred note at `part-2/chapter-001-spec.md:712`).
- 7.12 BY-RULING (the named residue spot-checked is gone; reliance on Chapter 003 forecasts and the notice joke stands as Open notes, `chapter-003-spec.md:876`, `chapter-001-spec.md:592`; D4, D40).

## UNIFIED Info

- I-1 CLOSED (D33a cap, D91).
- I-2 CLOSED (Chapter Spec 001 reads `Build mode: whole`, D15).
- I-3 BY-RULING (D93).
- I-4 CLOSED (D38).
- I-5 OPEN (above).
- I-6 CLOSED (Part 42 line 1013 names what `validate` does not run; the cultivation kit rows are in `cultivation/kits.csv`).
- I-7 CLOSED (D33c, `_tier-d.md`).
- I-8 CLOSED (a disclosure; nothing to fix).
- I-9 CLOSED (forbidden vocabulary and the unwritten state rechecked; the arithmetic was not recomputed).
