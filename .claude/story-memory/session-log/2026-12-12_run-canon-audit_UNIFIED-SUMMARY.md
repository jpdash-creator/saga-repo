# Unified Audit Summary: /run-canon-audit over all of `.claude/`, 2026-12-12

This is a log. It is not canon and no agent reasons from it. Nothing was edited by this audit: every finding
is reported for the author's decision.

## Overall

**Overall score: 24 of 100, band At risk, PARTIAL.** No Critical finding, so the Critical cap does not apply.

| # | Category | Score | Weight | Critical | Major | Minor | Files checked |
|---|---|---|---|---|---|---|---|
| 1 | Skills | 0 | 20 | 0 | 10 | 192 | 44 of 44 read in full |
| 2 | Guardrails | 6 | 15 | 0 | 4 | 18 | 29 of 29 read in full |
| 3 | Canon manifest and docs | 50 | 10 | 0 | 2 | 10 | 5 of 5 (skill-index.json read row range by row range) |
| 4 | Commands | 53 | 10 | 0 | 2 | 9 | 48 of 48 read in full |
| 5 | Agents and agent memory | 55 | 10 | 0 | 0 | 15 | 50 of 50 read in full; calibration 12 of 12 CAUGHT |
| 6 | Tools and settings | 72 | 5 | 0 | 1 | 6 | 6 scripts, requirements.txt and settings read in full; leftovers identified |
| 7 | Ledgers and specs | 0, PARTIAL | 15 | 0 | 12 | 114 | 150 files read in full; Manual Ledger by tool and 17 named files |
| 8 | Written story | N/A | (15) | | | | no written Area or Chapter file exists |

Overall = (0x20 + 6x15 + 50x10 + 53x10 + 55x10 + 72x5 + 0x15) / 85 = 2,030 / 85 = 23.9, rounded 24.
Totals: 0 Critical, 31 Major, 364 Minor. Info items are not scored.

**How to read the number.** The scale deducts 10 for a Major and 3 for a Minor with a floor of 0 and no
allowance for how much text a category holds. Categories 1 and 7 hold 6.9 MB and about 10.7 MB, were read in
full, and floor at 0 on Minor findings alone (192 and 114). The number therefore shows that many findings
exist. It does not show a broken system: no Critical was found, the forbidden realm vocabulary sweep was clean
in every file, every index agrees with its files, the calendar and distance arithmetic recomputed clean, and
the unwritten state holds. Read the findings, not the number. (Recorded as Info I-1 against the scorecard.)

**PARTIAL.** Category 7 carries PARTIAL because 710 `_rename-map` CSV files and `names.json` in
`ledger-manuals/` were read by neither the validate tool nor an instance (three were sampled). Every other
file of every lane was read in full by one instance.

## How the run was made

- Inventory: 2,924 files under `.claude/`, each assigned to one scorecard row; none fits no row.
- Manual Ledger check: `python -X utf8 -B .claude/tools/manual_ledger_query.py validate`, exit 0, RESULT 0 FAIL,
  1 INFO (C-29, EAR Support share 9% below the 15% Secondary target). It read 1,848 CSV files.
- All seven JSON files under `.claude/` parse.
- The command names five instances. The audited text is about 17.7 MB, so each lane was split by disjoint file
  groups: 58 continuity-checker instances, launched in one message, all read-only, each writing only its own log
  in this folder (`2026-12-12_run-canon-audit_<ID>.md`). The shared hand-off they worked from is kept beside
  this file as `2026-12-12_run-canon-audit_00-protocol.md`.
- Instances: SK01 to SK19 (skills, CCIA and ALCA rule-facing in one read), CG01 (guardrails), CM01 (manifest and
  docs), LH01 to LH05, LS01 to LS08, LV01, LF01 to LF03, LW01, LW02, LX01 (ledgers), LP01 to LP09 (specs),
  HC01, HC02 (commands), HA01 to HA04 (agents, agent memory, tools, settings, temp), FC01 (FCIA), CAL1
  (calibration). All 58 reported NOT READ: none for their groups.
- The orchestrating command re-opened the cited lines for the findings marked (verified) below and changed
  three ratings: HA01-F11 from Major to Minor (the missing Edit tool is supplied at run time by
  `memory: project`); the contraction note from Minor to Major where instances split; LW01's note on two
  side-index rows was reversed (the index is right and the location line is the residue, finding 7.12).
- Findings that share a root cause are merged and charged once, to the category that owns the rule.

## Critical

None.

Two Major findings would be Critical on a strict reading and need the author's ruling: 4.2 (an ad hoc
python-docx read-back against "exactly six scripts") and 6.1 (the reset flow removed text the scrub rules keep).

## Major (31)

### Category 1, Skills (10)

- **1.1 Part 6 lacks two move functions other Parts rely on.** `skills/cultivation-move-taxonomy-law/SKILL.md:565-577`
  Area 3.7 holds 3.7.1 Heal, 3.7.2 Empower and 3.7.3 Sense only. `manual-and-weapon-style-law/SKILL.md:1407`
  records 3.7.4 Revive and 3.7.5 Cleanse as "applied 2026-10-16"; also cited at Part 42 :1492, Part 44 :377,
  `dependency-graph.json:2203`, `skill-index.json:14163`. STRUCTURAL. (SK08-F01, SK07-F01; verified)
