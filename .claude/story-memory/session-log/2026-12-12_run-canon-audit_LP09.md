# /run-canon-audit 2026-12-12: instance LP09 log

- Instance: LP09
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group: `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-009-spec.md` (ref 1.1.1.009; registry row: CONFIRMED, v1.0, 2026-12-11, 0/8 Areas)
- Parent (targeted Grep and reads): `part-1-spec.md` same folder (Chapter 009 entry lines 161-175; Scene Map 177-183; closing state 246-250; Completion Record 256-263)
- Mode: read-only. This log is the only file written. No SendMessage sent.

## Read record

- READ IN FULL: `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-009-spec.md` (1,133 lines; lines 1-1133 read, line count confirmed by Grep at 1,133)
- NOT READ: none
- Guardrails read: `guardrails/_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-alca.md`, `ledger/guardrail-story-spec-law.md` (full), `authority/guardrail-prohibited-creative-acts.md`, `quality/guardrail-level-once.md`; `commands/clean-slate.md`; registry `phase-section-part-chapter-area-specs/_index.md`; the run protocol.
- Targeted reads outside the group (cross-reference checks only; none audited): Part 38 skill (template lines 137-293, Rules 2.4.3, 2.4.13, 3.3.1-3.3.2), Part 44 Rule 44.5.3.2 (skill line 225), Part 45 Area 12 (lines 352-393), Part 26 Area 16 (lines 862-898), Part 36 Novel Elements Lookup (lines 611-651), Part 41/calendar ledger (month table, weekday formula, fixed days, birth years, planned windows), `create-chapter.md` lines 150-173 and 236; ledger entity files named under AL-5 below; `part-1-spec.md` and `part-2-spec.md` lines that cite Chapter 009; Chapter 003, 005 and 008 specs (Area headings, clamp, Hallgerd, Mention, closing types).

## Counts

Critical 0 · Major 0 · Minor 7 · Info 1

## Findings

### LP09-F01 | Minor | Category 7 | chapter-009-spec.md:85 | STRUCTURAL: no
Level-Once amendment (2026-10-31) not applied: no Level Table, superseded rule still stated, levels already shown are planned to be shown again.
- Evidence: line 85 "appear once for each person in the Chapter (Part 44 Rule 44.5.3.2)"; also at 116 "appears once for each person in the Chapter"; line 94 "every named person who appears has a stated cultivation level".
- Part 44 Rule 44.5.3.2 (skill line 225) now reads "A level already shown and unchanged is not restated in a fight"; Part 38 Rule 2.4.13 and template lines 184-188 put a Level Table (Level last shown in, Mention) in the Chapter Header Block. This spec has none: the word Mention occurs 0 times (it occurs in Chapters 004, 007, 008 and Part 2 Chapter 001; `Level Table` only in Part 2 Chapter 001).
- Section 5.0a still plans a restated level for persons the reader is said to know already: line 135 Varys and Valia "(planned on the page in Chapter 007) ... one clause each in the opening lines"; line 137 Aeries "(planned on the page in Chapters 005 and 008)"; rows 133-134 Kade and Crowe; line 749 "four strings, once each".
- Why Minor (lower of Minor and Major): the amendment asks "at Chapter Spec creation and at every revision"; Chapter 008's own note (spec line 817) shows the retrofit pattern; Gate 1 element 8-V lists a restated unchanged level as a repetition finding and never FAILs it. The ask is owed before `/create-chapter` runs on this Chapter.
- also at: lines 213, 325, 434 (Engagement Ledger "Level made known" lines).

### LP09-F02 | Minor | Category 7 | chapter-009-spec.md:7 | STRUCTURAL: no
Light Continuity Audit header field records no date and no verdict.
- Evidence: "the date and verdict are not carried in the files staged for the write and are recorded here by the orchestrating command".
- Part 38 template line 148 requires `PASS YYYY-MM-DD / pending`; Rules 3.3.1 and 9.6 require the light audit and final sweep before the confirm. Nothing in the file records either (the note at line 974 repeats that the command records it "in the header"). Chapters 001 to 008 and Part 2 Chapter 001 each record a result in this field.
- also at: the parent `part-1-spec.md` line 7 ends "the light audit of the chain runs before that confirm" (see FOR ANOTHER INSTANCE).

