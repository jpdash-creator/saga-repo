# /run-canon-audit 2026-12-13 (second run), instance CG01 log

- Instance: CG01 (guardrails instance, protocol section B)
- Lane: CCIA
- Category: 2 (Guardrails)
- Date: 2026-12-13
- Mode: read-only. The only file written is this log.
- File group (29 files under `E:\Code\saga-repo\.claude\guardrails\`): `_index.md`; audit/ 6 (alca, audit-gate-law, canon-scorecard, ccia, fcia, forced-read-discipline); authority/ 5 (authority-tier-system, consolidated-skill-reading, domain-ownership, locked-vs-negotiable-canon, prohibited-creative-acts); commands/ 3 (command-law, deprecated-commands, plan-then-auto-execution); ledger/ 4 (ledger-schema-law, ledger-update-law, session-log-not-canon, story-spec-law); quality/ 9 (battle-plausibility, behavioral-authenticity, content-density-law, entity-naming-law, level-once, plain-language, situational-combat-selection, threshold-consultation, tier0-narrative-quality); tools/ 1 (authorized-scripts-only).
- Glob confirms 29 files on disk.

## Reads and findings (appended as each file or batch is finished)

READ IN FULL: guardrails/_index.md (138 lines)
READ IN FULL: guardrails/audit/guardrail-canon-scorecard.md (86 lines)
READ IN FULL: guardrails/audit/guardrail-ccia.md (39 lines)
READ IN FULL: guardrails/authority/guardrail-prohibited-creative-acts.md (46 lines)
READ IN FULL: guardrails/audit/guardrail-alca.md (66 lines)
READ IN FULL: guardrails/audit/guardrail-fcia.md (44 lines)
READ IN FULL: guardrails/audit/guardrail-forced-read-discipline.md (58 lines)
READ IN FULL: guardrails/audit/guardrail-audit-gate-law.md (402 lines)
READ IN FULL: guardrails/authority/guardrail-authority-tier-system.md (78 lines)
READ IN FULL: guardrails/authority/guardrail-consolidated-skill-reading.md (84 lines)
READ IN FULL: guardrails/authority/guardrail-domain-ownership.md (32 lines)
READ IN FULL: guardrails/authority/guardrail-locked-vs-negotiable-canon.md (42 lines)
READ IN FULL: guardrails/commands/guardrail-command-law.md (194 lines)
READ IN FULL: guardrails/commands/guardrail-deprecated-commands.md (59 lines)
READ IN FULL: guardrails/commands/guardrail-plan-then-auto-execution.md (141 lines)
READ IN FULL: guardrails/ledger/guardrail-ledger-schema-law.md (161 lines)
READ IN FULL: guardrails/ledger/guardrail-ledger-update-law.md (170 lines)
READ IN FULL: guardrails/ledger/guardrail-session-log-not-canon.md (46 lines)
READ IN FULL: guardrails/ledger/guardrail-story-spec-law.md (70 lines)
READ IN FULL: guardrails/tools/guardrail-authorized-scripts-only.md (82 lines)
READ IN FULL: guardrails/quality/guardrail-battle-plausibility.md (48 lines)
READ IN FULL: guardrails/quality/guardrail-behavioral-authenticity.md (174 lines)
READ IN FULL: guardrails/quality/guardrail-content-density-law.md (59 lines)
READ IN FULL: guardrails/quality/guardrail-entity-naming-law.md (184 lines)
READ IN FULL: guardrails/quality/guardrail-level-once.md (28 lines)
READ IN FULL: guardrails/quality/guardrail-plain-language.md (395 lines)
READ IN FULL: guardrails/quality/guardrail-situational-combat-selection.md (51 lines)
READ IN FULL: guardrails/quality/guardrail-threshold-consultation.md (65 lines)
READ IN FULL: guardrails/quality/guardrail-tier0-narrative-quality.md (101 lines)

29 of 29 files read in full. Verification of cross-references and counts follows.

## Verification done

- Counts on disk: 29 guardrail files = 28 `_index.md` rows plus the index, both ways; 44 skill folders = the 43-Part table plus the reference skill; 22 ledger folders; 48 commands = 19 orchestrator + 19 read-only + 9 human-only + chapter-builder; 11 `disable-model-invocation: true` files match the command-law list; 6 scripts; 5 agents (model and effort pinned as stated, no Bash). C-5, C-11, C-12 carried by no command file. 24 Gate 1 checks; 12 dimensions of #16; 11 elements of #20; 22-1 to 22-11 plus 22-D.
- AL-6: the forbidden realm names occur only in the prohibition list (`guardrail-prohibited-creative-acts.md` lines 32 to 34).
- Cross-references: the cited Rules, Areas and Thresholds of Parts 2, 3, 27, 28, 29, 30, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45 and the other Parts were checked by Grep or targeted Read against the skills (a broad sample of the distinct numbers, not every occurrence); script subcommands and flags checked by Grep. Defects found are below. No guardrail-to-guardrail conflict that stops work was found.

## Findings (category 2)

**CG01-F01** · Minor · cat 2 · `guardrails/quality/guardrail-battle-plausibility.md:20` (also `_index.md:84`)
Evidence: "A fighter with qi who strives or breaks their limit fights above their level for a burst, when the gap is not too big."
Wrong: the guardrail states the hard rule with no realm limit; its source, Part 3 Rule 7.5.2 (`cultivation-power-and-lifespan-law` line 1388), bars Core and above ("Core and above are out"). A Core or Divine fighter has qi and would pass the guardrail wording. Kept Minor because the guardrail says Part 3 rules where they differ (line 23 and 48). STRUCTURAL: yes

**CG01-F02** · Minor · cat 2 · `guardrails/quality/guardrail-entity-naming-law.md:35`
Evidence: "**Every other entity is MINOR** and is AI-named autonomously (Part 28 Rule 20.4 lists them, Tier B, C and D side characters among them)"
Wrong: the source leaves one case open, "the placement of a Tier A side character is open for the author's ruling" (`narration-novel-creative-flexibility-law` line 1566, Rule 20.4). "Every other entity" settles it as MINOR. STRUCTURAL: yes

**CG01-F03** · Minor · cat 2 · `guardrails/tools/guardrail-authorized-scripts-only.md:35`
Evidence: "used only by `/chapter-builder` after the author has confirmed the staged text."
Wrong: the same item (lines 27 and 28) and line 64 say `/create-chapter` and `/revise-chapter` call the script with `--mode whole`. The condensed-mode sentence was left unamended after the 2026-10-07 insertion, and the script name sits after the parenthesis. STRUCTURAL: yes

**CG01-F04** · Minor · cat 2 · `guardrails/audit/guardrail-audit-gate-law.md:23` (also line 142)
Evidence: "**Gate 1 — Post-Draft Audit** (Area 9): a 24-check mandatory sequence"
Wrong: "(Area 9)" and "(Area 10)" name no Part and resolve to nothing; the guardrail has no skill file, and Part 2 Areas 9 and 10 are Scope Visibility and Chapter Export. STRUCTURAL: yes

**CG01-F05** · Minor · cat 2 · `guardrails/ledger/guardrail-story-spec-law.md:53`
Evidence: "Establishment happens only at a Gate 1 delivery that is confirmed and written or a Gate 2 write (Rule 18.4.4; Area 20.3 for in-world names)."
Wrong: bare citation in a Part 38 guardrail; Part 38 has no Rule 18.4.4 or Area 20.3. Both are Part 28. `guardrail-consolidated-skill-reading.md:61` requires every rule citation to name its Part. STRUCTURAL: yes

**CG01-F06** · Info · cat 2 · `guardrails/commands/guardrail-deprecated-commands.md:37`
Evidence: "The Canon v10.0 commands are exactly those in the table of `.claude/guardrails/commands/guardrail-command-law.md`"
Note: the list includes seven commands that are not in that table (they have no code and are named in the note at command-law line 176). The set itself is correct (48 of 48). STRUCTURAL: no

**CG01-F07** · Info · cat 2 · `guardrails/audit/guardrail-forced-read-discipline.md:22`
Evidence: "are read in full (about 2,800 lines together; the figure changes when the manifest is rebuilt"
Note: the three files are 2,984 lines today. The text says the read is in full whatever the size, so nothing is steered. STRUCTURAL: no

## For another instance

- SK (Part 29): `narration-dialogue-and-social-interaction-law` Rule 29.2.1.7b (line 106) says an Area that is roundabout "FAILs this item", with no count and no pointer to Check #22 element 22-D; `guardrail-plain-language.md:268` makes one or two instances a finding and FAILs only at three or more in one Area block. Source-skill against guardrail; the fault appears to sit in the skill (category 1).
- HA (agents): `agents/continuity-checker.md`, "Section close — POV report", lists the Rule 3.7.2 lists without the Tier C and Tier B promotion-candidate list (Part 38 line 583).

## Counts

Critical 0, Major 0, Minor 5, Info 2. Files read in full: 29 of 29. NOT READ: none.