- **1.2 Part 42 lags the author's rulings recorded in the Manual Ledger.** `manual-and-weapon-style-law/SKILL.md:731`
  "The whole registry therefore holds 4,442 generic manuals" ignores the Gale firearms reduction
  (`ledger-manuals/_index.md:22`; the tool counts 4,358). Questions Q1, Q4, Q9, Q10, Q12 are listed open though
  approved (`_index.md:23`). Rule 42.12.2.3(g) at :1193 grandfathers ***Open Guard Reading Cut*** as "written in
  Chapter 001"; the move was renamed ***Lustrous Foible*** on 2026-12-11 and nothing is grandfathered (also
  `agents/area-maker.md:279`, `agents/continuity-checker.md:300`, `guardrail-entity-naming-law.md:173`,
  `ledger-schema-law/SKILL.md:1839`). Area 16 (cultivation axis) is missing from the Overview, from
  `skill-index.json:13410` (area_count 15), `domain-map.json:252` and `ledger-architecture-map.json:151`.
  Lines :1008-1010 say validate runs C-1 to C-22 with a `name` command; the tool lacks C-22 and part of C-10 and
  ships `find-name`, `stats`, `affinity`. STRUCTURAL. (SK08-F02, F03, F04, F13; HA03-F01; CM01-F05; verified)
- **1.3 Two rules disagree on whether a missing planned Signature blocks Gate 1.**
  `character-behavioral-synthesis-law/SKILL.md:6321` (Rule 39.46.2.2) "a listed, non-blocking difference";
  `spec-story-specification-law/SKILL.md:657` (Rule 6.1.1(b)), `guardrail-audit-gate-law.md:32` and
  `guardrail-story-spec-law.md:66` list the Behavioral Plan as a core item that blocks. The guardrail wins by the
  index's rule, so this is Major and not Critical. STRUCTURAL. (SK19-F02; verified)
- **1.4 Part 19 leaves a speaker unnamed where Part 28 forbids it.** `character-side-character-law/SKILL.md:352`
  (Rule 19.9.1.3) "An incidental speaker stays a role (the ferryman, the gate guard)";
  `narration-novel-creative-flexibility-law/SKILL.md:1527` "There is no role-only speaker". Check #17(a) blocks.
  STRUCTURAL. (SK11-F20; verified)
- **1.5 Who may change a Tier D code.** `character-evolution-law/SKILL.md:63` (Rule 43.2.1.5) "a one-line
  replacement of the picked code, ruled by the checker"; `character-behavioral-synthesis-law/SKILL.md:235`
  "Only the author alters a token ... Check #21 does not fire for a Tier D person" (also Part 19 :140, Part 37
  :1146); Part 39 :6164 contradicts its own :235. STRUCTURAL. (SK11-F14; verified)
- **1.6 Part 31 fuels Model D with a material it cannot use.** `synergy-cultivation-technology-law/SKILL.md:668-669`
  makes Model D fully operational at CCT-11 on Core and dates Divine Liquid to EA-14; the same Part requires CI
  Level 11 and above for Model D (:1065), whose lowest fuel is Divine Liquid Grade 1 (:695), and says Divine
  Liquid is available "at CCT-11 and above" (:150). Likely origin `society-civilization-law/SKILL.md:283` against
  :196. STRUCTURAL. (SK05-F01)
- **1.7 A debt has no lawful home in the ledger.** `character-consequence-law/SKILL.md:230` records a Material
  Consequence in Section 6 as a Standing Condition; `ledger-schema-law/SKILL.md:233` sends standing conditions,
  a debt included, to Section 13, which has no field for one (:349-366). STRUCTURAL. (SK12-F08)
- **1.8 Part 11 gives two answers on what a Gem can fuel.** `energy-substance-law/SKILL.md:622` "MT2–Xian
  (Intermediate and below)" against :932 "Basic through Elite". STRUCTURAL. (SK09-F01; verified)
- **1.9 Part 11 waives a level two other Parts require.** `energy-substance-law/SKILL.md:1247` "the extra level
  of Part 8, Rule 6.4.2 is not needed", against Part 8 Rule 6.4.2 (:980), Part 31 Rule 9.1.3 (:699) and its own
  Rule 13.1.1. STRUCTURAL. (SK09-F02; verified)
- **1.10 Part 11's naming rule breaks the Move-Naming Law.** `energy-substance-law/SKILL.md:974` "must identify
  the substance type", with the model name ***Fire Core — [Base Technique Name]*** (an em-dash, and a name tied
  to a substance), against Part 42 Rule 42.12.2.3 and Part 29 Rule 29.2.1.1b. STRUCTURAL. (SK09-F19; verified)

### Category 2, Guardrails (4)

- **2.1 `/clean-slate` (C-44) is not written into the rules it acts under.**
  `guardrails/ledger/guardrail-ledger-schema-law.md:149` lets only `/hard-reset` and `/reset-story` clear a
  Section 12 log ("Nothing else may ..."); `guardrail-story-spec-law.md:58` says completion text is kept;
  `commands/clean-slate.md:49-55` clears Section 12 and removes completion and rollback blocks. The same gap
  stands in Part 38 (`SKILL.md:88`, :700, :840, :922, Rules 1.2.3, 7.1.1, 7.2.1, 9.8.1), Part 39 (Rule
  39.41.6.2, :6025), Part 2 Rule 5.3.2 and the spec registry (`_index.md:48-54`). C-44 is also missing from
  `guardrails/_index.md:87` ("C-1 to C-43"), `guardrail-deprecated-commands.md:37-46`,
  `guardrail-plan-then-auto-execution.md:13-15`, the confirmation paragraph of `guardrail-command-law.md:88-98`
  and the docs page. `clean-slate.md:27-28` lets an earlier author message stand in for the confirm question,
  the one destructive command that may. STRUCTURAL. (CG01-F02, F06; LP01-F01; SK19-F01; SK17-F03; HC02-F01,
  F02; verified)
- **2.2 The rules still exempt Chapters 001 to 005 from Checks #23 and #24; the author has ruled they apply.**
  `guardrails/quality/guardrail-situational-combat-selection.md:25` "starting with Chapter 006 ... Chapters 001
  to 005 are left as written" (also `_index.md:85`, :116; `guardrail-audit-gate-law.md:60`; Part 45 Rule
  45.12.4.1 at `SKILL.md:385`; Part 44 :345; `agents/continuity-checker.md:454`; `area-maker.md:136`;
  `outline-planner.md:669`; `commands/next-area.md:305`; `create-chapter.md:239`).
  `chapter-006-spec.md:980` records the author's answer of 2026-12-11 that both Checks "DO apply to the
  rewritten Chapters 001 to 005"; only `story-memory` was searched when it was applied. STRUCTURAL.
  (CG01-F03; HA01-F09; SK07-F08; verified)
