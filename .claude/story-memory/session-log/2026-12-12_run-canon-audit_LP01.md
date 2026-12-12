# /run-canon-audit 2026-12-12 — instance LP01 log

- **Instance:** LP01 (spec instance, protocol section E)
- **Lane:** ALCA Mode B
- **Category:** 7 (Ledgers and specs); F01 is charged to category 1 (owner of the rule), see below
- **Date:** 2026-12-12
- **Read-only:** yes. This log is the only file written.
- **File group** (under `E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\`):
  1. `_index.md` (the spec registry; owner of the 13-row two-way check)
  2. `phase-1\section-1\section-1-spec.md` (Section Spec, ref 1.1)
  3. `phase-1\section-1\part-2\part-2-spec.md` (Novel-Part Spec, ref 1.1.2)
- **Result:** FILES read in full 3 of 3 (113 + 575 + 399 = 1,087 lines). NOT READ: none.
- **Counts:** Critical 0 · Major 1 · Minor 4 · Info 3

## Reads before the group (protocol rule 2), all in full

- `.claude/guardrails/_index.md` (138 lines); `guardrails/audit/guardrail-canon-scorecard.md` (87); `guardrails/audit/guardrail-alca.md` (67); `guardrails/ledger/guardrail-story-spec-law.md` (71); `guardrails/authority/guardrail-prohibited-creative-acts.md` (47); `commands/clean-slate.md` (90); `temp/run-canon-audit-protocol.md` (257).
- Part 38 (`skills/spec-story-specification-law/SKILL.md`): lines 950-1510 in full (9.10 clean body, Area 10 Section Spec, Area 11 Novel-Part Spec); lines 86-89 (Rule 1.2.2, 1.2.3), 374-378 (Rules 2.3.9, 2.3.10), 687-708 (Area 7 resets), 919-922 (Rule 9.8.1), 828-833 read for the registry, writer and size checks; the rest by heading Grep.
- Part 41 month table and weekday formula (`skills/worlds-calendar-law/SKILL.md` lines 86-170) read to check every date, Phase Day and weekday.
- Part 30 (`skills/narration-novel-macro-story-law/SKILL.md`): Section 1 block (lines 425-464), Setups table (828-863) and the P30-L8 text (305-323) read.
- Note on method: one Grep count listing (a names check over `story-memory` with an exclusion glob that did not exclude) printed other instances' `session-log` file names and counts. No session-log content was read. Later searches were limited to named folders.

## Registry check (all 13 rows against all 13 spec files, both ways)

Glob of the spec tree (no `_archive` read): `_index.md` plus 13 spec files = 1 Section + 2 Novel-Part + 10 Chapter Specs. Registry has 13 rows (1 + 2 + 10). Every row has a file and every file a row. Paths match.

| Row | Status (reg / file) | Ver (reg / file) | Last Updated (reg / file) | Coverage (reg / counted) |
|---|---|---|---|---|
| 1.1 Section | CONFIRMED / CONFIRMED | v1.10 / v1.10 | 2026-12-11 / 2026-12-11 | 0/4 NP; 0/29 Ch / 4 NP entries, 9+6+7+7 = 29 Chapters |
| 1.1.1 NP1 | CONFIRMED / CONFIRMED | v1.11 / v1.11 | 2026-12-11 / 2026-12-11 | 0/9 / 9 `### Chapter` entries |
| 1.1.2 NP2 | CONFIRMED / CONFIRMED | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/6 / 6 entries |
| 1.1.1.001 | CONFIRMED / CONFIRMED | v1.1 / v1.1 | 2026-12-12 / 2026-12-12 | 0/4 Areas / 4 `**Area status:**` = 4 `### Area` |
| 1.1.1.002 | same | v1.1 / v1.1 | 2026-12-12 / 2026-12-12 | 0/5 / 5 = 5 |
| 1.1.1.003 | same | v1.2 / v1.2 | 2026-12-11 / 2026-12-11 | 0/6 / 6 = 6 |
| 1.1.1.004 | same | v1.0 / v1.0 | **2026-12-11 / 2026-12-12** | 0/6 / 6 = 6 |
| 1.1.1.005 | same | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/6 / 6 = 6 |
| 1.1.1.006 | same | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/7 / 7 = 7 |
| 1.1.1.007 | same | v1.1 / v1.1 | **2026-12-11 / 2026-12-12** | 0/6 / 6 = 6 |
| 1.1.1.008 | same | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/6 / 6 = 6 |
| 1.1.1.009 | same | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/8 / 8 = 8 |
| 1.1.2.001 | same | v1.0 / v1.0 | 2026-12-11 / 2026-12-11 | 0/6 / 6 = 6 |

All ten Chapter Specs carry `**Last Sync:** none`. Section Spec and Novel-Part Specs carry no Last Sync line, which is correct (Part 38 Rule 11.3.1: no Gate 2 writes them). Chain in force: Section, both Novel-Part and all ten Chapter Specs read CONFIRMED (Check #18(a) satisfied).
Registry text read against Part 38 Rules 1.2.2, 7.1.1, 7.1.2, 9.8.1: columns, Ref forms, Coverage forms, "tables hold registry rows only", sample rows in words all agree; the one gap is the reset paragraph (F01). Registry citations checked: Part 38 Rules 1.2.2, 10.1.2, 11.1.2, 9.8.1 and Part 2 Rules 9.3.1, 9.13.1, 9.13.2 exist.

## Findings

**LP01-F01 | MAJOR | category 1 (owner: Part 38; also guardrail-story-spec-law and clean-slate.md; mirrored in registry text, category 7) | STRUCTURAL: yes**
- Where: `skills/spec-story-specification-law/SKILL.md:88` (Rule 1.2.3), `:692` (Rule 7.1.1), `:921` (Rule 9.8.1); `guardrails/ledger/guardrail-story-spec-law.md:46` and `:58`; `commands/clean-slate.md:17` and `:49-50`; registry `_index.md:48-54`.
- Evidence: Rule 1.2.3: "No other agent, command, or audit writes to a spec file." Rule 9.8.1: "completion text is kept as history". Guardrail: "No other writer exists." and "the completion text is kept as history (Rule 9.8.1)". Command C-44 table: Specs "kept, statuses rolled back, history removed", and its Scrub rules remove "completion records, reset and rollback blocks, `Last Sync` histories" from specs.
- What is wrong: `/clean-slate` (C-44, in `guardrail-command-law.md:174`) makes continuity-checker calls that edit spec files and delete notes and completion text. Part 38 closes the spec-writer list (Rule 1.2.3 (a) to (e)), lists only C-16, C-21, C-22, C-23, C-29 and C-30 as the commands that leave specs on disk (Rule 7.1.1), allows the reconciliation pass to change statuses, stamps, variance notes and Coverage "only, never plan content" (Rule 1.2.3(c)), and says a rollback "never loses the record" (Rule 7.2.1). Neither Part 38 nor the guardrail names C-44, and the registry's reset paragraph lists the same six commands without it. A command that disagrees with its governing guardrail and skill. No data is at risk (human-invocation only, confirmation and backup step), so Major and not Critical.
- Fix for the author's decision (nothing applied): add C-44 to Part 38 Rules 1.2.3, 7.1.1 and 9.8.1, to the guardrail's Lifecycle 6 and survival bullet, and to the registry paragraph, stating the scrub as an authorised writer with its Remove/Keep/Rewrite limits.
- Likely also reported by the skill, guardrail and command instances; one root cause.

**LP01-F02 | MINOR | category 7 | `_index.md:106` and `:109` | STRUCTURAL: no**
- Evidence: registry `chapter-004-spec.md | 1.1.1.004 | CONFIRMED | v1.0 | 2026-12-11` and `chapter-007-spec.md | 1.1.1.007 | CONFIRMED | v1.1 | 2026-12-11`; the files' line 6 read `**Last Updated:** 2026-12-12 | **Last Sync:** none` (both).
- What is wrong: two registry Last Updated cells read older than the spec headers. The guardrail says the header governs and "a row that reads older than the header is corrected at the next write", so this steers nothing: Minor.

**LP01-F03 | MINOR | category 7 | `part-2-spec.md:353` | STRUCTURAL: no**
- Evidence: "The widened Voice Register scope of `magnus-dalsen` (road, muster, ceremony, table) needs its ledger entry". Ledger `ledger-character-side/magnus-dalsen.md:25`: "Scope widened 2026-10-31 by Evolution Entry 1, Section 14", covering the Chapter 001 settings, the Chapter 002 joint practice and the Chapter 005 council.
- What is wrong: the spec still records a pre-draft ledger obligation as open/owed that the ledger already holds (ledger supersedes spec). Also at: `part-2-spec.md:296`, `:389`, `:398`; `section-1-spec.md:503` (Max Pryce, "Evolution Entry owed"; `max-pryce.md:26` and `:440` hold Evolution Entry 1 of 2026-10-20). The Gale rule change and the Tier B officer interview are genuinely still owed (no "Hourline" in `gale-kingdom-military.md`). Risk: a Chapter Spec build could ask the author a settled item again. Minor (a reader checks the ledger).

**LP01-F04 | MINOR | category 7 | `part-2-spec.md:165` | STRUCTURAL: no**
- Evidence: block 3 row "| One Sky | 001, 004, 005 |"; the Chapter entries carry One Sky in 001 (`:54`, `:64`), 003 (`:86`, `:96`), 004 (`:102`, `:112`) and 006 (`:134`, `:144`); the Chapter 005 entry (`:115-129`) has none.
- What is wrong: the guide register names Chapter 005 and omits 003 and 006, against the entries it indexes (same plan fact stated two ways). Every other block 3 row agrees with the entries.

**LP01-F05 | MINOR | category 7 | `part-2-spec.md:56` | STRUCTURAL: no**
- Evidence: Chapter 001 On the page: "Aeries on the drive up and Varya at the dinner and in the night | on the page: Aeries, Varys and Aegon".
- What is wrong: Rule 11.3.3 puts each of the eight protagonists in exactly one of the three parts; Aeries stands in two. Entries 002 to 006 each place all eight exactly once.

**LP01-F06 | INFO | category 7 | `section-1-spec.md:7`**
- The header's Light Continuity Audit line records no audit of the v1.9 text ("the Continuity Checker's light audit of the chain runs before that confirm", never recorded as run), says v1.6 "is not yet run", and says of v1.10 "no separate light audit of the written text of this amendment has been run". Rule 10.6.2 asks a substantial amendment for the audit and a fresh confirm; the author signed off in chat in place of the confirm (precedent, recorded). In this run the Rule 10.5.1 items were read by hand (a: window, ages, Locked items; b/f: exclusions and reveal timing; c: all nine Part 30 functions carried; d: setups rows 1, 2, 3, 5, 11, 12, 13; e: eight protagonists in every entry and in the arc map; g: carry-in `story start`; h: windows nest; j: all blocks filled; k: clean body, notes last) and no blocking item was found. This does not replace an audit run through the command.

**LP01-F07 | INFO | category 7 | `section-1-spec.md:283` and `:395`**
- Line 283, a note dated 2026-10-07, carries a 2026-12-11 detail ("the move the author chose on 2026-12-11"); the same wording is at `part-1-spec.md:415`, so the two agree, but no dated 2026-12-11 note exists. Line 395 points at "line 190 of this file as it stands"; the cell is now line 188. Both steer nothing (the notes also name the block).

**LP01-F08 | INFO | category 7 | `part-2-spec.md:351`**
- Group heading "Open (to be put to the author before the confirm prompt)" stands on a CONFIRMED spec; the 2026-10-31 clean-up (`:398`) corrected other status wording but not this heading. The notes under it still work as open items for the Chapter Spec builds.

**FOR ANOTHER INSTANCE**
- `skills/narration-novel-macro-story-law/SKILL.md:845` (Setups row 12): "(the ledgers keep it AUTHOR-PENDING)"; `ledger-worlds-location/greenhollow-cross.md:24` says "Azure Sky ground" (lines 24, 58, 81, 259). Stale parenthetical in Part 30 (skill instance); Part 30 line 441 still says the village's territory "stays open for the first Area".
- `guardrails/_index.md:25`: names Area targets of 1,600, 1,800 or 2,000 only; Part 38 Rule 2.3.9 lets the author raise a whole-built Chapter's size target, carried into the Area targets, and Chapter Specs 1.1.1.005 to 1.1.1.009 and 1.1.2.001 use 3,000-word Area targets (Chapter Spec 1.1.2.001 line 55 says so). Lawful; the guardrail index is silent. For CG01, and so that Chapter Spec instances do not report 3,000-word targets as a defect.

## Per-file record

### `_index.md`
- Read in full (113 lines). Findings: F01 (also at), F02.
- READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\_index.md (113 lines)

### `phase-1\section-1\section-1-spec.md`
- Read in full in 13 consecutive chunks (lines 1-40, 41-100, 101-142, 143-187, 188-229, 229-283, 284-328, 329-373, 374-413, 414-453, 454-493, 494-533, 534-575). 575 lines.
- Form: header block has all six Part 38 fields (Governing Law, Spec Status CONFIRMED, Spec Version v1.10, Last Updated 2026-12-11, Light Continuity Audit, Built-against stamp = `story start`); blocks 0 to 12 in order; block 11 Completion Record reads "(at completion; not yet written)"; block 12 Audit and Settlement Notes is last (line 228 to 575). No Last Sync line (none required). Scene Map across Novel-Parts: header and divider kept, no rows (lawful, a note says so).
- Clean body: Grep for `[SETTLED`, `[OPEN`, `[ASKED`, `[SKIPPED`, `[FROM`, `[DEFERRED` in all three files: 0 hits. Settlement words (Settled, Skipped, Deferred, Inherited, planner chose) first occur at line 232, inside block 12.
- AL-6: all ten forbidden realm terms Grep'd over all three files, case-insensitive: 0 hits.
- Residue Greps (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`): 75 lines in this file, each judged. `on the page` / `off the page` = plan staging of who appears (lawful). `Gate 2` at lines 343, 363, 427, 502, 551 = future-tense "made at the Gate 2 of the Area that first writes" (rule reference). `Gate 1` line 392 = Rule 18.4.4 reference. `Area blocks` lines 284 and 472 = provenance of the 2026-10-07 backfill. No `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED` or `Last Sync` hit; no claim that prose was written.
- Counts: 4 Novel-Part entries (lines 55, 77, 96, 116); Chapter guide lists 9 + 6 + 7 + 7 = 29. Registry `0/4 Novel-Parts; 0/29 Chapters` agrees. Part 30 gives no Novel-Part count (line 71: "A Section may require many Novel-Parts").
- Part 30 Section 1: the nine Major Narrative Functions are all rows of block 1 and each is carried by a Novel-Part entry; Setups rows touching Section 1 are 1, 2, 3, 5, 11, 12, 13 (matches block 1 line 43 and block 4); duration, ages, Locked events, P30-L8 and P30-L9 text agree.
- Dates: every date and Phase Day checked against the month table: PD 1, 9, 79, 83, 87, 92, 98, 129, 132, 136, 138, 180, 184, 191, 274, 302, 365, PD -19 (Year 1246 Ulenor Day 8), and weekdays for PD 2, 8, 9: all correct. Section window agrees with `ledger-worlds-calendar/_index.md` Planned Windows row 1.1 (PD 1 to 365). Birthdays agree with `varya.md:21` (Arvelle Day 6) and `aegon.md:20` (Sorvelle Day 10).
- AL-5: all 54 ledger keys named in the stamp and body exist as files (33 + 21 by Glob). `corin-vale` Champion Level 2 Mid and `gunnar-stavik` Warrior Level 9 High agree with the ledger. `wulfric-rask.md` also exists in `ledger-character-side` as a "MOVED (pointer stub)". `Burnished Envelop` exists in `ledger-manuals/personal/vrs-moves.csv`. Notes' pointers into Chapter Specs 1.1.1.004 to 1.1.1.009 ("section 7, Variance group") resolve; the pointer to Part 30 line 450 resolves.
- Tables: 56 table lines = 21 (3 columns) + 19 (7 columns) + 10 (6 columns) + 6 (5 columns), all as expected; no broken row.
- Findings: F03 (also at, line 503), F06, F07.
- READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\section-1-spec.md (575 lines)

### `phase-1\section-1\part-2\part-2-spec.md`
- Read in full in 8 consecutive chunks (lines 1-50, 51-98, 99-156, 154-209, 206-249, 250-301, 302-351, 351-399). 399 lines.
- Form: header has the six Part 38 fields (Governing Law, Spec Status CONFIRMED, Spec Version v1.0 | Confirmed 2026-10-31, Last Updated 2026-12-11, Light Continuity Audit, Built-against stamp `story start`); no Last Sync line (correct, Rule 11.3.1). Blocks 0 to 11 in order; block 11 is last (line 238 to 399); block 10 reads "not yet written"; each of the six Chapter entries (001 to 006) has all 14 template fields and the fixed "Status: derived ..." line; Scene Map header and divider kept, no rows (lawful); no inline tags; no settlement words before line 240.
- Chain to the Section Spec entry for Novel-Part 2: name "Where the Edges Begin to Show", number, six Chapters with identical working labels (001 Azorion & Highgale, 002 First Light at the Yard, 003 What the Body Learns, 004 What Holds After, 005 A Sign at the Border, 006 The Twin Oath), same window (PD 92 to 138), same opening and closing state, same seven Part 30 functions plus the technology thread. Registry `0/6 Chapters` agrees. Line 19 says the spec was built against Section Spec v1.9; the Section Spec is v1.10, written from this spec in the same step, and Section Spec line 575(b) says so. Chapter Spec 1.1.2.001 agrees with entry 001 (whole build, Medium, 18,000 words, six Areas of 3,000).
- Dates: all dates, Phase Days and weekdays in the entries and notes checked (PD 87 Yevil, 92, 93, 98 Mavil, 129 Yevil, 130 Mirovil, 131 Alovil, 132 Sanvil, 133 Mavil, 134 Orvil, 135 Nuvil, 136 Yevil, 137 Mirovil, 138 Alovil, 139 to 179, 180): all correct, windows nest in clock order. Night of the beasts PD 43 and unwatched hour PD 49 agree with `part-1-spec.md` lines 115 and 131. Distance cites DIST-003, 005, 010, 014 and S2 exist in `ledger-worlds-distance/_index.md` with the figures quoted (320 km, 21 h 20 min at 15 km/h, 120 km a day, courier 300 to 500 km a day, post to Highgale four days). Wing of 112 agrees with `northern-accord-expeditionary-wing.md`.
- Cut table: each Chapter's "How it ends" and "How the next opens" match the closing beat and opening hook of the entries.
- Ensemble: all eight protagonists accounted in every entry (F05: Aeries twice in entry 001).
- AL-5: Tier C and D names (Halric Mear, Brya Tull, Lowen Wray, Pasco Cobb, Jenifer Pender, Marta Kell, Korth) have ledger rows or place-file mentions; keys in the stamp exist (Glob above).
- Citations spread-checked and found: Part 38 Rule 2.2a.1; Part 41 Rules 41.6.1.6, 41.7.1.2, 41.7.2.1; Part 39 Rule 39.23.1.5; Part 19 Rule 19.1.2.3 (`character-side-character-law`); Part 35 amendment text at line 319 of `narration-content-density-law`; Part 30 carriers at lines 258, 437, 450, 815, 844.
- Tables: 30 table lines = 28 (4 columns) + 2 (7 columns); no broken row.
- Findings: F03, F04, F05, F08.
- READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-2\part-2-spec.md (399 lines)

## Not audited here (belongs to other instances)
Chapter Specs (10), Novel-Part Spec 1.1.1, the ledgers, Part 30, Part 38, the guardrails and `clean-slate.md` were opened only for targeted cross-reference checks.
