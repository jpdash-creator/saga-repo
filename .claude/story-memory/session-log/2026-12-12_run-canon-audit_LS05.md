# /run-canon-audit 2026-12-12: instance LS05 log

- Instance: LS05
- Lane: ALCA Mode B, ledger-facing (protocol section D)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group (each to be read in full), under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`:
  - `isolde-farrow.md`
  - `kellan-rothe.md` (1,147 lines, 265 KB)
- Template: 2.1 Side Character (`skills/ledger-schema-law/SKILL.md` lines 114-383). `_index.md` of the folder is owned by LS01 (Grep only).
- Mode: read-only. This is the only file written.

## Reads made before the files (set per protocol rule 2 and section D)

Read in full: `run-canon-audit-protocol.md`; `guardrails/_index.md`; `guardrails/audit/guardrail-canon-scorecard.md`;
`guardrails/audit/guardrail-alca.md`; `guardrails/ledger/guardrail-ledger-schema-law.md`;
`guardrails/ledger/guardrail-ledger-update-law.md`; `guardrails/authority/guardrail-prohibited-creative-acts.md`;
`commands/clean-slate.md`. Targeted: `skills/ledger-schema-law/SKILL.md` lines 114-383 (template 2.1);
`skills/character-behavioral-synthesis-law/SKILL.md` lines 5801-6028 (Part 39 Area 41); targeted passages of
the kingdom ledgers, Part 3, Part 29, Part 31 and the manual CSVs to verify cross-references (named per finding).
Not read (protocol rule 8): `session-log/`, `calibration/`, any `_archive`.

## File 1 of 2: `ledger-character-side/isolde-farrow.md` (932 lines, all CRLF)

Method: read lines 1-932 in chunks; Grep sweeps for the clean-slate residue terms, the forbidden realm
vocabulary and cross-references; every pointer checked on disk.

Clean-slate residue sweep (protocol section D list): hits at lines 23, 59, 73, 93, 113, 790 (`the page`: drafting
craft instructions and the schema field "paid on the page at", lawful); 45 (`WRITTEN` inside `UNWRITTEN`, lawful);
159, 862 (`Gate 1 Check #21`, rule reference, lawful); 798 (`Gate 2` inside the 11.3a schema note quoting Part 39
Rule 39.41.5.2, lawful); 807 (`Chapter Spec 1.1.1.003`, a plan reference to a spec, lawful). No `(Ref: 1.`, no
`Last Sync`, no `as-built`, no `rollback`, no `COMPLETED`, no `DRAFTED`, no `Area block`.
Forbidden realm vocabulary (AL-6): no hit in the file (case-insensitive Grep of all ten terms).
Section 10 Canon Events Log: header only (lawful). Section 13: every field `none recorded at story start` (lawful).
Section 11 tallies re-counted by hand: 291 dimension lines by Layer agree with the stated Layer sums; `[ASKED]` 7,
`[N-A]` 41, `[AUTHOR-PENDING]` 0 agree; 13 Signatures across 13 Layers agree.
Cross-references verified on disk: `ossian-kade.md`, `edran-voss.md`, `bastion-crowe.md`, `varys.md`, `valia.md`,
`azure-sky-kingdom-state.md` (§7.3, §7.4, §7.10, the Relational Address System block, A16.3.2, A16.4a, A16.8 open
items 3, 6, 7, 8, 13, 14), `azure-sky-military.md` (MA.7, MA.10); `character-kits.csv` rows ISF
(`MAN-BAS-PIK-005`, `MAN-INT-PIK-004`) and `characters.csv` row ISF (Tier A, Ruler L1 Mid) agree with Sections 2
and 3; Part 3 (Ruler Level 1 Low = 30, Heavenly Scale Grade 4 Silver Peak, Mortal Tier 2 order) and Part 31 Area
21.4 (CS% 20-40, TS% 15-35) agree with Section 2; `signet-court.md` exists; Chapter Spec `chapter-003-spec.md`
exists and plans Isolde at the yard door.
Registry row (`_index.md` line 47): tier, name, file pointer, First Area, status text agree with the file; the
function column and the Last Updated date do not (F03, F09).