- **2.3 The gate law carries the superseded turn-length wording.** `guardrail-audit-gate-law.md:25` "turns
  usually two to four connected sentences" as part of the Check #4 pass or fail item; Part 29 Rule
  29.2.1.7a(3) (`SKILL.md:103`, amended 2026-11-01) calls it "a floor against clipped fragments only", and
  `guardrail-plain-language.md:53-55` quotes the author: "It can be short or long, does not matter." The stale
  form with "(shorter only for a real interruption or shock)" is also in `agents/area-maker.md:170`,
  `chapter-editor.md:82`, `continuity-checker.md:268`. STRUCTURAL. (SK17-F11; verified)
- **2.4 CCIA must end by updating the manifest, and this command forbids it.**
  `guardrails/audit/guardrail-ccia.md:23-25` "That last step is **mandatory**"; `commands/run-canon-audit.md:76-77`
  and the scorecard make every lane read-only. This run held the update back. STRUCTURAL. (CG01-F01; verified)

### Category 3, Canon manifest and docs (2)

- **3.1 The dependency graph holds the Part 8 and Part 33 weapon-tier edge in both directions, both HARD.**
  `canon-manifest/dependency-graph.json:121-126` (Part 8 depends on Part 33) and :576-581 (Part 33 depends on
  Part 8). The first is entered backwards. STRUCTURAL. (CM01-F01; SK03-F17; SK04-F21; verified)
- **3.2 The domain map misstates what Parts govern.** `canon-manifest/domain-map.json:72` gives Part 11 "CPM
  Grade 1–20 ... Heavenly Scale Grade 1–17" (Part 11 has fourteen levels per state; Part 3 Area 3.3 owns the
  Heavenly Scale); :36 gives Part 5 "weapon discharge rules, psych-state modifiers, rank authority"; stale or
  wrong rows also for Parts 3, 7, 13, 14, 19 (:120), 22 (:138), 23 (:144), 31, 33 (:204), 20 (:126).
  STRUCTURAL. (CM01-F02; SK07-F02; SK06-F19; SK09-F11; SK10-F03; SK11-F12; SK12-F02; SK13-F16; SK14-F08;
  verified at :36 and :72)

### Category 4, Commands (2)

- **4.1 The whole-Chapter build is not carried through the commands.** `commands/next-part.md:153` and
  `next-section.md:224` run `/next-area` for the opening Area, and `next-area.md:49-52` refuses a Chapter whose
  Build mode is `whole`; nine of the ten Chapter Specs read `whole` (only 1.1.1.001 reads `by-area`). Also
  `next-phase.md:60`; the compile commands and `hard-reset.md:23` offer only `/chapter-builder`, which refuses
  a whole-built Chapter (`compile-phase.md:13-18`); `restore-archive.md:13-14`, `reset-phase.md:42-48`,
  `redraft-area.md`, `force-ledger-audit.md:101-136`, `update-ledger.md:44` handle `area-NN` pairs only;
  `start-story.md:35` tests for a fresh start by looking for `area-NN` files only. In the skills: Part 41
  "One Row per Area" (`worlds-calendar-law/SKILL.md:396`), Part 28 Rule 19.2 (:1417) and Part 2 :1296 omit
  C-42, Part 2 Rule 5.3.5 (:639), Part 28 Rule 18.3.3 (:1340) against Part 2 Rule 10.5.1 (:1414).
  STRUCTURAL. (HC01-F07, F04; HC02-F03, F04, F05; SK10-F15; SK16-F06; verified)
- **4.2 Two commands read the Chapter file back with ad hoc python-docx.** `commands/create-chapter.md:316`
  "Read the written `.md` and `.docx` back (python-docx, the paragraph list)"; `chapter-builder.md:77` "open the
  `.docx` with python-docx". No authorized script reads a Chapter file back (`area_docx_creator.py check` reads
  Area files). `guardrail-authorized-scripts-only.md` allows exactly six scripts. No script file exists beyond
  the six and nothing is written, so this is rated Major; the author decides whether a read-only inline read is
  a Tier 0 breach. STRUCTURAL. (HC01-F05; verified)

### Category 6, Tools and settings (1)

- **6.1 The reset flow treats a four-part spec reference as an Area citation.** `tools/reset_story.py:120`
  matches `1.1.1.005` as well as `1.1.1.005.02`. Git shows `gale-kingdom-military.md` reading "Chapter Spec
  1.1.1.005" at commit 6ca480a and "Chapter Spec," at 7504406, after the reset of 2026-12-11. About 58 lines in
  14 ledger files now name "Chapter Spec" with no number (`gale-kingdom-military.md` 14, side `_index.md` 10,
  named-items `_index.md` 5, `redhaft-vanguard.md` 4, `nine-halls.md` 4, `aster-house.md` 4, `valia.md` 4).
  `clean-slate.md:63-65` says plan references stay. 252 lines in 52 ledger files still carry four-part
  references the next reset would flag. The numbers are recoverable from commit 6ca480a. STRUCTURAL.
  (HA03-F04; LF02-F02; verified)

### Category 7, Ledgers and specs (12)

- **7.1 Eighteen character files say contractions are lawful in dialogue.** For example
  `ledger-character-hero/hercules.md:189` "contractions are now lawful in this character's dialogue ... may use
  contractions", in a bullet that opens "contractions are categorically prohibited". Part 29 Rule 29.2.1.1c
  (`SKILL.md:75`) has barred them in narration and dialogue since 2026-10-16. Files: aalia, aegon, aeries,
  bison, hercules, valia, varys; brannic-ost, corin-vale, doran-fell, edran-voss, isolde-farrow, kellan-rothe,
  maren-cole, ossian-kade, tamsin-holt, vaneth, yun-ashvale. (Ten instances; verified)
