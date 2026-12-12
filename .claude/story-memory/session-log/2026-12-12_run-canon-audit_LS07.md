# /run-canon-audit LS07 log

- Instance: LS07
- Run: /run-canon-audit of 2026-12-12 (read-only audit instance; this log is the only file written)
- Lane: ALCA Mode B, ledger-facing (protocol section D)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Template: 2.1 Side Character (`skills/ledger-schema-law/SKILL.md` lines 114-383); Part 39 Area 41 (`skills/character-behavioral-synthesis-law/SKILL.md` lines 5801-6028)
- Index owner: LS01 owns `ledger-character-side/_index.md`; LS07 Grepped and read its rows for the two characters only.

## File group

1. `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\selene-marrow.md`
2. `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\tamsin-holt.md`

## Reads done

- Protocol `.claude/temp/run-canon-audit-protocol.md` (257 lines), `guardrails/_index.md`, `guardrails/audit/guardrail-canon-scorecard.md`,
  `guardrails/audit/guardrail-alca.md`, `guardrails/ledger/guardrail-ledger-schema-law.md`, `guardrails/ledger/guardrail-ledger-update-law.md`,
  `guardrails/authority/guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`: all in full.
- Template 2.1 (Part 37 lines 114-383) and Part 39 Area 41 (lines 5801-6028): in full.
- Both files of the group: in full, in chunks (see READ IN FULL lines below).
- Index rows: `_index.md` lines 44 to 53, 324 to 349, 384 to 391, 453 to 466 (the roster table rows 48 and 49, the Pending author confirmations table
  rows 347 and 348, the Part 39 status rows 389 and 390, the Lore rows 464 and 465).

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\selene-marrow.md (940 lines)
READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\tamsin-holt.md (945 lines)

NOT READ: none.

## Result in one line

Critical 0, Major 0, Minor 10, Info 4. Both files are structurally sound and story-start clean: no forbidden realm vocabulary, no record of written prose,
Section 10 empty to its header, Section 13 `none recorded at story start` in every field, 291 of 291 dimension lines, 13 Signatures, 2 immutables, 6 drift rows.

## Findings

### Minor

**LS07-F01** | Minor | cat 7 | selene-marrow.md:207 | STRUCTURAL: no
Quote: "namely `doran-fell.md` and `tamsin-holt.md`, which stay unclassified and must not be back-filled."
Wrong: the line says tamsin-holt.md received no author-supplied classification. tamsin-holt.md:211 records "**Senior Level 4 High** - supplied by the author on
2026-10-17", and index rows 48 and 464 say the same. The two files give opposite statements of one fact (AL-5). Taken as Minor, not Major: the owner file and the
index both state the true value and a drafter reads the owner file for Tamsin.

**LS07-F02** | Minor | cat 7 | tamsin-holt.md:202 | STRUCTURAL: no
Quote: "contractions are now lawful in dialogue and stay barred in narration" (inside `[Canon Amendment 2026-10-08: ...]`).
Wrong: reversed by the Canon Amendment of 2026-10-16 (`guardrails/_index.md:118`: "contractions are barred in both dialogue and narration"; `guardrail-plain-language.md:70`
and `:102`). The same bullet first says Rules 29.2.1.1b and 29.2.1.1c are "absolute and binding", so the bullet contradicts itself too. Minor, not Major: Gate 1 Check #4
blocks a contraction and the bullet opens with the correct rule.
Also at (side folder, one hit each, per-folder Grep): corin-vale.md, doran-fell.md, edran-voss.md, isolde-farrow.md, kellan-rothe.md, maren-cole.md, ossian-kade.md,
vaneth.md, yun-ashvale.md. The hero folder was not checked for this exact phrase.

**LS07-F03** | Minor | cat 7 | tamsin-holt.md:164 | STRUCTURAL: no
Quote: "Whether to mark her **explicitly not epigrammatic** by ruling, so the zero stops resting on a default that a later pass could lift."
Wrong: stated as a ruling still wanted at Check #21, while lines 52 and 155 to 156 record that the author already ruled it (`[ASKED]`, "A RULED ZERO IS NOT A LIFTABLE ONE").
A stale open question that would make Check #21 ask the author again.

**LS07-F04** | Minor | cat 7 | selene-marrow.md:333 (list ends at :337) | STRUCTURAL: no
Quote: "THE THREE ERRORS MOST LIKELY WHEN DRAFTING HER." over a list numbered 1, 2, 3 and 4 (item 4 at line 337, "USING "CRAFT WITNESS" OUTSIDE ITS OCCASION").
Wrong: stale count in the heading. tamsin-holt.md:345 has three items under its "THREE ERRORS" heading, so the drift is Selene's alone.