## Findings

### LS05-F01 | Major | category 7 | STRUCTURAL: no
- File: `story-memory/ledger-character-side/isolde-farrow.md` line 177 (Section 1, Voice Register, Rules 29.2.1.1b and 29.2.1.1c bullet).
- Quote: "contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended) and stay barred in narration"
- What is wrong: a Canon Amendment 2026-10-08 note that the author reversed on 2026-10-16. Part 29 Rule 29.2.1.1c now reads "Contractions: Barred in Narration AND in Dialogue, Mandatory (Canon Amendment 2026-10-16, reversing the Canon Amendment of 2026-10-08)" (`skills/narration-dialogue-and-social-interaction-law/SKILL.md` line 75), and the same note says a later agent's line "may use contractions". The ledger note steers a drafting agent to a breach, and it contradicts the sentence just before it in the same bullet ("contractions are categorically prohibited, and neither prohibition admits any exception from this field").
- Also at (confirmed on reading it in full): `kellan-rothe.md:128`, same sentence, same contradiction with "contractions are categorically prohibited, and no element above is ever to be rendered with either" just before it. Not my group, one line for another instance: the same sentence is at `ledger-character-hero/aalia.md:107`, `aegon.md:144`, `aeries.md:126`, `bison.md:211`, `hercules.md:189`, `valia.md:153`, `varys.md:111` and `ledger-character-side/corin-vale.md:189`, `doran-fell.md:178`, `edran-voss.md:183`, `maren-cole.md:213`, `ossian-kade.md:151`, `tamsin-holt.md:202`, `vaneth.md:207`, `yun-ashvale.md:154` (Grep of `contractions are now lawful`).

### LS05-F02 | Minor | category 7 | STRUCTURAL: no
- File: `ledger-character-side/isolde-farrow.md` lines 319, 320, 327 (Section 7, Relational Address Standards).
- Quote: "A16.4's Marshal-Lieutenant row leaves BOTH address cells reading AUTHORED ELSEWHERE and routes them to A16.5" (line 327).
- What is wrong: the kingdom ledger no longer says that. `ledger-people-society-faction/azure-sky-kingdom-state.md` line 562 now reads: "`[ASKED]` (author ruling): the court form is the same words as the service form (`azure-sky-military.md` MA.7, MA.10)" and `azure-sky-military.md` line 692 (MA.10) gives "Marshal-Lieutenant [surname]" for anyone addressing a Marshal-Lieutenant. Isolde's file still carries the crown-court form as `[DERIVED]` "this block's ONE departure from A16.4's own cells" (line 319), the service forms as `[AUTHOR-PENDING]` "AUTHORED ELSEWHERE" (lines 293, 300, 320, 324), a sentence that rank and service forms "do not exist yet in any file" (line 335, which line 300 of the same file contradicts by naming the Military Address Register MA.1 to MA.14), and a "REPORTED, NOT RESOLVED" conflict (line 327). Two ledger files give different status for one fact; the words themselves agree ("Marshal-Lieutenant" / "Marshal-Lieutenant Farrow"). Severity Minor, not Major: the word is the same in both and the file points the reader at the governing kingdom block. `_index.md:341` records the 2026-10-17 deferral that the kingdom ruling appears to have overtaken; the author should say whether the deferral is closed.