- **7.2 Six of eight hero files carry a primacy label.** `aegon.md:150` "Aegon is designated a MAIN primary
  protagonist of the entire Starward Saga"; also `hercules.md:197`, :256, `varya.md:155`, :172,
  `aeries.md:159`, `bison.md:219`, `valia.md:172`, :188. Part 17 Rule 17.1.6.1 (`character-hero-law/SKILL.md:101`)
  bars "MAIN" and "Primary" in a ledger file and Rule 17.1.6.7 makes it an AL-8 FAIL. (LH02-F01; verified)
- **7.3 The address ruling of 2026-10-18 is not carried into the hero ledgers.** `aegon.md:353`, :415-469 write
  the Gale acknowledgment and wind-name system as live; `aalia.md:273-441` and `aeries.md:292-391` apply the
  superseded forms; hero `_index.md:78` admits "not yet rewritten" while :120-129 reads all eight blocks
  "complete". The ruling is at `gale-kingdom-state.md:214-222`. (LH02-F03; LH01-F05)
- **7.4 Template fields are missing from files Part 37 Area 5 says are backfilled now.**
  `ledger-schema-law/SKILL.md:2290` names the eight heroes, the Section 1 side cast and the Section 1 locations
  and kingdom-state files. Missing: about 27 hero-only fields of Area 2.3 in all eight hero files; Section 14
  in 13 of 18 side files; later fields in 14 of 26 location files read by LW01; the Collective Behavior Code
  stub in 28 of 52 location files; older layouts in five faction files. (LH03-F02; LS04-F03; LW01-F03, F04;
  LF02-F07; LF03-F03; verified at :2290)
- **7.5 The Manual Ledger registers say the cultivation axis is not built.** `ledger-manuals/_index.md:28`
  "not generated yet (design only)" while the tool counts 2,837 cultivation manuals in 65 of 65 disciplines;
  `ledger-named-moves/_index.md:153` says `cultivation/kits.csv` "does not exist yet" and the file exists with
  Valia's row; twelve cultivation kit rows sit in `character-kits.csv:38-49` instead of `cultivation/kits.csv`
  (Rule 42.16.3.2), and the tool reports them as "not yet generated". (LX01-F01, F05, F06; verified)
- **7.6 Named-Move register rows point at holders with no pointer back.** `ledger-named-moves/_index.md:97`,
  :102, :103 name Varya and Aegon through a Manual Kit line; `varya.md:204` reads "Manual Kit: none"; twelve
  rows point at `redhaft-vanguard.md` and `azure-sky-military.md`, which hold no pointer. (LX01-F07)
- **7.7 Nine Chapter Specs predate Level-Once and Part 45.** No `Level Table` and no Mention column (Part 38
  Rule 2.4.13) in `part-1/chapter-001-spec.md` to `chapter-009-spec.md`; only `part-2/chapter-001-spec.md`
  has one. The 5.0a tables still plan restated levels (for example `chapter-005-spec.md:139-143`, :151-152;
  `chapter-006-spec.md:119-146`; `chapter-003-spec.md:95`, :121). The fight Areas of Chapters 003, 004 and 005
  carry no Situation line (`chapter-004-spec.md:329`, :420, :514). `chapter-004-spec.md:916-917` records both
  as observations for the author. (LP07-F01; LP08-F01; LP05-F01; LP03-F06; LP04-F03; LP06-F02, F03; LP09-F01;
  verified by count)
- **7.8 Chapter Spec 005 contradicts itself on a cost.** `chapter-005-spec.md:369`, :389, :426, :825 plan the
  Area 03 payment of Aeries's costly behavior; :864 defers it; `part-1-spec.md:726` records it lapsed.
  (LP07-F02)
- **7.9 Chapter Spec 005 cites a faction code that was amended.** `chapter-005-spec.md:783` "the code's NO MARK
  holds that the hafts stay wrapped in sacking" (also :171, :238, :336); `redhaft-vanguard.md:90` (2026-10-22)
  now sets a plain red band under the coats, which `chapter-009-spec.md:512` makes the first colour seen.
  (LP07-F03; verified)
- **7.10 Specs tell Gate 2 to write entries the ledgers already hold.** `chapter-002-spec.md:657` "Each hero
  gets a new Evolution Entry in Section 14 ... written at the one Gate 2" (also :682, :693;
  `chapter-008-spec.md:759`; `chapter-006-spec.md:843`); `hercules.md:1174-1183`, `bison.md:1265-1273`,
  `varys.md:1158-1159` already hold them, and Section 14 is append-only. Registrations listed as owed that
  exist: `chapter-001-spec.md:534`, `chapter-009-spec.md:168`. (LP04-F01; LP08-F03; LP03-F05; LP09-F03)
- **7.11 Part 2 Chapter Spec 001 plans no age-band anchor for Aegon.** `part-2/chapter-001-spec.md:490`
  "no other anchor is added"; Aegon (YC-1) speaks in Areas 04 and 05, and Rule 39.34.1.1 with Check #20
  element 20-11 asks one per YC-1 character per Area. (LP05-F02)
- **7.12 Written-history residue survives the scrub.** `ledger-worlds-location/azure-sky-kingdom.md:219`
  "Where Ansel Roke and the mine's clerk, Perrin Lisle, lie badly hurt" (a state Chapter 003 produces; the side
  index rightly reads "none recorded at story start"); `sapphire-ascent-academy.md:131-132` two quoted
  narration lines; `ledger-manuals/character-kits.csv:37` "used on the page in Chapter 003" and
  `cultivation/kits.csv:2` "shown on the page"; side `_index.md:73`, :311; "Only what the prose established"
  in `ashford.md:10` and five more; spec notes about removed drafts (`chapter-003-spec.md:830-857`,
  `chapter-004-spec.md:901-908`, `chapter-009-spec.md:1130`, `chapter-005-spec.md:866-867`).
  `part-1-spec.md:514` keeps prose-only details of Chapter 003 as a carry-in, and `chapter-004-spec.md:246`,
  :804, `chapter-007-spec.md:29` and `chapter-005-spec.md:390` rely on details the earlier specs do not plan.
  The author's own review of these, `.claude/temp/prose-facts.md` (336 facts), has decisions through fact 76.
  (LW02-F04; LW01-F06; LX01-F09; LS01-F09; LP02-F01; LP03-F07; LP05-F03; LP06-F08; LP09-F05; verified at :219)