**LS07-F05** | Minor | cat 7 | selene-marrow.md:816 | STRUCTURAL: no
Quote: "none recorded" (the whole body of 11.3a, under the template footer "Opened with the registration").
Wrong: Part 39 Rule 39.41.5.2 opens the block with one OPEN line per beat the registered codes owe. Selene's file carries the codes that owe them
(`B39-L08-UNSEEN-05`, line 505 "Rule 39.12.1.2 obligation carried: shown at least once"; `B39-L13-MASK-99`; `B39-L18-WEIGHT-05`; `B39-L36-COST-99`, line 806 "Paid on the
page at: not yet"), yet lists none. tamsin-holt.md:814 to 819 holds the conforming four-line OPEN table. The Section-close Owed Beats line is information only, so Minor.

**LS07-F06** | Minor | cat 7 | selene-marrow.md:853 to 857 | STRUCTURAL: no
Quote: "**Binding:** `L19-CONFORM-04` and `L19-SEAM-07` bind against the registered code" (line 854).
Wrong: 11.5 has no labelled `Conformance (L19-CONFORM)` or `Deviation seam (L19-SEAM)` field; Part 37 Area 2.1 (SKILL.md line 312) requires both beside Rank modulation.
The content is present under "Binding", so this is form drift only. tamsin-holt.md:853 to 855 carries the labelled fields.

**LS07-F07** | Minor | cat 7 | selene-marrow.md:874 | STRUCTURAL: no
Quote: "the Collective Behavior Code block's arrival (11.5 reconciliation)".
Wrong: listed among future unmapped triggers that will fire Check #21 D-2, but 11.5 (line 853) says the code "is registered" and she is a bound member, and the kingdom
file confirms it (azure-sky-kingdom-state.md:240 and :244). A leftover from the state before the code was registered.

**LS07-F08** | Minor | cat 7 | selene-marrow.md:16 | STRUCTURAL: no
Quote: "Sibling precedent in this folder: the Ashvale/Ashworth distinctiveness guard."
Wrong: pointer to a guard that does not exist. Grep of `ledger-character-side/*.md` finds "Ashworth" only at this line; yun-ashvale.md and `_index.md` hold none.

**LS07-F09** | Minor | cat 7 | tamsin-holt.md:918 | STRUCTURAL: no
Quote: "(see the WITHDRAWN notices at §1, §4, §7 and §9)".
Wrong: pointer to notes that are not in the file. "WITHDRAWN" occurs only at lines 97 (a verb), 185 (a ghost-rule sentence in Section 1) and 918; Sections 4, 7 and 9 hold
no such notice (read in full). Scrub damage or a stale reference.

**LS07-F10** | Minor | cat 7 | `ledger-character-side/_index.md`:347 and :348 (index owned by LS01) | STRUCTURAL: no
Quote: "selene-marrow.md, Sections 4 and 11" and "tamsin-holt.md, Sections 4 and 7".
Wrong: the pointers do not land. The deferred or flagged items are Selene's derived items 1, 5, 7, 9 and the homonym-guard extension (selene-marrow.md Section 1,
lines 46 to 50 and 129 to 147, plus Section 11), and Tamsin's anchor wording tension and derived items 2, 3, 4, 8 (tamsin-holt.md Section 1, lines 44 to 45 and 166 to 177).
Section 4 is the empty Ideology Profile in both files ("Not yet established" and OPEN-AREA). Tamsin's "Section 7" half is correct (the address block).

### Info

**LS07-F11** | Info | cat 7 | both files | STRUCTURAL: no
Template lag, lawful under `guardrail-ledger-schema-law.md` "A field the template gains" (added when the entity is next touched at Gate 2): neither file has
`## Section 14 - Evolution Entries` (13 other character files carry it: all 8 heroes and corin-vale, gunnar-stavik, kellan-rothe, magnus-dalsen, max-pryce); neither has the
Section 1 footer `*[B - except the Voice Register ... B/L]*` (only gunnar-stavik, magnus-dalsen and max-pryce carry it); the Section 2 and Section 7 footers use the older
shorter wording. No harm until an evolution entry is written.

**LS07-F12** | Info | cat 7 | tamsin-holt.md:6, :326, :7 and selene-marrow.md:6 | STRUCTURAL: no
Provenance leftovers that steer nothing: tamsin-holt.md:6 `**Also On-Page:**` is a hero-header field (Part 37 Area 2.3, SKILL.md line 417), not an Area 2.1 side field (also
in edran-voss, kellan-rothe, max-pryce, yun-ashvale); tamsin-holt.md:326 "registered earlier the same day" has no anchor date; both file headers say `Last Updated: 2026-12-11`
(all 18 side files do) while index rows 48 and 49 say 2026-10-23 and 2026-09-29 (the header date is the scrub date, the row date is the last substantive update).

**LS07-F13** | Info | cat 7 | selene-marrow.md:899 to 907 and tamsin-holt.md:899 to 907 | STRUCTURAL: no
Section 12 holds a row 0 ("Registration baseline established; no drift executed") and six PLANNED rows P1 to P6. The six agree with the 11.6 map, state `PLANNED`, and
move no dimension, so they are read as lawful registration baseline (protocol section D). For the author's decision only: Part 39 Rule 39.41.5.1 says Section 12 "is created
empty at registration" and Rule 39.41.6.2 empties the log to its header. Not scored.