### LP09-F03 | Minor | Category 7 | chapter-009-spec.md:168 | STRUCTURAL: no
Pre-draft ledger steps and Gate 2 writes are described as due, blocking or absent, but the ledgers already hold every one of them.
- Evidence: line 168 "Blocking: full Route 1 registration (Part 39 Rule 39.4.3.1) before the Chapter is drafted"; line 123 "named, no ledger row yet"; line 175 "The side index records no realm for any of them"; line 170 "holds the opposite" (kill state); line 176 "are updated to them at the Gate 2".
- Ledger state: `ledger-character-side/gunnar-stavik.md` and `magnus-dalsen.md` exist and hold every Signature the spec cites (12 of 12 and 8 of 8); `corin-vale.md` line 694 holds `B39-L25-KILL-99` "has killed more than once before Chapter 1.1.1.009"; `northern-accord-expeditionary-wing.md` lines 18, 58-59 hold the two posts (Membership stays 112, as the spec plans); `redhaft-vanguard.md` line 90 holds the amended NO MARK; the R6 codes are in `twinpost`, `hammer-and-hilt-gate`, `stonemill-crossing`, `azorion`, `aerie-palace`; `ledger-character-side/_index.md` lines 143-145 hold the three realms and lines 288-289 hold the Tier D rows of Marta Kell and Ewan Mabry; `ledger-worlds-distance/_index.md` line 56 already carries the 2026-10-22 three-days ruling.
- The spec's own Open note at line 1101 says O1, O4 and O8 are "Resolved", while body lines 166, 168, 169 and 5.0c still say they remain for the author. Line 975 (Built-against note: Chapter 008 v1.0, Section Spec v1.8, Novel-Part Spec v1.10) is a leftover of the 2026-10-22 stamp; the header (line 8) reads `story start`.
- Why Minor: `create-chapter.md` lines 158-162 read the ledger's Code Status, not this text, and the line-1101 note corrects the body, so a careful reader is not misled.
- also at: lines 166, 169, 172, 173, 174, 176, 975.