## Minor (364)

Each line below is one finding after merging. The single-file findings not named here are listed one by one,
with line and quote, in the instance logs named at the end of each category.

### Category 1, Skills (192)

Merged roots:
- "Thirteen-section" character template where Section 14 is required: Part 37 :120 and seven more places,
  Part 39 :5807, Parts 17 :390, 18 :299, 19 :456; `guardrail-ledger-schema-law.md:91`, :94.
- Stale Tier 1 range "40 to 42" (guardrail says 40 to 45): Parts 8 :9, 9 :9, 30 :9, 31, 37 :22.
- Header "Last Updated 2026-10-05" under later amendments: Parts 36 :11, 39 :11.
- "[RUN CANON AUDIT] (C-10) manually invokes the FCIA" boilerplate in 17 skills.
- "40+ affinity types" where Part 4 closes the set at 50: Parts 10, 11, 12, 21, 31, 32.
- Legacy gate names ("Audit Pass 1/2", "Post-Output Audit", "Two-Audit Mandate"): Parts 2, 6, 28, 29.
- Part 39 :5858-5862 gives the Signature table nine columns and says Part 37 Area 2.1 "carries the same
  columns"; Part 37 :291-293 has five. The ledgers follow Part 37. (Eight ledger instances; verified)
- Part 19 :70 "A person the Chapter Spec names is never Tier D" against Part 38 :324 "records them as Tier D".
- Part 30 :441, :845 "(the ledgers keep it AUTHOR-PENDING)" and :341 "(empty)" lag the ledgers.
- Part 37 :429 hero "Current Psychological State" words differ from Part 26 Area 16.

Most useful single findings:
- Part 30 :318 (also :25, :343) Laws P30-L8 and P30-L9 declare themselves Tier 0 inside a Tier 1 Part
  (SK15-F08; needs an author ruling).
- Part 29 :75 puts the contraction bar at "Gate 1 Check #3"; the gate law says Check #4 (SK17-F09).
- Part 29 :89 cites "Gate 2 Rule 10.5.8", which exists nowhere (SK17-F12).
- Part 38 :245, :415, :533: the Engagement Ledger and Situation line are not in the template Fight field or
  Rule 3.3.2, which Parts 44 and 45 cite for them (SK19-F03). Part 38 :147 writes an empty Last Sync as an
  em-dash; every spec writes "none" (SK19-F04).
- Part 44 :210 Engagement Ledger column omits offset (f), the limit break (SK07-F03).
- Part 45 :22 and :275 cite the wrong Area and Rule number for the Move Selection Test and move-name spam
  (SK07-F04).
- Part 3 :583 and Part 40 :393, :377 restate P30-L9 without the 2026-10-19 exception (SK06-F02; SK09-F21).
- Part 3 :1337 against :1359: a gap of exactly 3 minor steps is open in one rule and closed in the next
  (SK06-F07).
- Part 26 :52 against :437: "loss of a mentor" is PIS-4 in one table and PIS-5 or higher in another; a PIS-7
  event opens Check #21 (SK12-F05).
- Part 27 :827 fixes CSS bands the Chapter Spec is meant to decide (SK12-F10).
- Part 25 :1209 sets the Part 28 gate at CCT-16+; Parts 21 and 28 say CCT-15+ (SK15-F03).
- Part 14 :355 against Part 15 :497-517 on travel time for 1 AU (SK10-F09).
- Part 24 :397 rules soul scans by the Part 3 Three-Level Rule; Part 4 Area 2.9 uses the soul ladder
  (SK14-F02).
- Part 8 :943 against :960 on Relic Class 3 at Tier 7; :1819 storage scale inverted (SK03-F02, F10).
- Part 33 :431 caps augmentation at +1 tier and then prices +2; :662 against :678 on the Stellar Igniter
  (SK04-F15, F16).
- Part 18 :187 lets a Xiantian villain beat a Core cultivator on grounds Part 3 and Part 44 do not allow
  (SK11-F08).
- Part 23 :306 and Part 37 :1195 cite the reference skill as a rule source; the guardrail says it is never
  cited as canon (SK13-F21, F22).
Logs: SK01 to SK19.

### Category 2, Guardrails (18)

1. Stale Gate 1 check count: `guardrail-audit-gate-law.md:25` "22", :125 "23"; `guardrail-battle-plausibility.md:27`
   "23"; the count is 24. Also Parts 36 (:854, :990, :1372), 39 (:6125), 40 (:212, :469), 41 (:294, :444); ledger
   indexes hero :86, side :361, villain :116; `docs/index.html:507-509`.
2. "All 4 agents" in `_index.md:5` and twelve guardrail headers; five agent files exist.
3. Skill counts 43, 42 and 39 (`guardrail-consolidated-skill-reading.md:12`, :48, :65, :67; `_index.md:86`, :95);
   the disk holds 44 folders, 43 Parts and one reference skill.
4. `guardrail-threshold-consultation.md:48-50` "no counting code"; `chapter_builder.py` counts words.
5. `guardrail-audit-gate-law.md:326-327` lets the author confirm an out-of-band whole Chapter; the script refuses
   one.
6. `_index.md` header date and Tier 1 range.
7. Element 22-D missing from `guardrail-authority-tier-system.md`.
8. `guardrail-content-density-law.md` "Area is the scored unit"; a whole Chapter is scored once.
9. `guardrail-authorized-scripts-only.md:21` "reads no move-name length"; the tool's check C-30 counts name
   words (also `ledger-manuals/_index.md:26`).
