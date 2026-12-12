# /run-canon-audit 2026-12-12: instance LH05 log

- Instance: LH05
- Lane: ALCA Mode B, ledger-facing (section D of the protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group (each read in full, under `.claude/story-memory/ledger-character-hero/`):
  - `valia.md`
  - `varys.md`
- Templates: 2.3 Hero with 2.1 Side Character (Part 37 `skills/ledger-schema-law/SKILL.md`); Character Sections 11 and 12 per Part 39 Area 41.
- Cross-checks: `_index.md` of the folder (LH01 owns it; Grep only), the Birth Years of the Eight Heroes table of `ledger-worlds-calendar/_index.md`, `ledger-named-moves/_index.md`, `ledger-manuals/personal/vrs-manuals.csv` and `vrs-moves.csv`.
- Mode: read-only. The only file written is this log.

## Progress

Read set done before the files: guardrails/_index.md, guardrail-canon-scorecard.md, guardrail-alca.md, guardrail-ledger-schema-law.md, guardrail-ledger-update-law.md, guardrail-prohibited-creative-acts.md, commands/clean-slate.md, ledger-schema-law SKILL.md lines 1-441 (Area 1, templates 2.1, 2.2, 2.3), character-behavioral-synthesis-law SKILL.md lines 5801-6030 (Part 39 Area 41).

## File 1: ledger-character-hero/valia.md

Method: read lines 1-1196 in nine chunks; Grep sweeps for the clean-slate residue terms (Gate 1, Gate 2, as-built, rollback, rolled back, Last Sync, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, on page, the page, established in, Area block) and for the ten forbidden realm terms (no hit in either file); count checks of Section 11.1 (291 lines, 12 Signatures, ASKED 41, DERIVED 227, N-A 23: all agree with the file's own tally and with the folder index row); cross-reference checks by Glob and Grep.

Checks that PASSED (no finding): header and Section 1 to 14 present in template order; Age at Story Start 33 = birth year 1213 in the Birth Years of the Eight Heroes table of ledger-worlds-calendar/_index.md (1246 minus 33) and End-State Age 42 = 33 + 9; folder `_index.md` row for Valia agrees (CS 65%, TS 92%, Ruler L1 Mid, end-state Ruler L2 High, v1.0 P39 REGISTERED, Last Updated 2026-12-11, Sections 1-14, Evolution Entries 1 to 7); Section 13 reads `none recorded at story start` in every field; Section 10 Canon Events Log, Section 12 log, Deferred table and Superseded table empty to their headers; Drift Count 0; Section 14 Entries 1 to 7 all carry `not yet shown` for Area Ref and cite author rulings only (Entry 7 cites Chapter Spec 1.1.1.007 Area 06 as a plan: the spec's Audit and Settlement Notes hold the 2026-12-11 answer "The plan as written"); Part 43 Rules 43.4.1.3, 43.4.2.1, 43.4.2.3, 43.4.3.1, 43.6.1.1, 43.6.2.1 and the Part 39 Rule numbers cited all exist; Part 30 setups rows 4 and 10 and the Valia arc vector name agree with Part 30; Soul sense about 500 m agrees with Part 14; Realm order Senior, Warrior, Champion, Ruler agrees with Part 3; named moves ***Practised Hand*** (CMV-ADV-HEA-006-02, Basic, Support:Heal, Warrior L1 Low) and ***Watchful Restoration*** (CMV-ADV-HEA-006-08, Advanced, Support:Heal, CHANNELED, MODERATE, Champion L1 Low) match the Manual Ledger cultivation HEA.csv rows and ledger-named-moves/_index.md rows 84 and 96; the weapon-axis Manual Kit line MAN-SIG-KAT-001 to 004 matches ledger-manuals/character-kits.csv rows for VLA; the Cultivation Manual Kit line matches ledger-manuals/cultivation/kits.csv (VLA, CMAN-ADV-HEA-006, ORG:Skysworn, Adept, DERIVED); Aster House code (Registered 2026-10-17, text as quoted, Valia named head) agrees with aster-house.md; "twelve bound members" agrees with azure-sky-kingdom-state.md Members line; Berta Thaxter and Ida Norcott exist as Tier D rows of ledger-character-side/_index.md; every cross-ref file named (azure-sky-kingdom-state, aster-house, azure-sky-military, nine-halls, signet-court, azure-sky-palace, ledger-worlds-location/azure-sky-kingdom, varys, varya, aegon, aalia, aeries, maren-cole, edran-voss, isolde-farrow, tamsin-holt, selene-marrow, bramwell-cog, ossian-kade, doran-fell, kellan-rothe, yun-ashvale) exists on disk; Chapter Spec 001 holds Round 6 and the Motive Seed settlement of 2026-10-05; forbidden realm vocabulary: no hit.

### Findings from valia.md

LH05-F01 | MAJOR | cat 7 | valia.md:153 | STRUCTURAL: no
Evidence: "*[Canon Amendment 2026-10-08: contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended) and stay barred in narration"
What is wrong: a superseded amendment note stays in the Prosodic Signatures registration notes. Part 29 Rule 29.2.1.1c now bars contractions in narration AND in dialogue (Canon Amendment 2026-10-16, reversing the amendment of 2026-10-08; `narration-dialogue-and-social-interaction-law/SKILL.md` line 75; `guardrail-plain-language.md`). The note even adds that "a later agent's example line ... may use contractions", while the first sentence of the same bullet says contractions "are categorically prohibited". The ledger is self-contradictory and its note steers a drafting agent toward a Gate 1 Check #4 FAIL. Kept below Critical because the bullet's own first sentence states the current rule and Check #4 catches it.
Also at (same sentence): hero: varys.md:111, aalia.md:107, aegon.md:144, aeries.md:126, bison.md:211, hercules.md:189; side: corin-vale.md:189, doran-fell.md:178, edran-voss.md:183, isolde-farrow.md:177, kellan-rothe.md:128, maren-cole.md:213, ossian-kade.md:151, vaneth.md:207, yun-ashvale.md:154; tamsin-holt.md carries a variant of the same phrase.

LH05-F02 | MINOR | cat 7 | valia.md:1033 and 1037 | STRUCTURAL: no
Evidence: "| Rule | Code | Not yet established in prose |" (header) and "`B39-L36-COST-99` | Not yet established in prose |" (third row)
What is wrong: the 11.3a Owed Beats table header was altered. Part 39 Area 41.1 (`character-behavioral-synthesis-law/SKILL.md` line 5882) gives the columns `Rule | Code | Shown in Area`, Part 37 Area 2.1 words the block as "shown in Area NN or OPEN", and Rule 39.41.5.2 says each line ends `Shown in Area P.S.N.CCC.AA` or `OPEN`. Every side and villain file keeps `Shown in Area`; all eight hero files read `Not yet established in prose`. The third row then uses that phrase where the first two rows use `OPEN`, so the table has two tokens for one state.
Also at: varys.md:1001; hero files aalia.md:943, aegon.md:1037, aeries.md:914, bison.md:1079, hercules.md:995, varya.md:954 (other instances).

LH05-F03 | MINOR | cat 7 | valia.md:1078 and 1092 | STRUCTURAL: no
Evidence: "the Signet Court's own block is not yet registered (cross-ref `signet-court.md`)" and "the Signet Court's remains unregistered"
What is wrong: `ledger-worlds-location/signet-court.md:105` says "Code Status: Registered 2026-10-06 - inherited from the palace complex's one location-form block ... the Signet Court is a hall of that complex and takes no block of its own. Pointed there 2026-10-08". The Valia file (written earlier) still says the Signet Court's block is unregistered and open. Same fact, two statements. Minor because the Pre-Write Ledger Check reads the location file, which says registered.
Also at (other instances): varya.md:994, ledger-people-society-faction/azure-sky-kingdom-state.md:290 and 312.

LH05-F04 | MINOR | cat 7 | valia.md:1153 | STRUCTURAL: no
Evidence: "PLANNED rows P1–P6 execute per the 11.6 map; execution appends a new row and never edits these."
What is wrong: the Section 12 footer refers to "PLANNED rows P1-P6", but the Section 12 table is empty to its header and no row anywhere in the file is labelled P1 to P6 (Grep: the labels occur only in this footer). Part 39 Rule 41.2 says earlier Section 12 rows were folded into the body and "no row is restored". A dangling pointer left from a version of the log that held planned rows; the 11.6 map has six rows but no P-labels.
Also at: varys.md:1122; the same footer in aalia, aeries, bison, hercules and 14 side files (20 files in all by Grep of "PLANNED rows P1").

LH05-F05 | INFO | cat 7 | valia.md Sections 1 to 9 | STRUCTURAL: no
Evidence: no occurrence in the file of any of: "Lifespan Stage", "Realm History", "WU Class", "Combat Power Estimate", "Primary Combat Style", "Fusion Moves", "Notable Techniques", "Combat Weaknesses", "Peak Performance Conditions", "Psychological Baseline Health", "Resolved Wounds", "Heart Status", "PIS Event History", "Current Psychological State", "Psychological Combat Modifier", "Consequence History", "Outstanding Debts", "Relational Consequence Map", "Faction Rank or Position", "Significant Others", "Relationship History", "Treasury and Wealth", "Current Stakes", "Surviving Catalyst Events"; no "Trust Capital" word on the relationship lines of Section 7.
What is wrong: the hero-only fields of Part 37 Area 2.3 and the Trust Capital word of the Area 2.1 Section 7 template are absent. Not a defect by the schema itself: Part 37 Area 2.3 says "A field the hero file lacks is added when the hero is next touched at Gate 2, with OPEN-AREA", and the Ledger Schema guardrail says the same ("A field the template gains"). Reported so the author knows the "next scene from this file alone" test leans on Sections 11 and 7 only. Section 4 field labels also differ from the template ("Secondary Ideology (if compound)" and "Surface Belief" against "Secondary and Tertiary Category" and "Surface Belief and Layer Coherence"), all fields present. Same shape in varys.md and varya.md (and presumably all eight hero files).

FOR ANOTHER INSTANCE (seen while verifying valia.md cross-references):
- ledger-manuals/cultivation/kits.csv line 2 (VLA row, notes cell) ends "Practised Hand and Watchful Restoration shown on the page": a claim that the moves were written, in a story that is unwritten (ledger-manuals CSVs are kept by the scrub rules, but this cell is residue).
- ledger-named-moves/_index.md line 153 ("Kit row flag"): says the DERIVED kit row for VLA on CMAN-ADV-HEA-006 "is owed and not written", but ledger-manuals/cultivation/kits.csv line 2 now holds that row: stale flag.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\valia.md (1196 lines)

## File 2: ledger-character-hero/varys.md

Method: read lines 1-1166 in twelve chunks; the same residue and forbidden-vocabulary Greps as for valia.md (no forbidden realm term in either file; every residue hit is a schema label, a plan reference to a Chapter Spec, or an author ruling kept by the scrub rules); count checks of 11.1 (291 lines, 12 Signatures, ASKED 31, DERIVED 238, N-A 22); table-cell checks (11.2: 12 rows of 5 cells; 11.6: 6 rows of 7 cells; Section 14: 8 rows of 9 cells; Section 13 wound table 6 cells); both files hold CRLF line endings throughout.

Checks that PASSED (no finding): header and Sections 1 to 14 present in template order; Age at Story Start 35 = birth year 1211 in the Birth Years of the Eight Heroes table (1246 minus 35) and End-State Age 44 = 35 + 9 (Part 30 section 1.3.1a: 35 to 44); neither file states a birth year (the hero ledgers hold ages only, as the calendar ledger says); folder `_index.md` row for Varys agrees (CS 80%, TS 65%, Ruler L3 Mid, end-state Ruler L4 Mid, v1.0 P39 REGISTERED, Last Updated 2026-12-11, Sections 1-14, Evolution Entries 1 to 8, drift map 6/6 with 2 N-A rows, Signatures 12/12 with 2 immutable over 10 Layers) and its pending-confirmation rows 50 to 56 agree with the open flags and the rulings in varys.md; Section 13 reads `none recorded at story start` in every field; Section 10 log, Section 12 log, Deferred table and Superseded table empty to their headers, Drift Count 0; Section 14 Entries 1 to 8 carry `not yet shown` for Area Ref and cite author rulings only (Entry 8 cites Chapter Spec 1.1.1.007 Area 06 as a plan; the spec's Audit and Settlement Notes hold the answer "The plan as written" of 2026-12-11); Part 30 setups rows 4, 10 and 13 and the Varys arc vector name agree with Part 30; all cross-reference files and sections named exist (azure-sky-palace §5.1 and §5.2, azure-sky-kingdom-state §7.2, 7.3, 7.7, 7.10, 7.11 and A16.2a, A16.4, A16.4a, A16.5, A16.6, nine-halls, varya §11.2 and §11.7, aegon, aeries, aalia and the side files); Tier D rows Ivo Lathram, Nessa Pryor, Garth Maddock, Ruan Fenner and Orla Maddock exist in ledger-character-side/_index.md; "twelve bound members" with King Varys first agrees with the azure-sky-kingdom-state.md Members line; Aeries Evolution Entry 1 (2026-11-03) and Aalia Evolution Entry 1 (2026-11-03) exist as the reciprocal banter entries that Entry 7 of varys.md and Entry 5 of valia.md point to.

Varys Named Moves registry check (the assignment's specific comparison):
- varys.md Section 3 `Signature Named Moves` reads "Not yet established" and holds no move block; its Manual Kit line reads PER-VRS-01;MAN-SIG-STS-004;MAN-SIG-JIA-004;MAN-SIG-SAB-004;MAN-SIG-FAL-004. This equals the five VRS rows of ledger-manuals/character-kits.csv (lines 2 to 6), and the weapon types STS, JIA, SAB, FAL equal characters.csv (VRS row). All five manual IDs exist in ledger-manuals/manuals/signature/ and personal/vrs-manuals.csv. Part 42 Rule 42.12.4.3 says the user holds the Manual Kit pointer and no move block, so the file is lawful.
- personal/vrs-manuals.csv holds one manual, PER-VRS-01 "The Sovereign Edge Testament", Catastrophic, composition I4 A4 E3 S2 C2 = 15, and personal/vrs-moves.csv holds 15 moves PER-VRS-01-01 to 15 (4 Intermediate, 4 Advanced, 3 Elite, 2 Signature, 2 Catastrophic), all `Active` with first_area `Not yet established`: the composition agrees with the move list. The mentor stays unnamed in the manual row, as varys.md (Section 1 element 4 and 11.4a) and the hero index row 56 require.
- ledger-named-moves/_index.md row 83 is the only Varys row: ***Lustrous Foible*** (PER-VRS-01-01, Lineage or school technique, First Area Appearance `Not yet established`, Users points at the varys.md Manual Kit line, Entity File points at vrs-moves.csv, which exists). The name equals vrs-moves.csv row 01 and the rename map (ledger-manuals/_rename-map/PER-VRS.csv, old name equal to new name, FROZEN). Header line 29 of the register and item 13 of ledger-manuals/_index.md both record the author's rename of 2026-12-11. No row exists for ***Burnished Envelop*** (PER-VRS-01-04), which Chapter Spec 001 plans as Varys's one named technique and enters at its Gate 2: correct for an unwritten story. No row for the superseded plan names ***Measuring Draw*** or ***Last Measure Draw*** (they survive only as kept history in Chapter Spec 001).
- Result: no disagreement between varys.md, the register row and the two CSV files. One stale outside reference found (see FOR ANOTHER INSTANCE, "Open Guard Reading Cut").

### Findings from varys.md

(LH05-F01, F02 and F04 above also stand at varys.md:111, 1001 and 1122.)

LH05-F06 | MINOR | cat 7 | varys.md:1156 | STRUCTURAL: no
Evidence: "The queen may answer (i) with one plain sentence, such as "I know" (Valia, Section 14, Entry 3)."
What is wrong: the cross-reference points at the wrong entry of valia.md. valia.md Section 14 Entry 3 (line 1187) is the confinement of the register break; the plain "I know" is Evolution Entry 4 (valia.md line 1188; also valia.md:764 and 1060 cite Entry 4 for it). An agent following the pointer lands on an entry about the Twin Courts Bridge span, not the acknowledgement.

LH05-F07 | MINOR | cat 7 | varys.md:949 | STRUCTURAL: no
Evidence: "`[ASKED]` 31 · `[DERIVED]` 239 · `[N-A]` 21 · `[AUTHOR-PENDING]` 0."
What is wrong: the Register coverage tally does not equal the register. Counted from the 291 lines of 11.1 by Grep: ASKED 31, DERIVED 238, N-A 22 (the N-A lines are 628, 632, 758, 759, 764, 772, 832, 833, 870, 890, 891, 906, 907, 908, 909, 923 to 926, 939 to 941; no line carries two tags and none carries none). The total 291 and the ASKED figure agree; one line is counted as DERIVED in the tally that is N-A in the register. valia.md:972 (41 / 227 / 23) agrees with its register exactly. The tally steers nothing.

LH05-F08 | INFO | cat 7 | varys.md:750 | STRUCTURAL: no
Evidence: "eleven years without once asking whether she will climb"
What is wrong: an arithmetic mismatch inside an author-locked Signature (`[ASKED]`). Varya is 8 on Phase Day 1 (ledger-worlds-calendar/_index.md line 152, birth year 1238), so the open door toward her cannot be eleven years old; 11.2 row 7 (varys.md:963) says it was "held as long as the platform" (eleven years). The eleven years is the platform's tenure (azure-sky-palace.md §5.2). Also at varys.md:1032. The author owns the wording; reported for a ruling, not as an edit.

LH05-F09 | INFO | cat 7 | varys.md:553 and valia.md:557 | STRUCTURAL: no
Evidence: varys.md:553 "Row 13 The hidden edge (carried by the four adult rulers): planted in Section 1, returns in Sections 3 and 5, paid in Section 6." and no Row 13 under valia.md:557-558
What is wrong: Part 30 setups row 13 names "The four adult rulers; Varya and Aegon" as carriers (narration-novel-macro-story-law/SKILL.md line 846). Only varys.md lists it; valia.md (and aeries.md and aalia.md, varya.md and aegon.md by Grep) do not. The lists are not exhaustive for any hero (rows 11 and 12 also name "the four rulers" and are in no file), so this is a guide-register unevenness that steers nothing.

LH05-F10 | INFO | cat 7 | varys.md:247 | STRUCTURAL: no
Evidence: "he addresses an officer by the rank word of the military register (for a captain, "Captain""
What is wrong: the same file's error list (varys.md:472, error 5) and the hero `_index.md` (line 131, "No hero block writes a military address form") say every military address form belongs to azure-sky-military.md and none is written in his file; yet this sentence writes one and cites MA.3 to MA.6 and A16.5. azure-sky-military.md MA.10 (lines 686-711) and A16.6 (line 663) carry no row for a sovereign speaking to an officer (MA.3 is upward, MA.4 is officer to ranker). It may rest on the author's ruling of 2026-10-17 that office forms of address are used in court, which the sentence cites; reported as a tension the author can settle, not as a coinage.

FOR ANOTHER INSTANCE (seen while verifying varys.md cross-references):
- Stale "grandfathered name" statement: `Open Guard Reading Cut` is still named as the one grandfathered Named Move name at .claude/agents/area-maker.md:279, .claude/agents/continuity-checker.md:300, .claude/guardrails/quality/guardrail-entity-naming-law.md:173 and .claude/skills/manual-and-weapon-style-law/SKILL.md:1193, while ledger-named-moves/_index.md:29 and ledger-manuals/_index.md:26 (item 13) say no name is grandfathered since the author renamed PER-VRS-01-01 to ***Lustrous Foible*** on 2026-12-11 and the old name is not kept anywhere. (Categories 1, 2 and 5: the rule text is wrong, not the ledgers.)
- ledger-character-hero/_index.md:86 says "Gate 1 runs **22** checks (Check #22 ...)": canon has 24 Gate 1 checks (guardrails/_index.md, Counts). Stale count in LH01's file.
- ledger-character-side/_index.md:311 says Ruan Fenner and Orla "were named in Garth Maddock's speech at drafting": a record of written prose in an unwritten story (clean-slate residue; LS instance).

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\varys.md (1166 lines)

## Method notes

- Rule 8 (never read the session log): two Greps over `story-memory/` early in the run (the `| Rule | Code |` header and the stale contractions sentence) ran without the `!**/session-log/**` exclusion; neither returned a session-log file and no session-log content was read. Every later search over `story-memory/` and `.claude/` carried the exclusion.
- Read-only: the only file written is this log (one Write and four Edits, all to this file).
- Severity choices where two levels were possible: F01 taken as Major because the note is an operative instruction ("may use contractions") against Tier 0 Rule 29.2.1.1c and sits in 17 files, though the Gate 1 Check #4 backstop and the bullet's own first sentence keep it below Critical; F03 and F04 taken as Minor (the authoritative location file and the empty Section 12 table steer the check); F05 taken as Info because Part 37 Area 2.3 and the ledger-schema guardrail make the lag lawful until the hero is next touched.

## Summary

Files read in full: 2 of 2 (valia.md 1196 lines; varys.md 1166 lines). NOT READ: none.
Counts: Critical 0, Major 1 (F01), Minor 5 (F02, F03, F04, F06, F07), Info 4 (F05, F08, F09, F10). One root cause per finding; the other places are listed as `also at`.
Forbidden realm vocabulary: no hit in either file. Clean-slate residue: no state, status, position or Current Condition claims anything written; all hits are schema labels, Chapter Spec plan references or kept author rulings. Birth years: both files agree with the calendar ledger.

