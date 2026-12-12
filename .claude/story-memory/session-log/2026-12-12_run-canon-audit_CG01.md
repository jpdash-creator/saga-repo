# /run-canon-audit 2026-12-12 — instance CG01 log

- Instance: CG01 (guardrails instance, protocol section B)
- Lane: CCIA
- Category: 2 (Guardrails)
- Date: 2026-12-12
- Mode: read-only. The only file written is this log.
- File group (29 files under `E:\Code\saga-repo\.claude\guardrails\`): `_index.md`; audit/ 6 (alca, audit-gate-law, canon-scorecard, ccia, fcia, forced-read-discipline); authority/ 5 (authority-tier-system, consolidated-skill-reading, domain-ownership, locked-vs-negotiable-canon, prohibited-creative-acts); commands/ 3 (command-law, deprecated-commands, plan-then-auto-execution); ledger/ 4 (ledger-schema-law, ledger-update-law, session-log-not-canon, story-spec-law); quality/ 9 (battle-plausibility, behavioral-authenticity, content-density-law, entity-naming-law, level-once, plain-language, situational-combat-selection, threshold-consultation, tier0-narrative-quality); tools/ 1 (authorized-scripts-only).

## Disk counts taken by this instance (2026-12-12)

- Glob of guardrails folder: 29 files (audit 6, authority 5, commands 3, ledger 4, quality 9, tools 1, plus `_index.md`). Matches the protocol.
- Skill folders each holding a `SKILL.md`: 44 (Grep `^name:` over `**/SKILL.md`, 44 lines, each `name` equals its folder).
- `ledger-*` folders under `story-memory/` with an `_index.md`: 22.
- `commands/*.md`: 48 files. `agents/*.md`: 5 files (area-scorer, area-maker, chapter-editor, outline-planner, continuity-checker). `canon-manifest/`: 4 files.
- Command numbers carried by command files (Grep `C-\d+` over `commands/`): 41 numbered commands, C-1 to C-44 with C-5, C-11, C-12 vacant. Seven command files carry no number: threads, timeline, restore-archive, character-behavior, find, compile-novel-md, new-character.

## Findings and reads (appended file by file)

### Files 1 to 4 (read first, as the protocol sets)

READ IN FULL: .claude/guardrails/_index.md (137 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-canon-scorecard.md (86 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-ccia.md (39 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-prohibited-creative-acts.md (46 lines)

Index-vs-disk: all 28 guardrail files of the disk list have a row in `_index.md` and all 28 rows name a file that exists (5 authority, 6 audit, 4 ledger, 3 commands, 1 tools, 9 quality). No missing row, no orphan row.

Candidate notes (to verify against the other guardrails before they become findings; none is a finding yet):
- N1 `_index.md` line 86-87 and 95 give three skill counts ("43 skills in all", "42 in total") against 44 folders on disk; line 87 "C-1 to C-43" against C-44 on disk; line 5 "all four Starward Saga agents" against 5 agent files.
- N2 `_index.md` line 3 "Last Updated 2026-11-01" while line 100 records a 2026-12-12 row.
- N3 `guardrail-ccia.md` lines 21-26 say a CCIA cycle "ends by updating `.claude/canon-manifest/`" (mandatory) against its own Escalation (line 38-39) and `_index.md` line 131-135 and the scorecard (read-only, report for the author).
- N4 `guardrail-prohibited-creative-acts.md` cites Part 13, 15, 24, 27 (Standard N27-6), Part 28 Area 12.2: to verify by targeted Grep.

### Files 5 to 8 (authority folder)

READ IN FULL: .claude/guardrails/authority/guardrail-consolidated-skill-reading.md (84 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-domain-ownership.md (32 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-authority-tier-system.md (77 lines)
READ IN FULL: .claude/guardrails/authority/guardrail-locked-vs-negotiable-canon.md (42 lines)

Verified (targeted Grep, from disk): Part to skill table of `guardrail-consolidated-skill-reading.md` lists 43 Parts (2-33, 35-45); every one of the 43 skill names exists as a folder with `name:` equal to the folder; the 44th folder is `reference-military-organization-and-rank`, which the guardrail names as the one non-canon skill. Part 28 Area 2 (line 87), Area 6 (384), Area 12 (663), 12.2 (695) exist and the ten forbidden terms of 12.2 equal the guardrail's list. Part 27 Standard N27-6 exists (line 678). Part 13 has Nascent Village (V-2) and Nascent Empire (E-1). Part 36 Area 14.1 exists. Rules 26.2.1 and 26.2.2 exist in both Part 22 and Part 36 (as the guardrail says). "Tier 2 Authorization" exists in Part 28 Area 9.

Candidate notes:
- N5 Skill-layer count given four ways in the guardrails: consolidated-skill-reading line 12 "43", line 48 "not counted among the 42", lines 65 and 67 "no layer beneath the 39 ... 39 files"; `_index.md` line 86 "43 skills", line 95 "42 in total"; disk 43 Part skills + 1 reference skill = 44 folders.
- N6 "all 4 agents" at consolidated-skill-reading line 4, domain-ownership line 4, authority-tier-system line 4, `_index.md` line 5; 5 agent files on disk (chapter-editor reads `_index.md`, its line 38).
- N7 `_index.md` line 91 says "Parts 40 to 42 are Tier 1"; authority-tier-system line 41 says "40 to 45".
- N8 authority-tier-system line 54-64 says every count, floor, ceiling informs and never fails an Area; `_index.md` line 37 names the Area size range as the one exception that blocks. To compare with threshold-consultation and audit-gate-law.
- N9 authority-tier-system line 39-40 lists blocking elements 22-3, 22-6, 22-8 to 22-11 and omits 22-D (the Directness element, which `_index.md` line 118 says FAILs at three or more). To compare with plain-language.

### Files 9 to 11 (audit folder, batch 2)

READ IN FULL: .claude/guardrails/audit/guardrail-alca.md (66 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-fcia.md (43 lines)
READ IN FULL: .claude/guardrails/audit/guardrail-forced-read-discipline.md (58 lines)
Targeted read to verify a cross-reference (not my group): .claude/commands/run-canon-audit.md (77 lines).

Verified from disk: ALCA's ten dimensions AL-1 to AL-10 are ten table rows; FCIA's sixteen dimensions FC-1 to FC-16 count sixteen as listed; Part 28 Area 15 is "The Contextual Earning Law" with 15.4 "The Three-Beat Test"; Part 2 Rule 5.3.2a says only `/revise-area` changes a written Area file in place and a redraft archives the pair first (matches ALCA line 59-60); Part 38 Rule 9.9.2 exists; the Reader-Reveal Timing Law is cited by Part 36 as living in `audit/guardrail-fcia.md` (matches).
Manifest line counts taken by Grep `^` count: dependency-graph.json 2,270, domain-map.json 272, ledger-architecture-map.json 163, skill-index.json 14,438.

Candidate notes:
- N3 (strengthened) `guardrail-ccia.md` line 24-26 "ends by updating `.claude/canon-manifest/` ... mandatory" against `commands/run-canon-audit.md` line 76-77 "Any finding that implies ... manifest change ... is reported for explicit decision, never auto-applied" and the scorecard line 38 (read-only lanes).
- N10 `guardrail-alca.md` line 53-60 (Part 41 bullet) reads the date line per "written Area file" and "Area row" only; the default build (Command C-42) writes no Area file and keys calendar rows by date segment. To check against audit-gate-law Whole-Chapter section.
- N11 `guardrail-fcia.md` line 33-34 "the Chapter or Section the author names" gives no default; `run-canon-audit.md` line 41-43 adds "the current Section when none is named".
- N12 `guardrail-forced-read-discipline.md` line 22-23 "about 2,200 lines together" against 2,270 + 272 + 163 = 2,705 on disk (the same figure is in `agents/continuity-checker.md`).
- N6 "all 4 agents" also at forced-read-discipline line 4.

### Files 12 to 15 (audit-gate-law, command folder; batch 3)

READ IN FULL: .claude/guardrails/audit/guardrail-audit-gate-law.md (402 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-command-law.md (194 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-deprecated-commands.md (59 lines)
READ IN FULL: .claude/guardrails/commands/guardrail-plan-then-auto-execution.md (141 lines)
Targeted reads for cross-references (not my group): commands/clean-slate.md lines 1-80; grep of commands for `C-n`, `disable-model-invocation`, "Parallel orchestration"; grep of `agents/*.md` frontmatter; scripts `chapter_builder.py` and `area_docx_creator.py` argument tables.

Verified from disk: the 41 rows of the command-law table equal the 41 command files that carry a code (each file's own `C-n` equals its table row; C-5, C-11, C-12 appear in no file; the seven command files without a code are exactly the seven the guardrail names; `compile-novel-md.md` line 9 says "It has no command code"). The 11 commands that carry `disable-model-invocation: true` on disk equal the list at command-law line 115-117. All five agents carry `model: claude-sonnet-5-5` and `effort: max`. The six `.py` files in `.claude/tools/` are area_docx_creator, area_md_creator, chapter_builder, manual_ledger_query, reset_story, saga_image_creator. `area_docx_creator.py check --file --expect present|absent` and `write --overwrite` exist; `chapter_builder.py` has `measure` and `write` subcommands with `--mode condensed|whole` and `--overwrite`. Part 38 Rules 1.2.2, 3.6.1, 6.1.1 to 6.1.4, 9.1.1, 9.1.3, 9.4.3, 9.4.5, 9.9.2, 9.9.3, 10.1.2, 11.1.2 and "38.13" exist; Part 2 Rules P2-Area-1, 5.3.2a, 6.3.2a, 6.6.1, 9.10.3 exist; Part 36 Areas 2.4, 14.1; Part 28 Areas 18.3.1, 19, 20.9; Part 19 Rule 19.1.2.4; Part 39 Areas 43.3 and 44.2; Part 41 Areas 2, 5, 6, 9 and the "last dark hour / dawn-to-dawn" text in Area 2; Part 30 Area 2 and P30-L5, L8, L9. The gate law's list of 24 checks, counted by hand, names 24 (the numbered #1 to #15 and the Parts 36, 28, 38, 36, 39, 39, plain-language, 44, 45 checks).

Candidate notes:
- N13 `guardrail-audit-gate-law.md` line 25 "the count stays 22" and line 125 "The count of checks is 23", in a file whose own rule says 24 (lines 23, 27, 44, 67). `guardrail-plan-then-auto-execution.md` line 89 example "check 11 of 22".
- N14 `/clean-slate` (C-44, `disable-model-invocation: true`) is missing from: command-law destructive-command lists (line 88-98, "The four commands that delete Area files"), deprecated-commands command set (line 37-46, 47 names against 48 files), plan-then-auto scope lists (line 4-26), `_index.md` line 87 ("C-1 to C-43") and line 107. The command itself (clean-slate.md line 24-28) carries a Cancel option and the commit-or-copy ask, so the omission is a stale list and steers nothing today.
- N6 "all 4 agents" / "4 pipeline agents" also at gate-law line 4, plan-then-auto lines 4-8, 61 and 85; the same two files name `chapter-editor` as a pipeline agent (gate-law line 315, plan-then-auto line 59) and its frontmatter is `claude-sonnet-5-5` / `max` like the other four.
- N15 gate-law lines 266 and 316, "the script `measure`": `measure` is a subcommand of `chapter_builder.py`, not a script; to compare with authorized-scripts-only.
- N8 (to settle with threshold-consultation) gate-law line 208-209 and `_index.md` line 37 both name the Area size range as the one blocking count; authority-tier-system line 54-64 does not.

### Files 16 to 20 (ledger folder and tools folder; batch 4)

READ IN FULL: .claude/guardrails/ledger/guardrail-ledger-schema-law.md (161 lines)
READ IN FULL: .claude/guardrails/ledger/guardrail-ledger-update-law.md (170 lines)
READ IN FULL: .claude/guardrails/ledger/guardrail-session-log-not-canon.md (46 lines)
READ IN FULL: .claude/guardrails/ledger/guardrail-story-spec-law.md (70 lines)
READ IN FULL: .claude/guardrails/tools/guardrail-authorized-scripts-only.md (82 lines)
Targeted reads for cross-references (not my group): Part 37 lines 38-61 (Thresholds C-1 to M-3) and 1783-1816 (Area 3.8); Part 38 lines 919-929 (Rules 9.8.1 to 9.8.3); Part 39 lines 6014-6027 (Rules 39.41.6.1, 39.41.6.2); `tools/manual_ledger_query.py` (grep); `commands/clean-slate.md` lines 1-80.

Verified from disk: 22 ledger folders = 22 Part 37 templates (Area 2: ten; Area 3.1 to 3.12: twelve); the 14 named-item Types equal the guardrail's list; Thresholds C-1, C-2, C-3, L-1, M-1, M-2, M-3, O-4, O-5, O-6, D-1 exist in Part 37; Part 38 Rules 1.2.3, 1.3.2, 1.4.2, 2.3.2 to 2.3.10, 2.4.9, 2.4.12, 3.2.2, 3.2.5, 3.3.2, 3.7.2, 4.2.1, 4.2.4, 6.1.5, 7.1.2, 7.2.1, 7.2.2, 9.1.2, 9.1.4, 9.2.x, 9.3.x, 9.4.x, 9.5.x, 9.7.x, 9.10.2, 10.4.x, 10.5.1, 11.3.4, 11.4.3, 11.5.1, 11.6.1 and Areas 9, 10, 11 (The Spec Chain, The Section Spec, The Novel-Part Spec) exist; Part 40 Rules 40.4.1.3, 40.4.1.6, 40.5.4.1, 40.6.1.4, 40.6.2.2, 40.7.4.1, 40.9.3.1, 40.12.2.1, 40.12.3.1 exist; Part 42 Rules 42.3.4.2, 42.10.8.1, 42.10.10.3, 42.11.8.1, 42.12.2.3, 42.12.5.1 and Area 16 exist; Part 39 Rules 39.4.3.1, 39.23.1.5, Areas 41.2, 41.4, 42 exist; Part 19 Rules 19.1.2.3 to 19.1.2.7, 19.6.1.1 exist; Part 28 Areas 4.6, 18.4.1 to 18.4.4, 20.3 exist; Part 2 Rules 9.12.2, 9.13 exist; Part 3 Rule 1.7 exists; the spec tree on disk (section-1-spec.md, part-N-spec.md, chapter-NNN-spec.md, `_index.md`, 13 spec files) equals the tree drawn in story-spec-law; `/next-area` and `/force-ledger-audit` both have a Step 5. Threshold C-3 in Part 37 itself says "C-38 may flag a Side Character as a potential Hero candidate", so the guardrail's "C-38 emits only the Hero-candidate flag" restates the skill.

Candidate notes:
- N16 `guardrail-ledger-schema-law.md` line 148-150 ("`/hard-reset` and `/reset-story` clear Section 12 ... Nothing else may delete or edit a Section 12 entry") and `guardrail-story-spec-law.md` line 58 ("the completion text is kept as history (Rule 9.8.1)"; "a variance note records the rollback") against `commands/clean-slate.md` lines 49-55 and 66-67, whose Scrub rules empty the Section 12 log and remove "completion records, reset and rollback blocks". Part 39 Rule 39.41.6.2 names only `/hard-reset` and `/reset-story`; Part 38 Rule 9.8.1 says "completion text is kept as history". The command is the author's newest, so the rules lack the C-44 exception.
- N17 `guardrail-authorized-scripts-only.md` line 21-22 ("It reads no move-name length or situation") against `tools/manual_ledger_query.py` line 2000 (C-30: "name ... has {w} words (one to three allowed)") and `guardrail-ledger-schema-law.md` line 63-64 ("checks C-23 to C-31 (which do read name length)"). The script stays read-only.
- N6 "all 4 agents" also at authorized-scripts-only line 4 (and the same file names five agents at line 64), session-log-not-canon line 4, story-spec-law line 4.
- N15 "script `measure`" (gate-law lines 266, 316): authorized-scripts-only names six scripts and never `measure`; `measure` is a subcommand of `chapter_builder.py` (script line 481).

### Files 21 to 25 (quality folder, batch 5)

READ IN FULL: .claude/guardrails/quality/guardrail-plain-language.md (395 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-level-once.md (28 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-threshold-consultation.md (65 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-content-density-law.md (59 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-tier0-narrative-quality.md (101 lines)
Targeted reads (not my group): Part 29 Rule 29.12.1.3 (line 511); Part 35 grep for the whole-Chapter amendment; `tools/chapter_builder.py` grep; `commands/create-chapter.md` lines 209-218 and 309-316.

Verified from disk: Part 29 Rules 29.2.1.1b, 29.2.1.1c, 29.2.1.7, 29.2.1.7a, 29.4.4.1, 29.4.4.1a, 29.4.4.4, 29.12.1.3, 29.14.3.3 and Areas 4, 4.4, 16 exist; Part 29 Rule 29.12.1.3 already carries the Level-Once text (skill and guardrail agree); Part 36 has 27 `## Area` headings, P36-1 to P36-4, Rules 18.1.1, 18.2.3, 18.2.8, 22.1.1, 26.4.4 and Areas 2.4, 15.5, 16.2, 16.3, 17.x; the Check #16 list in tier0-narrative-quality (nine lettered dimensions A to I, then J, K and DP) counts twelve; the 11 CDL-2 categories count eleven; the Check #22 table lists 22-1 to 22-11 plus 22-D (no 22-12 is cited anywhere); `cdl2-density-tracking/phase-1/section-1-aggregate.md` exists, matching the guardrail's tracker path; `word_count` appears only in area_docx_creator.py and area_md_creator.py (never in chapter_builder.py). The 8 example exchanges and the worked sample in plain-language hold no contraction and no em dash (possessive "Marshal's" only).

Candidate notes:
- N9 (confirmed) `guardrail-authority-tier-system.md` line 39-40 lists the blocking Check #22 elements and omits 22-D, which `guardrail-plain-language.md` line 251 and 268 say FAILs at three or more instances in one Area block.
- N18 `guardrail-threshold-consultation.md` line 47-50 ("no counting code is added"; the Area size range "is the one structural limit") and `_index.md` line 37 against `tools/chapter_builder.py` line 349-350 (`_words()`, the whole-Chapter word band), authorized-scripts-only line 27-32 and gate-law line 320-327 (an out-of-band whole Chapter is a blocking finding). Gate-law line 326-327 also says "the write waits for the author to confirm the Chapter or send it back", but authorized-scripts-only line 31-32 and `chapter_builder.py` line 42-43 say the writer refuses an out-of-band text and no override flag exists; `commands/create-chapter.md` line 214-217 makes it a fix-and-measure-again loop before Gate 1.
- N19 `guardrail-content-density-law.md` line 22-24 ("The Area is the scored unit ... computed and displayed once, when the Area is written") against Part 35 line 222 and 356 ("for a Chapter built whole, the Chapter is scored once, one Chapter-level block") and gate-law line 389; the whole-built Chapter is the default build.
- N6 more places: plain-language line 5 ("all 4 agents"), threshold-consultation line 4 ("all four pipeline agents (Area Maker, Outline Planner, Continuity Checker, Area Scorer)"). `guardrail-level-once.md` line 4 names five agents, the Chapter Editor among them.

### Files 26 to 29 (quality folder, batch 6)

READ IN FULL: .claude/guardrails/quality/guardrail-battle-plausibility.md (48 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-situational-combat-selection.md (51 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-behavioral-authenticity.md (174 lines)
READ IN FULL: .claude/guardrails/quality/guardrail-entity-naming-law.md (184 lines)
Targeted reads (not my group): Part 44 Areas 5, 7 (lines 269-296) and 8; Part 5 Area 12; Part 6 Areas 2.1, 5.3, 6.2; Part 28 Areas 3.4, 19, 20.4, Rules 20.8.1 to 20.8.7; Part 40 Areas 5, 7, 13; Part 39 Rules 39.2.3.1, 39.2.3.2, 39.4.3.1a, 39.38.1.1, 39.40.2.5, 39.48.2.1; Part 42 Rules 42.3.3.1, 42.11.6.4, 42.13.1.1, 42.13.1.3; Part 16 Rule 16.16.4.2; Part 3 Rule 17.3.3 and Areas 7.2, 7.5, 12.4, 15.3; Part 12 Rule 2.2.3; spec registry `_index.md` lines 100-113.

Verified from disk: every Part, Area and Rule these four files cite exists (Part 44 Area 7.4 carries the "who may be wounded or killed" outcome rule that Check #23-5 cites; the hard caps 10 and 20 in the battle guardrail equal Part 44 line 157; Part 45 Area 11 is the Move Selection Test; the Check #20 element list in behavioral-authenticity names eleven live elements, matching the gate law). The Check #23 and Check #24 tables hold 23-1 to 23-7 and 24-1 to 24-8 as the gate law says. The entity-naming Type list repeats the 14 Types of Part 37 Area 3.8. `Open Guard Reading Cut` still stands in Part 42 (`manual-and-weapon-style-law`), so the grandfathering still has a home.

### Sweeps over the whole group (taken from disk)

- AL-6 forbidden realm vocabulary: Grep of all 29 files for the ten terms of `guardrail-prohibited-creative-acts.md`, case-insensitive. Hits only at `guardrail-prohibited-creative-acts.md` lines 32-34, inside the prohibition list itself. "Nascent" appears only at lines 32 and 34-35 of that file as the allowed plain adjective. No finding.
- Every `.claude/...` path named in the guardrails (about 100 mentions) exists on disk: all 28 guardrail files, `tools/area_docx_creator.py`, `area_md_creator.py`, `chapter_builder.py`, `manual_ledger_query.py`, `canon-manifest/*.json`, `domain-map.json`, `skill-index.json`, `docs/index.html`, `temp/`, `agent-memory/`, `story-memory/session-log/`, `story-memory/phase-section-part-chapter-area-specs/`, `story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md`.
- Slash commands named in the guardrails: the only name that is not one of the 48 command files is `/export-chapter`, named in command-law line 113, deprecated-commands line 48 and authorized-scripts-only line 8 as the deprecated, retired command. Lawful.
- Skill-index.json has 44 `skill_id` entries and the nested shape (`areas[]` with `area`, `title`, `anchor`, `line_count`, `related`) that `guardrail-consolidated-skill-reading.md` line 53-57 describes.
- The "all 4 agents" family: 13 files, the index and 12 guardrails (list under CG01-F04).
- Disk facts used: 44 skill folders; 22 ledger folders; 48 command files (41 with a code C-1 to C-44, minus C-5, C-11, C-12; 7 without); 5 agent files; 6 `.py` scripts; 29 guardrail files (28 plus the index); manifest line counts 2,270 + 272 + 163 = 2,705 for the three files the forced-read guardrail says total "about 2,200".

## VERIFIED FINDINGS (CG01)

Severity totals: Critical 0, Major 3, Minor 12, Info 4.

CG01-F01 | Major | cat 2 | `.claude/guardrails/audit/guardrail-ccia.md` line 23-25 | STRUCTURAL: yes
  Evidence: "ends by updating `.claude/canon-manifest/`. That last step is **mandatory**". Against `commands/run-canon-audit.md` line 76-77: "Any finding that implies a structural change (new skill, guardrail edit, manifest change, schema change) is reported for explicit decision, never auto-applied." Also `guardrail-canon-scorecard.md` line 38 ("Neither edits an audited file") and `_index.md` line 131-135.
  Wrong: the CCIA guardrail says a pass has not finished unless it updates the manifest, and the only command that fires CCIA (C-10) and the scorecard make every lane read-only and report a manifest change for the author's decision. The run protocol had to override the guardrail in words. A CCIA instance that follows its lane guardrail literally edits the manifest in a read-only run. Taken as Major, not Critical: the run's own protocol resolves it and no data is at risk. Fix for the author: say in guardrail-ccia that under `/run-canon-audit` the reconciliation is reported and applied only on the author's go-ahead.

CG01-F02 | Major | cat 2 | `.claude/guardrails/ledger/guardrail-ledger-schema-law.md` line 149 (also `guardrail-story-spec-law.md` line 58) | STRUCTURAL: yes
  Evidence: "Nothing else may delete or edit a Section 12 entry." and "the completion text is kept as history (Rule 9.8.1)". Against `commands/clean-slate.md` line 53-55 ("then empty the Section 12 log, the Deferred table and the superseded table to their headers") and line 49-50 (removes "as-built sync blocks, completion records, reset and rollback blocks").
  Wrong: the guardrails name `/hard-reset` and `/reset-story` as the only full resets that clear Section 12, and say a spec keeps its completion text and a variance note of a rollback; `/clean-slate` (C-44, added with the 2026-12-11 clean slate) empties Section 12 and strips completion records, rollback blocks and as-built blocks from specs. The command is the newer authority; the rule text has no C-44 exception, so the two cannot both be followed to the letter. The same wording sits in the source Parts (Part 39 Rule 39.41.6.2, `skills/character-behavioral-synthesis-law/SKILL.md` line 6025; Part 38 Rule 9.8.1, `skills/spec-story-specification-law/SKILL.md` line 921-922): for the skill instances. Taken as Major, not Critical: the command is safe (Cancel option, commit-or-copy ask) and is the newer text.

CG01-F03 | Major | cat 2 | `.claude/guardrails/quality/guardrail-situational-combat-selection.md` line 25 | STRUCTURAL: yes
  Evidence: "Applies to future writing only, starting with Chapter 006 (author ruling, 2026-10-19). Chapters 001 to 005 are left as written." Also at `_index.md` line 85 and 116, `guardrail-audit-gate-law.md` line 60 ("Chapters 001 to 005 are not checked."), `guardrail-situational-combat-selection.md` line 46; outside the group `agents/continuity-checker.md` ("do not run it on Chapters 001 to 005").
  Wrong: the blocking Check #24 is switched on by chapter number. The Chapters 001 to 005 it exempts are no longer written (the clean slate removed them and Chapter Specs 1.1.1.003 to 1.1.1.005 stand CONFIRMED with no Area written, spec registry `_index.md` lines 105-107), and Chapter numbers restart in each Novel-Part (registry rows 1.1.1.001 to 1.1.1.009, then 1.1.2.001, line 103-112), so "Chapter 006" and "Chapters 001 to 005" cannot be applied to the rewrite or to Novel-Part 2 without guessing. A literal reading skips Check #24 on every fight in the first five Chapters of each Novel-Part (Check #23 is not gated). Question for the author: does the exemption lapse with the written text, or is it keyed to a date as the Level-Once rule is (2026-10-31)? Taken as Major: a blocking check is at stake; latent until a rewritten fight reaches Gate 1.

CG01-F04 | Minor | cat 2 | `.claude/guardrails/_index.md` line 5 | STRUCTURAL: yes
  Evidence: "all four Starward Saga agents (Area Maker, Outline Planner, Continuity Checker, Area Scorer)". Disk: 5 agent files; all five carry `model: claude-sonnet-5-5` and `effort: max`. `guardrail-authorized-scripts-only.md` line 64: "none of the specialist agents (Area Maker, Chapter Editor, Outline Planner, Continuity Checker, Area Scorer)"; `guardrail-level-once.md` line 4, `guardrail-battle-plausibility.md` line 5 and `guardrail-situational-combat-selection.md` line 4 name the Chapter Editor.
  Wrong: the agent count "4" stays in the Applies-to line of 12 guardrails and the index (13 files) and `guardrail-plan-then-auto-execution.md` line 61 ("All 4 pipeline agents run at `model: claude-sonnet-5-5`"); the fifth agent (chapter-editor, which reads `_index.md` per its own line 38) is not counted. also at: gate-law 4; forced-read-discipline 4; authority-tier-system 4; consolidated-skill-reading 4; domain-ownership 4; plan-then-auto 7, 61, 85; session-log-not-canon 4; story-spec-law 4; behavioral-authenticity 4; plain-language 5; threshold-consultation 4; authorized-scripts-only 4. Minor: the chapter-editor's own file lists the guardrails it reads and later guardrails name it.

CG01-F05 | Minor | cat 2 | `.claude/guardrails/authority/guardrail-consolidated-skill-reading.md` line 65-67 | STRUCTURAL: yes
  Evidence: "There is no layer beneath the 39" and "The canon skill layer is 39 files and nothing else." Same file line 12 "There are 43 of them" and line 48 "is not counted among the 42"; `_index.md` line 95 "42 in total" and line 86 "43 skills in all".
  Wrong: four different counts (39, 42, 43) for one thing. Disk: 44 skill folders = the 43 Part skills of the table (the table has 43 rows and every name exists as a folder) plus `reference-military-organization-and-rank`. The table is correct; the prose counts are stale. Minor: nothing is routed by the count.

CG01-F06 | Minor | cat 2 | `.claude/guardrails/_index.md` line 87 | STRUCTURAL: yes
  Evidence: "commands C-1 to C-43 with C-5, C-11 and C-12 vacant". `guardrail-command-law.md` line 174 carries `Command C-44 | /clean-slate`; disk has `commands/clean-slate.md` (C-44, `disable-model-invocation: true`).
  Wrong: `/clean-slate` was added to the command-law table and its disable-model-invocation list (line 116) but not to the other lists that name the command set. also at: `guardrail-deprecated-commands.md` line 37-46 ("exactly those in the table of ... command-law" then 47 names, 48 files on disk); `guardrail-command-law.md` line 88-98 (destructive-command and commit-or-copy lists omit it, though `commands/clean-slate.md` line 24-28 does both steps); `guardrail-plan-then-auto-execution.md` line 14-15 (the human-invocation-only out-of-scope list omits it; it is classified nowhere); `_index.md` line 107. Minor: the command itself carries the safeguards.

CG01-F07 | Minor | cat 2 | `.claude/guardrails/audit/guardrail-audit-gate-law.md` line 25 and 125 | STRUCTURAL: yes
  Evidence: "the count stays 22" (line 25) and "The count of checks is 23" (line 125), in a file that says "a 24-check mandatory sequence" (line 23). Also `guardrail-battle-plausibility.md` line 27 "Gate 1 runs **23 checks**." and `guardrail-plan-then-auto-execution.md` line 88 example "check 11 of 22".
  Wrong: historic counts left in current text. Minor: every other mention says 24.

CG01-F08 | Minor | cat 2 | `.claude/guardrails/_index.md` line 3 and 91 | STRUCTURAL: yes
  Evidence: "Last Updated 2026-11-01" (line 3) while line 100 is dated 2026-12-12; "Parts 40 to 42 are Tier 1" (line 91) against `guardrail-authority-tier-system.md` line 41 "Tier 1 ... 40 to 45".
  Wrong: the index summary lags its sources. Minor.

CG01-F09 | Minor | cat 2 | `.claude/guardrails/authority/guardrail-authority-tier-system.md` line 39-40 | STRUCTURAL: yes
  Evidence: "elements 22-3, 22-6 and the new 22-8 to 22-11 block; 22-1, 22-2, 22-4, 22-5 and 22-7 inform." Against `guardrail-plain-language.md` line 251: "22-D (Directness, 2026-11-01) ... FAILs at three or more in one Area block".
  Wrong: the list of blocking Check #22 elements leaves out 22-D. Minor: the other guardrails and the gate law state it.

CG01-F10 | Minor | cat 2 | `.claude/guardrails/quality/guardrail-threshold-consultation.md` line 47-50 | STRUCTURAL: yes
  Evidence: "no counting code is added" and "The size range is the one structural limit". Against `tools/chapter_builder.py` line 349-350 (`_words()`), `guardrail-authorized-scripts-only.md` line 27-32 (script 6 "measures words per Area block") and `guardrail-audit-gate-law.md` line 320-327 (a whole-Chapter count outside its band blocks).
  Wrong: since 2026-10-07 the whole-Chapter word band (0.55 T to 0.72 T) is a second blocking count, enforced by code, in the default build. also at: `_index.md` line 36-37 ("The one exception is the Area size range"); `guardrail-authority-tier-system.md` line 58-59 ("never fails an Area, never blocks a scene", no exception named). Minor: the gate law states the band.

CG01-F11 | Minor | cat 2 | `.claude/guardrails/audit/guardrail-audit-gate-law.md` line 326-327 | STRUCTURAL: yes
  Evidence: "the write waits for the author to confirm the Chapter or send it back." Against `guardrail-authorized-scripts-only.md` line 31-32 "It refuses an out-of-band count" and `tools/chapter_builder.py` line 42-43 ("`write` refuses an out-of-band text"), which has no override flag (argument table, lines 481-503); `commands/create-chapter.md` line 214-217 makes an out-of-band count a fix-and-measure loop before Gate 1.
  Wrong: the whole-Chapter rule copies the Area wording and offers the author a confirm path that the one authorized writer cannot take. Minor: the pipeline stops safely and the command never reaches the prompt.

CG01-F12 | Minor | cat 2 | `.claude/guardrails/quality/guardrail-content-density-law.md` line 22 | STRUCTURAL: yes
  Evidence: "The Area is the scored unit." Against Part 35 (`skills/narration-content-density-law/SKILL.md` line 222) "for a Chapter built whole, the Chapter is scored once, one Chapter-level block" and `guardrail-audit-gate-law.md` line 389 ("the Chapter-level CDL-2 score").
  Wrong: the guardrail lags its source skill for the default (whole) build; no whole-Chapter note. Minor.

CG01-F13 | Minor | cat 2 | `.claude/guardrails/tools/guardrail-authorized-scripts-only.md` line 21-22 | STRUCTURAL: yes
  Evidence: "It reads no move-name length or situation". Against `tools/manual_ledger_query.py` line 2000 (check C-30: "name ... has {w} words (one to three allowed)") and `guardrail-ledger-schema-law.md` line 63-64 "checks C-23 to C-31 (which do read name length)".
  Wrong: the script description predates the cultivation axis of 2026-10-16; it still never writes (the safeguard holds). Minor.

CG01-F14 | Minor | cat 2 | `.claude/guardrails/audit/guardrail-alca.md` line 54-56 | STRUCTURAL: yes
  Evidence: "the first line of the text of each written Area file, agrees with the Area row that records that Area".
  Wrong: the date-line reading names only Area files and Area rows; a whole-built Chapter (the default build) has no Area file and its calendar rows are one per date segment (`guardrail-ledger-update-law.md` line 158; `guardrail-ledger-schema-law.md` line 126-127). Nothing says what ALCA reads for it. Minor.

CG01-F15 | Minor | cat 2 | `.claude/guardrails/audit/guardrail-forced-read-discipline.md` line 22-23 | STRUCTURAL: yes
  Evidence: "read in full (about 2,200 lines together)". Disk: dependency-graph.json 2,270 + domain-map.json 272 + ledger-architecture-map.json 163 = 2,705 lines.
  Wrong: stale size (the same figure is in `agents/continuity-checker.md`). Minor: the rule is read in full whatever the size.

CG01-F16 | Info | cat 2 | `.claude/guardrails/audit/guardrail-fcia.md` line 33-34 | STRUCTURAL: yes
  Evidence: "covers the Chapter or Section the author names". `commands/run-canon-audit.md` line 41-43 adds "(the current Section when none is named)". The guardrail gives no default. Observation.

CG01-F17 | Info | cat 2 | `.claude/guardrails/audit/guardrail-audit-gate-law.md` line 266 (also 315-316 and 372) | STRUCTURAL: no
  Evidence: "the script `measure`". `measure` is a subcommand of `chapter_builder.py` (line 481), and `guardrail-authorized-scripts-only.md` says exactly six scripts and never names `measure`. Shorthand that could be read as a seventh script. Observation.

CG01-F18 | Info | cat 2 | `.claude/guardrails/quality/guardrail-entity-naming-law.md` line 173-174 | STRUCTURAL: no
  Evidence: "(Varys's personal move, written in the frozen Chapter 001)"; `guardrail-battle-plausibility.md` line 12 "Chapter 3 failed that way". Origin notes that cite written Chapters the clean slate removed. They steer nothing (the grandfathered move name still stands in Part 42). Observation.

CG01-F19 | Info | cat 2 | `.claude/guardrails/authority/guardrail-consolidated-skill-reading.md` line 13 | STRUCTURAL: no
  Evidence: "the one exception to `<group>-<title>`, open for the author". The Part 42 folder name question is still marked open. Observation.

## FOR ANOTHER INSTANCE

- Skill instance for Part 38 and Part 39: Part 38 Rule 9.8.1 (`skills/spec-story-specification-law/SKILL.md` line 921-922, "completion text is kept as history") and Part 39 Rule 39.41.6.2 (`skills/character-behavioral-synthesis-law/SKILL.md` line 6025, only `/hard-reset` and `/reset-story` clear Section 12) carry the same gap as CG01-F02.
- Skill instance for Part 29: Rule 29.12.1.3 (line 511) cites "Part 38 Rule 2.4.13" for the level table; my Grep found Part 38 Rules 2.4.9 and 2.4.12 but I did not check 2.4.13.
- Agents instance: `agents/continuity-checker.md` repeats "about 2,200 lines together" (CG01-F15) and "do not run it on Chapters 001 to 005" (CG01-F03).
- Ledger or tools instance (category 6 or 7): stray crash dumps `.claude/story-memory/grep.exe.stackdump`, `.claude/story-memory/ledger-manuals/grep.exe.stackdump`, `.claude/story-memory/ledger-manuals/sh.exe.stackdump`.

## NOT READ

None. All 29 files of the group were read from first line to last.

## COUNTS

Critical 0 · Major 3 · Minor 12 · Info 4.

<!-- LOG END -->