10. `guardrail-alca.md` date-line bullet names Area files only.
11. `guardrail-forced-read-discipline.md` "about 2,200 lines"; the three files hold 2,705.
12. `guardrail-tier0-narrative-quality.md:37` "Voice Signature"; the Parts say "Own-Signature Test".
13. `guardrail-entity-naming-law.md` differs from Part 28 Area 20 on one point (SK16-F12).
14. `guardrail-fcia.md:9-17` numbers only FC-15 and FC-16; skills cite FC-7, FC-9, FC-13.
15. `guardrail-story-spec-law.md:47` cites Rule 10.1.1; the Coverage rule is 10.1.2.
16. `guardrail-alca.md:36` "closing audit notes"; 3 of 44 skills have one.
17. `_index.md:25` and `guardrail-story-spec-law.md:23` allow only 1,600, 1,800 and 2,000; Part 38 Rule 2.3.9
    allows a raised figure and six Chapter Specs use 2,800 or 3,000.
18. "A `[REVISE AREA]` send-back goes through `/revise-area`" (`guardrail-behavioral-authenticity.md:123`,
    `guardrail-audit-gate-law.md:60`) beside `guardrail-command-law.md:86`, which says the bare token is never
    that command.
Log: CG01.

### Category 3, Canon manifest and docs (10)

1. `skill-index.json` `related` edges are incomplete or wrong: one 17-edge block copied into all 50 Part 39
   rows with four wrong Areas (:6939-6961, :9397-9419); edges on Area 1 only for Parts 9, 10, 13 to 15, 26, 27,
   28, 33; empty arrays for Part 38.
2. `skill-index.json` `line_count` stale for Parts 3, 5, 28, 33, 35, 36, 37, 38, 39, 44.
3. `dependency-graph.json` is sparse or wrong against the Parts' own tables: no edge for Parts 9 and 10 beyond
   the Part 1 edge; 3 to 4 edges for Parts 14 and 15; missing 23 to 22 and 24 to 31; two 38-on-28 edges (HARD
   :1004, SOFT :1389); wrong Area for CS%/TS% storage (:292, :320, :334, :733).
4. `skill-index.json` titles carry a "Narration Theme" prefix (:5315, :5527, :6468).
5. `skill-index.json:1316-1370` soul-system edges sit on Part 9's row (CM01-F03).
6. `domain-map.json:5`, :11 list Parts 1 and 34 as Tier 0; 39 graph edges cite Part 1 Areas; neither has a skill
   and the tier guardrail places neither.
7. `docs/index.html:267`, :269 "4 agents" (chapter-editor has no card).
8. `docs/index.html:278`, :280, :1481: "45" and "47" commands against 48; `/next-area` and `/clean-slate` have no
   card; "9 human-only" against 11; footer date 2026-10-05.
9. `docs/index.html:348`, :836, :896 describe the Area-first path; the commands default to `/create-chapter`.
10. One further manifest finding in the CM01 log (CM01-F04).
Logs: CM01, and the AL-9 sections of SK01 to SK19.

### Category 4, Commands (9)

1. `section-spec.md:613` and `part-spec.md:505` say `/next-phase` does not complete Section 8; Part 38 and three
   commands say it does (HC01-F01).
2. `start-story.md:129-138` plans Area 1 before the consultation and then runs `/next-area`, which plans again.
   This is the path `/start-story` takes today, because Chapter 1.1.1.001 is `by-area` (HC01-F02).
3. `start-story.md:116`, `next-chapter.md:119`, `next-part.md:150`, `next-section.md:221` say a skipped spec is
   "saved as DRAFT"; on the revise path it is AMENDED-PENDING-RECONFIRM (HC01-F03).
4. `create-chapter.md:40` has no stop when a named Chapter has no previous text on disk (HC01-F06).
5. `next-section.md:165-168` and `agents/area-scorer.md:213` scope an author-named model to one pass;
   `guardrail-plan-then-auto-execution.md:63-67` says it persists (HC01-F08; HA01-F05).
6. `rewind-to.md:50-51` has lost its Step 4 marker (HC02-F06).
7. `revise-chapter.md:111` and `create-chapter.md:312` say `/redraft-chapter` passes `--overwrite`;
   `redraft-chapter.md:37` says it does not (HC02-F07).
8. `revise-chapter.md:65-67` stages a copy of the written `.md`; `chapter_builder.py:165`, :386, :408 needs the
   date line first, so `measure` fails on a verbatim copy. Read from the code, not run (HA04-F02).
9. `run-canon-audit.md:34` names five instances; the lanes hold about 17.7 MB and needed 58 to be read in full.
Logs: HC01, HC02.

### Category 5, Agents and agent memory (15)

Agents:
1. `agents/outline-planner.md:6` and `area-maker.md:6` list no Edit tool though the bodies rely on it
   (`outline-planner.md:733`). It works today because `memory: project` adds Edit at run time (HA01-F11,
   downgraded from Major).
2. `agents/continuity-checker.md:499-507` runs the 16-J item (l) Section search only at a Chapter's last Area;
   Part 36 :761 says at each Area (verified).
3. `agents/outline-planner.md:743` scans Named Move names by Grep over `ledger-manuals/`; Part 42 Rule 42.10.9.3
   (:1012) says no agent searches the CSV text (verified).
4. `agents/area-maker.md:153` names a memory note that does not exist.
5. Stale "Part 34 territory" wording.
6. `agents/chapter-editor.md:175` "carry on without waiting".
Agent memory (HA02-F01 to F09):
7. `outline-planner/reference_gate2_sync_precedent.md:10` records Coverage refreshed at Gate 2 and the planner
   writing spec files; Part 38 Rule 1.2.2 and `outline-planner.md:312` say neither happens.