### LS05-F03 | Minor | category 7 | STRUCTURAL: no
- File: `ledger-character-side/_index.md` lines 47 and 463 against `isolde-farrow.md` line 388 (AL-5, row against file).
- Quote (row): "receiver of road/dispatch traffic reaching the Signet Court; single-fold reading discipline". Quote (file): "Ghost rule: no folding or paper-closure behavior, no doctrine about guessing or not guessing, no standing-to-read habit".
- What is wrong: the registry row and its note at line 463 ("plausibly design canon ... flagged for author confirmation") carry a "single-fold reading discipline" that the entity file's Section 11 header lists as a withdrawn slot that "stays empty, not shadowed". The file does not contain the phrase "single-fold" anywhere. Surfaced, not resolved: the author decides which side stands. Minor, not Major: the row itself marks the claim unconfirmed, and a Tier A pre-write check reads the file in full. The index is LS01's; the disagreement is reported here because it is a row-against-file check for my file.

### LS05-F04 | Minor | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` line 195 (Section 2, Technology Tier).
- Quote: "recorded for Azure Sky Kingdom as Tier 3–4 with a Firmament-Lock maximum of Tier 6"
- What is wrong: the single owner of the figure, `ledger-worlds-kingdom-state/azure-sky-kingdom.md` line 35, reads "Tier 3 active (no domain is above Level 3 ...; any Tier 4 peak domain would be added by author ruling". The faction ledger section the file cites (`azure-sky-kingdom-state.md` line 43) says "As recorded in `ledger-worlds-kingdom-state/azure-sky-kingdom.md` Section 2" and holds no "Tier 3-4". The Technology Tier cell is `Not yet established`, so no value is wrong, but the stated ceiling reads one tier above the owner's.
- Also at (milder): `kellan-rothe.md:152`, "recorded for Azure Sky Kingdom as Tier 3 active (any Tier 4 peak domains are named in the Phase 1 technology profile)": the owner says no domain is above Level 3 and a Tier 4 peak domain "would be added by author ruling", so the clause reads as if Tier 4 domains might already be listed.

### LS05-F05 | Minor | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` lines 889-895 (Section 12 log).
- Quote: "| P1 | — (PLANNED) | First kill — provisional-historical: best-supported reading registered".
- What is wrong: Part 39 Rule 39.41.5.1 says Section 12 "is created empty at registration", and Rule 39.41.6.2 and `/clean-slate` empty the log "to its headers". The table holds a registration row 0 and six PLANNED rows P1-P6 that copy the six rows of the 11.6 Drift Map (lines 855-860). They are plan rows, not executed drift, and the Drift Count reads 0, so nothing is false; but the Section 12 log is not empty and the rows are a second copy of the map. Author decides whether they stay as lawful baseline.
- Also at: `kellan-rothe.md:1084-1090` (row 0 and P1-P6, same pattern) and `kellan-rothe.md:1091-1093` (three EXECUTED entries 1-3, authority "Explicit author direction", dated 2026-08-24, 2026-08-24 and 2026-10-17, area "— (no Area; author direction)"). Entries 1-3 cite no written prose and record author rulings and re-pointings, so they are kept as rulings under the clean-slate Keep rules; `_index.md:77` and `kellan-rothe.md:466, 1025` point at "§12 entry 3", so emptying them would break those pointers. Reported for the author to decide; not a defect of the scrub.

### LS05-F06 | Minor | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` line 905 (Section 12, Superseded behaviors table).
- Quote: "see the WITHDRAWN notices at §1, §4, §7 and §9"
- What is wrong: a pointer to notes that are not in the file. Grep of `WITHDRAWN` finds only this line; Sections 1, 4, 7 and 9 hold no such notice (scrub damage or an earlier removal). The rest of the sentence stands without the pointer.

### LS05-F07 | Minor | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` line 20 (Section 1, Physical Description).
- Quote: "Physical Description (immutable per the Establishment Rule): She stands with her hands behind her and takes the cold without remark."
- What is wrong: the label claims the line was established in prose and is therefore immutable; the story is unwritten, and the line reads as a sentence lifted from a written page. Clean-slate keeps the fact and drops the claim of provenance. The line also sits beside the Section 11 header's "no physical description" (line 388). Only `isolde-farrow.md` and `selene-marrow.md` carry this label in the folder. The author decides whether the line is an author-set detail (drop the label) or a leftover (drop the line).