**LS07-F14** | Info | cat 7 | tamsin-holt.md:775 to 787 | STRUCTURAL: no
11.2 Origin cells name `L34-CLASS`, `L34-STATUS`, `L34-KNOWN`, `L34-END` in words without catalog codes; selene-marrow.md:777 to 789 carries `L34-CLASS-04` and so on. Part 37
Area 2.1 has one Origin column, so both are lawful; Part 39 Area 41.1 expects a code per L34 field.

## FOR ANOTHER INSTANCE

- Skill instances (ledger-schema-law, character-behavioral-synthesis-law): Part 37 Area 2.1 11.2 table has five columns (`# | Code | Behavior | Origin (L34) | Immutable?`,
  SKILL.md lines 292 to 293) while Part 39 Area 41.1 (lines 5858 to 5862) shows nine and says "Part 37 Area 2.1 carries the same columns". Part 37 11.3 has one
  "Contradiction Pair 1 / 2" line against Part 39's two lines (5870 to 5871). The ledger files follow Part 37.
- LS instances for the other side files: the same stale `contractions are now lawful` note (list under F02), the `Also On-Page` header field (F12), the "Sections 4 and 7"
  index pointer pattern for other rows (for LS01).

## Checks that passed (so the record shows what was tested)

- AL-6: forbidden realm vocabulary, 10 terms, Grep of both files: 0 hits.
- Clean-slate residue Grep (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`):
  every hit is a rule citation, the template footer of 11.3a ("written at Gate 2 by the Post-Write Ledger Update"), the field label "Paid on the page at:", or a drafting
  rule ("must nevertheless land on the page"). No record of written prose; nothing established, shown or audited.
- AL-4 structure: Sections 1 to 13 in order in both files; Section 1 nine fields; Section 2 ten fields; Section 3 with the REQUIRED Innate Moves subsection and Manual Kit;
  Sections 4 to 9 fields; Section 10 empty to its header; Section 11 blocks 11.1 to 11.7 including 11.3a and 11.4a; Section 12 header, Drift Count, Immutable Core, log,
  superseded table (Tamsin also the empty Deferred table; Selene has none, lawful until the first deferral); Section 13 all fields at story start with the wounds table header.
- Counts: 291 of 291 dimension lines in each file (Grep count). Tamsin's own tally line 768 (5 ASKED, 230 DERIVED, 56 N-A) matches the Grep counts exactly. Signatures: Selene 13 rows
  across 13 Layers; Tamsin 13 rows across 10 Layers (L09 x2, L13 x3): each equals the header, the 11.1 [SIGNATURE] tags and the index. Immutables 2 each. Drift rows 6 each.
- AL-5 index rows (48, 49, 389, 390, 464, 465): name, tier A, first appearance "Not yet established", file name, status text, narrative function, realm (Ruler Level 1 Low;
  Senior Level 4 High), signature, immutable and drift counts, the Selene 11.5 binding: all agree with the files. Disagreements only in F10 and F12.
- Pointers verified to exist: azure-sky-kingdom-state.md sections 7.2, 7.3, 7.9, 7.10, 7.11, A16.3.2, A16.4a, A16.7, A16.8, the code block ("five author-locked elements", "TWELFTH MEMBER",
  Selene listed as bound); signet-court.md section 5.1 (names Tamsin Holt); varys.md and valia.md section 7 palette; bramwell-cog.md (Selene cited); `ledger-manuals/eligibility-rules.md`;
  `characters.csv` rows TAH and SLM (no kit rows, matching "Manual Kit: none"); index `Pending author confirmations` table (Tamsin line 875 pointer); Part 29 rule ids
  P29-13.7.3, 13.8.2 to 13.8.4, U-3, U-4 (8 hits in `narration-dialogue-and-social-interaction-law`); Part 39 "L35 is retired".
- AL-8 and Part 3 facts: Ruler base 30 (Part 3 SKILL.md line 180); Grade 4 Silver Peak for the Ruler realm (line 789); Senior, Warrior, Champion, Ruler, Monarch order; Mortal Tier 1
  stage order with Marrow seventh counting Unawakened; Stratum 2 mapping; technology Tier 3 and Firmament Lock Tier 6 are in the owner file
  `ledger-worlds-kingdom-state/azure-sky-kingdom.md` lines 33 and 35 (the cited kingdom-state section points there; not reported).

## Method notes and protocol disclosures

- Grep globs of the form `ledger-*/*.md` returned nothing in this environment, so folder-wide questions were re-asked per folder with `*.md`. An early "Section 14 absent from
  every character ledger" reading came from such a Grep and is withdrawn; the correct figures are in F11.
- One Grep (a count over `story-memory/` with no glob, run to count three phrases) also listed `story-memory/session-log/` file names. Only names and counts were returned; no
  session-log file was read and nothing from it was used.
- Read-only: no audited file was edited. The only file written is this log.