8. `area-maker/feedback_revision_retrofit_method.md:8` tells the maker to read the Gate 1 session log first.
9. `outline-planner/reference_proposal_drafting_tricks.md:14` gives moves a "natural order"; Part 45 has none.
10. `area-maker/feedback_chapter_mode_lessons.md:26` "Every named person who appears needs a level clause",
    superseded by Level-Once.
11. `area-scorer/MEMORY.md:1` describes a large live CDL-2 tracker; the tracker reads "No scored units yet."
12. `chapter-editor` Chapter 005 note:10 omits "relay" from the author-removed word list.
13. `area-scorer/reference_word_count_and_lookups.md:47` and five more notes name files that are gone.
14. `continuity-checker` Gate 2 note:12 makes stale claims about `reset_story.py`.
15. `outline-planner/reference_proposal_drafting_tricks.md:10` realm-base positions against its own note and
    Part 44.
Clean: all five `MEMORY.md` indexes match their folders both ways; model and effort match the guardrail in all
five agent files. Logs: HA01, HA02.

**Calibration check (CAL1):** 12 passages, 12 CAUGHT, 0 MISSED.
cal-cs1 CAUGHT · cal-cs2 CAUGHT · cal-cs3 CAUGHT · cal-cs4 CAUGHT · cal-cs5 CAUGHT · cal-cs6 CAUGHT ·
cal-cs7 CAUGHT · cal-cs8 CAUGHT · cal-vs1 CAUGHT · cal-vs2 CAUGHT (the one FAIL-grade, 16-G) · cal-vs3 CAUGHT ·
cal-vs4 CAUGHT.

### Category 6, Tools and settings (6)

1. `tools/reset_story.py:615-616`: the scope of Step 5b is stated three ways (the script, its docstring, Part 42
   Rule 42.10.10.4) (HA03-F03).
2. `tools/requirements.txt:2-4` "exactly these 5 scripts"; there are six (HA04-F01).
3. `tools/saga_image_creator.py:9`, :19, :27 usage comments name a Gate 2 executor and AskUserQuestion; neither
   applies (HA04-F03).
4. `settings.local.json:4` keeps an allow-rule for `extract_areas.py`, a script outside the six, in the scratch
   folder of an old checkout; the file is gone. No secret in the file (HA01-F14).
5. Three crash dumps: `story-memory/grep.exe.stackdump`, `story-memory/ledger-manuals/grep.exe.stackdump`,
   `story-memory/ledger-manuals/sh.exe.stackdump`.
6. `temp/starward-codex-canon-paths.patch` (621 KB, unapplied, holds copies of Part text) and
   `temp/reset-story-verification-y4uc2ihv/` (`before.json`, `script.log`); no command owns them.
Clean: the scripts are exactly the six; `manual_ledger_query.py` holds no write, move or delete call; every flag
a command passes exists; the scripts' numbers match canon; no hard-coded absolute path; no secret.
Logs: HA01, HA03, HA04.

### Category 7, Ledgers and specs (114)

Merged roots:
- Index `Last Updated` cells older than their files: location index 22 of 52 rows; faction, civilization,
  affiliation, kingdom-state and side indexes; spec registry rows 1.1.1.004 and 1.1.1.007.
- Character Section 11.5 says no Collective Behavior Code is registered, or names a "Skysworn code" and "Azure
  Guard code" that `azure-sky-military.md:790` says are not established; `azure-sky-kingdom-state.md:242-244`
  has the code Registered (doran-fell, edran-voss, bramwell-cog, bastion-crowe, maren-cole, ossian-kade, valia,
  varya).
- Owed Beats header reads "Not yet established in prose" in all eight hero files; Part 39 Area 41.1 gives
  `Shown in Area` and `OPEN`.
- Section 12 footers point at "PLANNED rows P1–P6" that the emptied log no longer holds (about 20 files).
- Section 12 holds a row 0 and PLANNED rows in 14 of 18 side files; Part 39 Rule 39.41.5.1 says the log is
  created empty. The author decides whether these are baseline. STRUCTURAL.
- Superseded-behaviors table replaced by a prose line (aalia, bastion-crowe, kellan-rothe).
- Scrub damage to text: `aalia.md:98` a ruling date lost; `bison.md:301` a stray lead bullet above two
  registered moves; `doran-fell.md:181`; `bramwell-cog.md:964-965`; `gale-kingdom-state.md:52`, :68, :433;
  `azure-sky-kingdom-state.md:81`, :116; `azure-sky-military.md:791`; named-items `_index.md:131`.
- Flags left open whose closing record was emptied or sits elsewhere: `valia.md:29`, :50, :68, :86, :130, :139;
  `yun-ashvale.md:399`; `tamsin-holt.md:164`; `chapter-004-spec.md:756`, :758, :841; `chapter-003-spec.md:713`.
- Dead pointers to `.claude/temp` drafts, digests and worksheets that no longer exist: `the-man.md:9`, :454;
  `chapter-007-spec.md:793`; `chapter-008-spec.md:649`; `chapter-003-spec.md:742`; `chapter-006-spec.md:925`;
  `part-1-spec.md:459`, :468, :505.
- Spec notes that state build-time or pre-scrub facts as current (`chapter-004-spec.md:698`, :846;
  `chapter-002-spec.md:655`; `chapter-007-spec.md:24`; `chapter-003-spec.md:8`; `part-2-spec.md:353`).
- "New named things" header filled while the Chapter is open (Chapter Specs 001 to 005).
- Inline provenance in spec bodies (`chapter-001-spec.md:37-39`, `chapter-002-spec.md:190`, at least 31 lines of
  `chapter-009-spec.md`).
- Stale bound-member counts ("five" and "three" against seven and four): brannic-ost, corin-vale, vaneth,
  aegon.
- Military files quote Part 22 Area 5.4 text the skill no longer carries (`azure-sky-military.md:63`,
  `gale-kingdom-military.md:345` and 13 more).
- `Code Status: Registered` with no date in five faction and civilization files.