### LS05-F16 | Minor | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` lines 629 (Section 11.1, `B39-L23-DRESS-99`) and 840 (Section 11.5).
- Quote: "serving under the Signet Court roof, the hall's Binding staff consequence applies: within a season she has learned to dress lighter than the weather outside asks (OPEN-AREA)"
- What is wrong: AL-5, a pointer with no target. The line is `[DERIVED]` from "the hall's Binding staff consequence", but no ledger or spec holds it: Grep of `Binding` finds nothing in the five `ledger-w*` folders, `ledger-worlds-location/signet-court.md` (which inherits the palace code, lines 103-105) and `azure-sky-palace.md` hold no staff dress consequence, and `dress lighter`, `lighter than the weather` and `staff consequence` occur only in `isolde-farrow.md` and `tamsin-holt.md` (the second is outside my group). "Binding staff consequence" is not a term of any skill. The only nearby fact is `signet-court.md:77` ("The hall is heated for the sake of its ink and wax and paper"). It may be a written-Chapter provenance word ("binding on later prose") whose location entry was scrubbed; the derivation is left without its evidence. The author decides whether the derived dress line stays.

### LS05-F08 | Info | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` (ends at Section 13, lines 911-929).
- What is wrong: Section 14 (Evolution Entries, Part 43), which template 2.1 says is present in every side-character ledger, is absent. Lawful for now under the "A field the template gains" rule of `guardrail-ledger-schema-law.md` (added `OPEN-AREA` when the entity is next touched); flagged for AL-4 transparency. Five of the folder's side files carry it (`corin-vale.md`, `gunnar-stavik.md`, `kellan-rothe.md`, `magnus-dalsen.md`, `max-pryce.md`).

### LS05-F09 | Info | category 7 | STRUCTURAL: no
- File: `isolde-farrow.md` lines 382, 530-531, 874 and 899-901; `_index.md` lines 47 and 63.
- What is wrong: four untidy points that steer nothing. (a) Line 531 `**Group IV — People (L13–L18)**` follows the last list line (530) with no blank line. (b) The "Deferred Check #21 questions" table (lines 899-900) is emptied to its header and the next bold line (901) runs on with no blank line, so a renderer may take it as a table row. (c) The registry row's Last Updated cell reads 2026-10-17 while the file header reads 2026-12-11 (the same gap for Kellan: row 2026-10-21, file 2026-12-11). (d) `isolde-farrow.md` line 382 reads "Registration Date: 2026-08-23" while line 874 ("Last revised: 2026-08-24 (registration)") and the Section 12 rows (lines 889-895, all 2026-08-24) date the registration a day later; Kellan's file dates it 2026-08-24 throughout.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\isolde-farrow.md (932 lines)

## File 2 of 2: `ledger-character-side/kellan-rothe.md` (1,147 lines, all CRLF)

Method: read lines 1-1147 in 16 chunks (1-70, 71-140, 141-215, 216-290, 291-360, 361-430, 431-490, 491-550,
551-640, 641-730, 731-820, 821-890, 891-960, 961-1020, 1021-1090, 1091-1147); Grep sweeps and pointer checks as
for the first file.