### LP09-F04 | Minor | Category 7 | chapter-009-spec.md:824 | STRUCTURAL: no
Cross-references cite plan items that do not hold the beat cited.
- Evidence: line 824 "Hallgerd Vorn's stair, now with a rope (planned planted at 1.1.1.005.03 and planned carried at 1.1.1.008.03)"; also line 816 "1.1.1.008.03 (Hallgerd Vorn's stair seen to be mended)"; line 651 "1.1.1.003.03 (the clamp on the wire)".
- Chapter Spec 008 contains no Hallgerd, Vorn, rope or Highgale beat (Grep: 0 hits; its only "stair" is Aegon's terrace stair at Azorion, line 355, Area 03). `highgale.md` line 106 says the stair "has no rope" and "Who keeps the stair is not established"; so the rope is introduced only by this spec, with a source that does not exist. In Chapter Spec 003 the clamp beats are in Area 02 (lines 241-307) and Area 06 (lines 578-616); Area 03 (lines 334-427) holds none.
- Part 38 Rule 3.3.2 (f)(v) checks only that the cited Area exists, so the light audit passed these.

### LP09-F05 | Minor | Category 7 | chapter-009-spec.md:1130 | STRUCTURAL: no
The later-ruling notes carry names and references from the removed Chapter 009 draft and contradict body lines.
- Evidence: line 1130 "the five speaking survivors Colm Ardley, Marden Sewell, Haldor Vinje, Sten Marrick and Finn Hallgren are Tier D"; line 88 "this spec names no Tier D person"; line 980 "The spec names no Tier D person ... the Maker picks the name"; line 1133 "the unaccounted hours between the noon sun of Area 07 and the last of the sun in Area 08"; line 1132 "`[DEFER]` for Valia on menu item 5".
- Fourteen Tier D names (five survivors, nine dead) occur in no body line (Present, Debuts, section 3), where the plan still tells the Maker to pick names (88, 263, 980); the "noon sun" and "last of the sun" are descriptions of prose that is gone (the plan says "from the morning's end to the afternoon" and "the afternoon going to dusk"); "menu item 5" names a Gate 1 menu that no longer exists, so the Valia deferral cannot be read. The side index holds rows for seven of these people (lines 285-291), so a redraft either reuses or collides with them and the spec says neither.
- also at: lines 1132, 1133.

### LP09-F06 | Minor | Category 7 | chapter-009-spec.md:452 | STRUCTURAL: no
Fixed vocabularies departed in three fields; no other Chapter Spec of the Section does this.
- Closing type (Part 38 Rule 2.4.3, skill line 389: "a spec uses these words and no others"; the five words are cliffhanger, turn or reveal, resolved, quiet landing, question left open): line 452 "**Closing type:** carrying tension:" (Areas 03, 05, 07: lines 452, 648, 813); "quiet close with a forward hook" (Areas 04, 06: lines 561, 727); "hook forward" (Area 08: line 891). Six uses. Chapters 005 to 008 use only the five words (Grep).
- Emotional line (template line 267: "each written as a Part 26 Area 16 state"; Part 26 Area 16.1 lists Grounded, Stressed, Grieving, Traumatized, Morally Injured, Obsessed, Isolated and so on): lines 358, 663, 742, 828, 906 use Resolute, Controlled, Heavy, Emptied, Burdened, Steadied, Relieved and emptied.
- Novel elements (Part 38 light-audit item (f)(vi); Part 36 Novel Elements Lookup rows: Fights, Ensemble of eight, World-building, Chapter endings, cliffhangers): lines 258, 370, 479, 588, 675, 754, 840, 918 use Action, fight; Ensemble; World-building as living texture; Chapter endings. Only this spec uses them.
- Why Minor: the detail beside each closing type is explicit, so Check #18 can still compare the ending; (f)(vi) is not a blocking item.

### LP09-F07 | Minor | Category 7 | chapter-009-spec.md:24 | STRUCTURAL: no
Clean body (Part 38 Rule 38.14; light-audit item (h)): inline provenance in the body.
- Evidence: line 24 "(corrected on the author's ruling of 2026-10-23; the draft read three days; ...)"; line 49 "is the author's ruling (Settled)"; line 170 "(Settled, third round)"; line 172 "accepted by the author on 2026-10-22 (third round)".
- At least 31 body lines before the Completion Record carry such parentheticals (24, 31, 49, 88, 89, 92, 116, 132, 138, 147, 159, 166, 169-173, 175, 176, 197, 215, 281, 436, 506, 545, 546, 622, 789, 802, 880, 952). There is no bracket tag (Grep for `[SETTLED`, `[OPEN`, `[ASKED`, `[SKIPPED`, `[FROM` in any case: 0 hits), so the formal tag test passes; Chapter 008's body holds none of these (its first hit is in its notes, line 666). Each fact is already in section 7.

### LP09-F08 | Info | Category 7 | chapter-009-spec.md:475 | STRUCTURAL: no
Two small internal inconsistencies.
- Line 475 "Debuts: Corin's Named Moves on a page (***Gallophop***, ***Basketscreen***, ***Skimmer Hit***; ***Swellbarrier***, ***Falsedge Barrier*** and ***Basketscreen*** are planned first in Chapter 005 and are reused)" lists Basketscreen as a debut and as a reuse; Chapter Spec 005 line 174 plans its first use.
- Line 45 (Opening hook) "thirty-six at the fire ... coming out two short" against line 206 "(thirty-four; about twenty-seven at table, the rest on the works and the approach)" and Area 01 anchor 4: the number at the fire cannot be both 36 and two short. The same hook is in `part-1-spec.md` line 169.

## FOR ANOTHER INSTANCE

- `ledger-character-side/_index.md` lines 285-291 and 299: Tier D rows dated 2026-10-23 for Colm Ardley, Marden Sewell, Haldor Vinje, Marta Kell, Ewan Mabry, Sten Marrick and Finn Hallgren summarise scene action of the removed Chapter 009 draft (for example "lies face down under the leader's stroke and crawls saying names into the stone"; "binds Corin Vale's thigh with her belt"); line 299 lists the nine dead by name.
- `ledger-people-society-faction/northern-accord-expeditionary-wing.md` line 71 ("Named members of the picked detachment at the post below the Twinpost") and `ledger-character-side/gunnar-stavik.md` line 372 (a 2026-10-23 ruling about Haldor Vinje) carry the same removed-draft names.
- `phase-1/section-1/part-1/part-1-spec.md` line 7 (header): "the Continuity Checker's light audit of the chain runs before that confirm" is a stale pending note for v1.11 (the confirm is recorded as given).
- Level Table (Part 38 Rule 2.4.13): only `part-2/chapter-001-spec.md` carries a `Level Table`; Chapters 004, 007 and 008 handle Level-Once in prose; Chapter Specs 001, 002, 003, 005 and 006 never mention it.
- `ledger-character-side/wulfric-rask.md` is a pointer stub whose own text says it "is to be deleted"; the canonical file is `ledger-character-villain/wulfric-rask.md`.

## Checks that PASSED (no finding)

- Header: Spec Status CONFIRMED; `Last Sync: none`; built-against stamp `story start`; v1.0 and Last Updated 2026-12-11 agree with the registry row (CONFIRMED, v1.0, 2026-12-11, 0/8 Areas); eight Area blocks equal the eight Areas counted.
- Every `**Area status:**` line reads PLANNED (8 of 8: lines 184, 295, 406, 516, 631, 710, 796, 874); Build mode whole.
- Clean-body tags: 0 inline `[SETTLED]`, `[OPEN]`, `[ASKED]`, `[SKIPPED]`, `[FROM]`. The bracket tokens present are `[CONFIRM SPEC]`, `[KEEP PROFILE]`, `[DEFER]` (named in notes), `[SENSORY ANCHOR REQUIRED]` (lawful Part 38 Rule 2.3.5a tag) and `[Extend this list as further removal directives issue.]` (copied from the Part 38 template, skill line 212). Audit and Settlement Notes is the last section (line 969); every note points to a body item that exists.
- Forbidden realm vocabulary (AL-6): 0 hits for all ten terms, case-insensitive. No contraction anywhere in the text (Grep for n't, 'll, 're, 've, 'd, 'm and it's-type forms: 0 hits).
- Residue Greps: `as-built`, `rollback`, `WRITTEN`, `DRAFTED`, `COMPLETED`: 0 hits; `(Ref: 1.` only in the title (line 1, the Chapter's own ref); `Last Sync` only in the header; `Gate 1` and `Gate 2` appear only as plan steps; `the page` and `on the page` are plan terms. Section 6 Completion Record reads "(at completion; not yet written)" three times: no completion record, no gate record, no as-built block.
- Hand-over to Novel-Part 2: Chapter 009 lines 42, 46, 891, 901 and the Settled note at 1056 are plan language; `part-2-spec.md` lines 25, 245, 276, 287, 288 cite Chapter 009 as "planned" and "carried"; `part-1-spec.md` Completion Record (lines 256-263) reads "not yet written" four times; its closing state (246-250) is plan language ("stands at the close", "begins on or after").
- Size: 3,000-word custom Area targets are lawful in a `whole` Chapter (Part 38 skill line 363: "the author may state a raised or custom figure at spec time"); 8 x 3,000 = 24,000; 0.55 T = 13,200; 0.72 T = 17,280; scene budgets 12,000 + 6,000 + 6,000; caps 8,640 + 4,320 + 4,320; Area band 1,650 to 1,800 at 55 to 60 percent and 2,160 at 72 percent.
- Casualty ledger and Engagement Ledgers: phase sums 8, 5, 4, 1 and 2, 7, 10, 6; 36 less 18 = 18 and 50 less 25 = 25; Azure Sky 18 to 9, Gale 18 to 9; raider groups 8 + 12 + 12 + 10 + 6 = 48 plus two anchors; every Area's start and end counts agree with the table; 16 carried out and 9 left; the five unhurt, eight hurt, five down; Wing 112 less 18 = 94; the ten Corin and Stavik carriers plus two runners plus six at the post equal the 18 living. Position and gap arithmetic reproduce the audit note at line 979 (0-based positions: Stavik 34, leader 35, Corin 41, squad leader 20 to 23, defenders' line 12 to 23, company's line 8 to 19, Dalsen 72; the gaps in the four Engagement Ledgers follow: 6, 1, 11 to 14, 15 to 26, 22 to 33; Dalsen over Stavik 38 and over Corin 31).
- Tables intact: 34 of 34 Engagement Ledger rows have 9 cells (4 header rows); 3 of 3 Scene Map rows have 9 cells; 21 of 21 level-table rows (5.0a) have 5 cells; 84 of 84 Signature rows have 5 cells and end `| — |` (none records a firing).
- Part 44 Engagement Ledger present for each fight Area (01 to 04) and Part 45 Situation line present for each (lines 217, 329, 438, 547) with every element of Rule 45.12.1.1: ground and space, light and weather, postures, people to protect, intent, energy budget, menu; the menus state no ordering and no link-code rule. Areas 05 to 08 read `Fight: none`.
- Calendar (AL-7): offsets and month table of `ledger-worlds-calendar/_index.md` lines 90-125 reproduce every date: Day 24 Sanvil PD 83, Day 27 Nuvil PD 86, Day 28 Yevil PD 87, Melorany Day 21 PD 49, 34 days between, both formulas agree; window inside Section 1.1 (PD 1 to 365); `Varya`'s birthday (Arvelle Day 6, PD 98) lies after the window as the spec says; the calendar ledger holds Phase and Section planned windows only, so no Chapter window exists to compare. Scene IDs S25 to S27 continue S22 to S24 of Chapter 008; Scene Map joins agree with each Area's Continuation, Opening type and Viewpoint; viewpoint list (Corin 01, 03, 04, 05, 06; Stavik 02, 07, 08) agrees in header, Scene Map and Settled note.
- Chain: `part-1-spec.md` Chapter 009 entry agrees on name, window, viewpoints, threads, hook, closing beat, pacing Medium and budget 24,000 (17,280 at 72 percent); its Scene Map across Chapters is empty, as the spec says no scene crosses a Chapter seam; `section-1-spec.md` line 75 names the Chapter "The Pass Holds"; Part 30 (`narration-novel-macro-story-law` line 450) holds the Canon Amendment 2026-10-22 (thirty-six defenders and fifty attackers, about 86, one Champion-level officer of the Wing).
- Registry: row 1.1.1.009 CONFIRMED, v1.0, 2026-12-11, 0/8 Areas agrees with the header and with the eight blocks.
- AL-5 ledger cross-checks: every person, place, faction file the spec names exists (hero files, `ossian-kade`, `bastion-crowe`, `corin-vale`, `wulfric-rask` in the villain folder, `gunnar-stavik`, `magnus-dalsen`, 13 location files, 6 faction files); the Tier D rows of Ranulf Skeld, Gudrun Nyland, Leif Bakke and Tamsin Holt exist; DIST-002, DIST-003, DIST-011, DIST-014 exist; `Hourline` and `Kite Line` are rows of `ledger-named-items/_index.md`; all 14 Named Moves the spec uses are in the Manual Ledger (`moves/*/SAB.csv`, `moves/*/HAL.csv`) with the type, speed and cost the spec states (Axefall Decree Signature CAST; Subjugating Hookback Intermediate in manual MAN-SIG-HAL-013; Staticsnatch Intermediate Control:Disrupt INSTANT MODERATE; Basketscreen Intermediate INSTANT LOW); manuals MAN-BAS-SAB-006, MAN-INT-SAB-003, MAN-SIG-HAL-013, MAN-INT-HAL-004 exist; characters.csv rows CRV, WLR, Stavik, Dalsen exist; Part 5 codes TT-6 Mutual Disengagement, VC-5 Pyrrhic Victory, DC-3 Tactical Defeat exist; all Signature codes cited for Stavik (12), Dalsen (8) and Corin (about 50) are in their ledger files (`B39-L14-DELTA-07` as `L14-DELTA-07`, `corin-vale.md` line 862); levels in 5.0a match the ledgers (Corin Champion 2 Mid, Kade Ruler 2 Mid, Crowe Ruler 1 Mid, Varys Ruler 3 Mid, Valia Ruler 1 Mid, Aeries Ruler 2 Mid, Rask Warrior 9 Peak, Stavik Warrior 9 High, Dalsen Ruler 1 Low).
- Internal consistency: viewpoint, Area count, dates, Phase Days, weekdays and the 34-day gap read the same everywhere they are stated.

## Notes on judgement

- All seven Minor findings take the lower of two possible severities. The nearest to Major is LP09-F01 (Level-Once): it is a required Part 38 element that is absent and a superseded rule that is restated, but the effect is a listed Gate 1 repetition finding, never a FAIL, and the ask falls due at the Chapter's next revision.
- Nothing in this file claims that any prose was written, shown, audited at a gate or synced: the unwritten state is intact. The residue is confined to LP09-F03 (stale "due" status), LP09-F05 (notes of the removed draft) and LP09-F07 (provenance in the body).