Most useful single findings:
- `ledger-character-villain/osgar-brack.md:22` says Brackenhold has no ledger file; it has (LV01-F01).
- `the-veiled-party.md:9` and all six monster Kind files call Chapter Spec 1.1.1.006 "DRAFT v0.9"; it is
  CONFIRMED v1.0 (LV01-F02).
- `northern-accord-expeditionary-wing.md:65-66` calls Brannic Ost and Vaneth Tier B; their files and the index
  say Tier C (LF03-F01).
- `redhaft-vanguard.md:33` squad-leader levels contradict the same line and `chapter-003-spec.md:825` (LF01-F03).
- `azure-sky-military.md:804` patrol code says a Lieutenant leads; the file and spec say Captain (LF01-F04).
- `gale-kingdom-state.md:120` fixes a posting length four other files hold as OPEN-AREA (LF02-F06).
- `selene-marrow.md:207` says Tamsin Holt's realm stays unclassified; `tamsin-holt.md:211` records it
  (LS07-F01); `characters.csv:17` has the same realm OPEN-AUTHOR (LX01-F08).
- `kellan-rothe.md:403`, :406 against `nine-halls.md:92`, :100 on the Halls and the round (LS05-F10).
- `hercules.md:229` "Spear, Scythe, Halberd" against :282 and `characters.csv:6`; no skill holds Scythe
  (LH04-F05).
- `bison.md:582`, :328 and `hercules.md:479` "may retain divine weapons from Olympus" against the ruling at
  `bison.md:294` (LH03-F07).
- `varya.md:1004` drift map lacks two rows Part 37 names (LH02-F10).
- Side `_index.md:201-297`: 95 of 104 Tier D rows hold description text in the Current Condition cell
  (LS01-F08); :467-475 has no Lore registry row for Magnus Dalsen (LS01-F05).
- `ledger-character-side/wulfric-rask.md` is a five-line stub whose own text asks for its deletion (LS01-F10).
- `_rename-map/` (710 files) and `names.json` are defined in no canon text though notes and agent memory rely
  on them. STRUCTURAL. (LX01-F10)
- `ledger-worlds-kingdom-state/gale-kingdom.md:130` points at `gale-kingdom-military.md` §6.13; Section 6 ends
  at 6.11.14 (LW02-F05).
- Bare pointers `azure-sky-kingdom.md` and `gale-kingdom.md` fit two folders (27 places; LW02-F09).
- `part-2-spec.md:165` and :56; `part-1-spec.md:118`, :134, :150 against Rule 11.3.3 (LP01-F04, F05; LP02-F04).
- `chapter-009-spec.md:452` uses closing types, emotional states and Novel-element names outside the fixed
  lists (LP09-F06); :824 cites a beat Chapter Spec 008 does not hold (LP09-F04).
- `chapter-008-spec.md:380` cites two behavior codes that exist only in other heroes' files (LP04-F09).
Logs: LH01 to LH05, LS01 to LS08, LV01, LF01 to LF03, LW01, LW02, LX01, LP01 to LP09.

## Info (not scored)

- I-1 The scorecard saturates: with a floor of 0 and no allowance for size, any category with 34 Minor findings
  scores 0. STRUCTURAL if the author wants the scale changed.
- I-2 `/start-story` can run from the present state. It takes the `/next-area` path for Chapter 001, because
  `chapter-001-spec.md:37` alone reads `by-area` (HC01).
- I-3 The calibration set tests grounding a named sin, not finding one: every header names the sin, check and
  dimension; six passages repeat the rule's own exemplar; only one passage can FAIL; no blocking check is
  covered and there is no clean control passage (CAL1).
- I-4 `azure-sky-kingdom-state.md:173-190` (§7.9) reads as the account of an undated scene with quoted speech
  that no spec plans; the author deferred the question on 2026-10-17 (LF01, LS02).
- I-5 `reset_story.py --ledgers-only` alone still deletes specs and agent memory; every command passes the keep
  flags. The dry run does not show the folder prune (HA03).
- I-6 The validate tool does not implement C-22 or the C-10 default comparison, and reports misfiled
  cultivation kit rows as "not yet generated".
- I-7 The Tier D registry holds 104 rows, past the "about 100" split signal of Part 19 Rule 19.1.2.7.
- I-8 Several instances disclosed a Grep over `story-memory/` that listed session-log file names; none read a
  log's content. One Grep tool caveat: a brace glob with a sub-path silently matches nothing (CM01, LS04).
- I-9 Clean results worth recording: no forbidden realm vocabulary outside a prohibition list anywhere; every
  ledger index agrees with its entity files both ways; the calendar ledger, the Part 41 arithmetic and every
  distance and travel time recomputed clean; all Events Logs, Section 10 and Section 13 are at story start;
  the spec registry's 13 rows agree with the 13 specs; every Area status reads PLANNED; no trace of the
  abandoned Part 2 Chapter 001 run in the spec or on disk.

## Files not audited, and files not read in full

Not audited, by `guardrail-canon-scorecard.md`:
- `tools/__pycache__/` (4 files)
- `scheduled_tasks.lock`
- `story-memory/session-log/` (its README, and now this run's logs; the README line "The folder is currently
  empty" no longer holds)
- `story-memory/calibration/` (README and 12 passages; run only by the calibration check)

Not read in full:
- `story-memory/ledger-manuals/`: checked by the validate tool (1,848 CSV files) and 17 named files, not file by
  file. Read by neither: `_rename-map/` (401 CSV), `cultivation/_rename-map/` (309 CSV), `names.json`; three
  rename-map files were sampled. Checked by the tool's structural checks only: `kingdoms/azorion.csv`,
  `kingdoms/gale.csv`, `cultivation/kingdoms/*`, and the text of about 2,500 stock CSV files.
- `temp/starward-codex-canon-paths.patch`, `temp/reset-story-verification-y4uc2ihv/script.log` and `before.json`,
  `temp/prose-facts.md`, `temp/prose-facts-decisions.md`: identified from their first lines.
- Written story: none exists, so FCIA had nothing to read.