Clean-slate residue sweep (protocol section D list), every hit judged: line 6 `On-Page` (the header label
"Also On-Page", value `Not yet established`: a hero-template field, see F14, no residue); 352 `the page`, 353
`WRITTEN` inside "IS WRITTEN OR IMPLIED", 963 `the page` (drafting craft and the schema field "paid on the page
at", lawful); 431, 711, 815, 898, 937, 1008, 1041 `established in` ("established in prose" is the name of the
unused L34 status code; "established in canon" says nothing is established; lawful); 974, 1144 `Gate 2` and 1050,
1091, 1144 `Gate 1` (schema footnotes and rule references, lawful); 294 and 1093 `Chapter Spec 1.1.1.007` and
`1.1.1.004` (plan references to specs, lawful); 1093 `(Ref: 1.1.1.004)` (the one remaining `(Ref: 1.1.` hit, see
F15). No `as-built`, `rollback`, `Last Sync`, `COMPLETED`, `DRAFTED`, `Area block`. Line 1102 says "He has never
appeared in any prose": true at story start.
Forbidden realm vocabulary (AL-6): no hit in the file (case-insensitive Grep of all ten terms; "Foundation" occurs
only in "THE FOUNDATION HE STILL CANNOT DO" and "foundation form", never as "Foundation Establishment").
Section 10 Canon Events Log: header only. Section 13: all fields `none recorded at story start`. Section 14 present
and empty ("none recorded"), with its reset note.
Section 11 tallies re-counted by hand: the 291 dimension lines by Layer agree with the stated Layer sums; `[ASKED]`
11, `[N-A]` 34, `[AUTHOR-PENDING]` 0 agree (11 + 246 + 34 = 291); 14 `[SIGNATURE]` lines agree with the 14 rows of
11.2; 14 Signatures across 12 Layers (L10 and L16 twice) agree; exactly 2 `[IMMUTABLE]` agree.
Cross-references verified on disk: `yun-ashvale.md` (§11.1 `B39-L33-INTIMATE-99` quoted verbatim; `§11.4a` row 4;
§12 `EXECUTED` entry present), `nine-halls.md` (§6.1b, §6.2, §6.5 item 14, "Members currently bound" lists Kellan,
the Collective Behavior Code holds NOBODY IS FORCED ACROSS and has dropped SHOWN, NOT TOLD), `azure-sky-kingdom.md`
(§5 lists the three academies and the Sword Tribunal), `ledger-manuals/eligibility-rules.md` exists and
`character-kits.csv` holds no `KLR` row (agrees with "Manual Kit: none"), `characters.csv` row KLR (Tier B, Ruler L1
High) agrees with Section 2, `Hesta Cardew` has a row in `_index.md` (lines 280, 303), `chapter-007-spec.md` exists;
Part 39 Rules 39.2.3.1 to 39.42.5.3 cited in both files (25 of 25 checked) and Part 29 Rules 29.4.4.1a to 29.4.4.4
exist; Part 3 and Part 31 Area 21.4 figures agree (as for the first file).
Registry row (`_index.md` line 63) and the further rows that name him (lines 77, 342, 395, 472): tier, name, file pointer,
status text, signature and layer counts agree with the file; the Last Updated cell does not (F09).

### LS05-F10 | Minor | category 7 | STRUCTURAL: no
- File: `story-memory/ledger-character-side/kellan-rothe.md` lines 403 and 406 (Section 9), against `ledger-people-society-faction/nine-halls.md` lines 27, 92 and 100 (AL-5, ledger against ledger).
- Quote (403): "The relationship between "the Nine Halls" and the kingdom's three named cultivation academies is unestablished." Quote (406): "he walks the Academy's nine halls in the order of their numbers, the Library first and the Ninth Hall last." Quote (nine-halls.md:100): "does not set the order of the circuit, which stays open."
- What is wrong: three statements that cannot all stand. (1) Line 403 says nothing states whether the Halls contain, sit beside or include the three academies. `nine-halls.md:92` records the author rulings of 2026-10-20: "the Nine Halls is the umbrella over the kingdom's three academies", seat in Azorion, and Sapphire Ascent Academy has nine halls (Hall 1 the Library to Hall 9). So the "open canon" item is answered in the sibling ledger. (2) Line 406 fixes the order of the round by hall number, while `nine-halls.md:100` says the Academy's halls are set and "the order of the circuit ... stays open"; `chapter-007-spec.md` (line 730) shows the numeric order was the planner's choice for Area 01 ("planner chose to walk the nine halls in numeric order") and (line 753, §5.0b item (d)) lists "`kellan-rothe` (the order of the round, his first viewpoint and first speech, a Section 12 note)" among the ledger notes that "stay owed at the Gate 2". So line 406 appears to be that Gate 2 note, a product of a written Chapter that the scrub left in place, or a plan fact held in a ledger as established; under the clean-slate Rewrite rule the story-start state is the one in `nine-halls.md:100` (order open) and the plan stays in the spec. (3) Line 403 itself says "the physical shape of his morning round differs under each reading" while line 406 gives it one shape. Surfaced, not resolved: the author decides whether the order is canon (then `nine-halls.md:100` is stale) or a plan (then line 406 returns to the spec). Minor, not Major: the spec and line 406 agree, and no drafting output differs either way.

### LS05-F11 | Minor | category 7 | STRUCTURAL: no
- File: `kellan-rothe.md` line 229 (Section 7, Faction Affiliation).
- Quote: "Neither the Iron Dawn nor the Nine Halls is an independent faction with its own governance, membership, or external relations"
- What is wrong: the quoted sentence is no longer at the cited place. `azure-sky-kingdom-state.md` line 192 now speaks of the Iron Dawn alone, and line 193 says "The Nine Halls and the Azure Sky military have their own files, `ledger-people-society-faction/nine-halls.md` and ...". Kellan's own Section 11.5 (line 1031) agrees with the new reading ("`nine-halls.md` exists by explicit author direction"), so Section 7 and Section 11.5 of one file disagree, and the quotation points at wording that was changed.

### LS05-F12 | Minor | category 7 | STRUCTURAL: no
- File: `kellan-rothe.md` line 1102 (Section 12, Superseded behaviors).
- Quote: "none — nothing has drifted ... The table opens when the first drift row executes."
- What is wrong: AL-4. Template 2.1 and Part 39 Area 41.2 give this block as a table with its header row (`| Code | Superseded value | Reverts under | Last seen |`). The file holds one prose line and no table header, so the block is not whole. The Deferred table above it (lines 1097-1098) keeps its header. Isolde's file keeps the table with a `(none)` row.

### LS05-F13 | Minor | category 7 | STRUCTURAL: no
- File: `kellan-rothe.md` line 426 (Section 11 header, Tier Requirement).
- Quote: "Storage note: Tier B normally registers in the `_index.md` abbreviated block; this character carries a full ledger file by the standing author-directed exception"
- What is wrong: stale wording. Template 2.1 (`skills/ledger-schema-law/SKILL.md` line 124) says "a full file belongs to a Tier A or a Tier B character", Part 39 Area 41.3 says "Tier B characters carry the full Section 11/12 content in their own file", and `_index.md:9` says all six Tier B persons carry their own files. The file's note describes an exception that is now the rule. Steers nothing.

### LS05-F14 | Info | category 7 | STRUCTURAL: no
- Files: `kellan-rothe.md` lines 6, 211, 223; `kellan-rothe.md` lines 233-237 and `isolde-farrow.md` lines 271-273.
- What is wrong: template drift that is lawful until the entity is next touched (`guardrail-ledger-schema-law.md`, "A field the template gains"), flagged for AL-4 transparency. (a) Header field `**Also On-Page:**` (line 6) belongs to the hero template (Area 2.3, `SKILL.md` line 417); template 2.1 has no such field. (b) The Section 5 footnote reads "PIS-3+" (line 211) where template 2.1 reads "PIS-4+ ... PIS-3 events are a one-line tally per Section", and the Section 6 footnote (line 223) lacks the cascade sentence; Isolde's Section 5 footnote matches the template. (c) Neither file carries a Trust Capital word on its Section 7 relationship lines (template: "Each relationship line carries a Trust Capital word"); only `gunnar-stavik.md` and `magnus-dalsen.md` do.

### LS05-F15 | Info | category 7 | STRUCTURAL: no
- File: `kellan-rothe.md` line 1093 (Section 12 entry 3).
- Quote: "at the ledger step before Chapter Spec 1.1.1.004 (Ref: 1.1.1.004)"
- What is wrong: nothing that must change. This is the one remaining `(Ref: 1.1.` hit in my two files, reported because `/clean-slate` Verify asks for each remaining hit with its reason: it names a Chapter Spec as a plan, not written text, so it stays. The `(Ref: ...)` form is the form used for written Areas, so the author may prefer to drop the bracket. Also Info: `isolde-farrow.md:14` still reads "military side of the Ember Reach order"; `azure-sky-military.md` lines 393 and 844 record that "order" there means the formation and report the wording to the author as retired terminology, so it is not re-reported as a finding.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\kellan-rothe.md (1,147 lines)

## FOR ANOTHER INSTANCE

- Skill instances (`ledger-schema-law`, `character-behavioral-synthesis-law`; STRUCTURAL yes): Part 39 Area 41.1 (`SKILL.md` line 5862) says "The four L34 columns are registered per Signature (Area 38); Part 37 Area 2.1 carries the same columns", and Area 41.2's table has nine columns (`# | Code | Behavior | Origin | L34-CLASS | L34-STATUS | L34-KNOWN | L34-END | Immutable?`), while Part 37 Area 2.1 (`ledger-schema-law/SKILL.md` lines 291-293) has five (`# | Code | Behavior | Origin (L34) | Immutable?`). Both files of this group use the five-column form with the L34 values inside the Origin cell, so the ledgers follow Part 37; Part 39's sentence is the one that is wrong.
- The `ledger-people-society-faction` instance: `azure-sky-kingdom-state.md` line 702 (A16.8 open item 12) still reads "AUTHORED ELSEWHERE — A16.5. Not written, not guessed, not pre-empted", while `azure-sky-military.md` line 684 says "This is that elsewhere" and fills it (MA.10); `nine-halls.md` line 100 "the order of the circuit ... stays open" against `kellan-rothe.md:406` (F10).
- The `_index.md` instance (LS01): row 47 and note 463 ("single-fold reading discipline", F03) and the Last Updated cells of rows 47 and 63 (F09).
- Fifteen other files carry the stale contraction sentence of F01 (listed under F01).
- `tamsin-holt.md` lines 21, 643 and 852 carry the same "hall's Binding staff consequence" wording as F16 (not audited by me).
- `chapter-004-spec.md` line 106 cites "`kellan-rothe` line 393"; line 393 of `kellan-rothe.md` is blank (the file has moved since): a spec instance may want to check by-line citations of ledger files.

## Result of this instance

- Files of the group: 2. Read in full: 2 of 2 (`isolde-farrow.md` 932 lines, `kellan-rothe.md` 1,147 lines). NOT READ: none.
- Findings: Critical 0, Major 1 (F01), Minor 11 (F02, F03, F04, F05, F06, F07, F10, F11, F12, F13, F16), Info 4 (F08, F09, F14, F15). F16 was added after the first pass and sits after F07 in this log.
- Forbidden realm vocabulary (AL-6): no hit in either file.
- Clean-slate residue: no written-Area citation, no gate record, no as-built, rollback or sync text, no story-state claim of anything shown on the page in either file; Sections 10 and 13 are at the story-start state in both; the residue that remains is F05, F06, F07, F10 and F16 (provenance wording, plan rows and one possible Gate 2 note).
- Severity notes: F01 is Major, not Critical, because Part 29 and Gate 1 Check #4 catch a contraction and the file's own previous sentence bars it. F03 and F02 are Minor, not Major, because the entity file (read in full for a Tier A or Tier B person) and the pointed-to kingdom block carry the governing text.
- No file other than this log was written. No manifest, ledger, spec, skill, guardrail, command or agent file was edited.

