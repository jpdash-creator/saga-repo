# /run-canon-audit 2026-12-12, instance LP05

- Instance: LP05
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only. The only file written is this log.
- File group (each read in full), under `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/`:
  1. `part-1/chapter-003-spec.md` (ref 1.1.1.003; registry: CONFIRMED, v1.2, 0/6 Areas; parent `part-1/part-1-spec.md`)
  2. `part-2/chapter-001-spec.md` (ref 1.1.2.001; registry: CONFIRMED, v1.0, 0/6 Areas; parent `part-2/part-2-spec.md`)
- Special care: part-2 Chapter 001 was being built when the story was reset (a /create-chapter run paused, then abandoned). Check for any trace of a draft, a staged text or a partial write.

## RESULT

COUNTS: Critical 0 · Major 2 · Minor 5 · Info 1. FILES: read in full 2 of 2. NOT READ: none.

Trace check of part-2 Chapter 001 (the abandoned run): no draft, staged text or partial write of the Chapter is in the spec body or on disk. `projects/novel-starward-saga/` holds only the four icon files (Glob `**/part-2/**` under `projects/`: none); `.claude/temp/` holds no staged Chapter, build plan or hand-off block (protocol, prose-facts, reset logs only); the spec carries no `<!-- AREA`, no `WRITTEN(`, no hand-off block (STRANGER PASS, TIER D, NAMED ITEMS, CALENDAR), no as-built block, no completion record (`## 6` reads `not yet written`); all 69 Signature rows end `| — |`. The only traces are in the Audit and Settlement Notes: author rulings that quote or point at the staged text (F03), one undated name note (F07), and one dead pointer to the spec-build draft (F04). Ledgers hold pre-draft rows and files for this Chapter's plan names (passed to other instances below).

## Lane reads (before the files)

READ IN FULL: `.claude/guardrails/_index.md` (137 lines); `guardrails/audit/guardrail-canon-scorecard.md` (86); `guardrails/audit/guardrail-alca.md` (66); `guardrails/ledger/guardrail-story-spec-law.md` (70); `guardrails/authority/guardrail-prohibited-creative-acts.md` (46); `commands/clean-slate.md` (89); `guardrails/quality/guardrail-level-once.md` (28) and `guardrails/quality/guardrail-situational-combat-selection.md` (51), read because the spec form (Mention column, Situation line) depends on them; the registry `story-memory/phase-section-part-chapter-area-specs/_index.md` (112). Part 38 (`skills/spec-story-specification-law/SKILL.md`) by targeted Grep and passage reads (lines 170-190 template, 240, 425-436 Rules 2.4.11 to 2.4.13); Part 41 weekday and month tables by Grep; Part 39 Rule 39.34.1.1 and element 20-11 by passage read. Parents read by targeted passages: `part-1-spec.md` lines 1-32 and 65-80 plus Greps; `part-2-spec.md` lines 1-66 plus Greps.

## FINDINGS

**LP05-F01 | Major | cat 7 | `part-1/chapter-003-spec.md:95` and `:121` | STRUCTURAL: no**
Evidence: line 95 "every named person who appears has a stated cultivation level, and a stated way the reader learns it"; the 5.0a header (line 121) is `| Area | Person (tier) | Level | How the reader learns it | Cross-level moment |`. Grep for `Mention` and `last shown` in this file: no match.
What is wrong: the spec was confirmed 2026-10-17, before the Level-Once amendment of 2026-10-31. It carries the superseded Cultivation Visibility wording as a standing item and a level table with no Mention column and no "level last shown in" reference, in the old place (5.0a, not the header block), and no note records that the per-person Mention ask is still owed. Part 38 Rule 2.4.13 (SKILL.md line 430) and `guardrail-level-once.md` line 20 require the table with both columns, the author asked per named person at creation and at revision, and line 24 of the guardrail says it "Supersedes" the "every named person who appears" rule. Followed as written, the plan has the Maker show levels the reader already holds (rows 04 Valia and 06 Varys state Ruler Level 1 Mid and Ruler Level 3 Mid, which `part-1/chapter-001-spec.md` lines 107 and 102 already plan to show in Chapter 001), which Gate 1 element 8-V reports as repetition, the thing the author's directive (guardrail line 9) forbids. After the clean-slate nothing is written, so "not retroactive / left as written" no longer shelters this spec.
Severity reason: Major rather than Minor because the author's own directive ("Always ask in Chapter spec creation") is unmet and the plan steers the writer wrong; not Critical because the guardrail wins over a spec and Gate 1 reports rather than blocks.
Also at (by Grep count only; not in my group, not audited by me): part-1 chapters 001, 002, 005, 006 and 009 show no `Mention` match (`Mention` appears only in 004, 007, 008; 001 has one "not restated" cell, line 113).

**LP05-F02 | Major | cat 7 | `part-2/chapter-001-spec.md:490` | STRUCTURAL: no**
Evidence: line 490 "Varya `B39-L30-ANCHOR-10` ... no other anchor is added" (also line 652). Aegon is present and speaks in Area 04 (line 457 "Aegon and Varya (heroes, speak, in the doorway)") and Area 05 (line 544 "Aegon (hero, speaks)"); Area 05's anchor line (574) names Varya's anchors only.
What is wrong: Aegon is YC-1 (Part 16: Varya and Aegon are YC-1 at Phase 1 open, `character-what-is-a-character-law/SKILL.md:657`). Part 39 Rule 39.34.1.1 (`character-behavioral-synthesis-law/SKILL.md:5125`): "Each Area in which such a character appears renders at least one registered anchor"; Check #20 element 20-11 (line 6122): "every YC-1 or YC-2 character present renders at least one registered child-anchor". The plan plans none for Aegon in Areas 04 and 05, and line 490 says no other anchor is added. `aegon.md` lines 926-930 register five (ANCHOR-03, -07, -09, -06, -11); the specs of chapters 004 (line 223) and 007 (line 298) plan Aegon's anchors. A draft that follows this plan fails element 20-11 (blocking) in two Areas.
Severity reason: Major because the plan sentence disagrees with the law and leads to a blocking Gate 1 FAIL; not Critical because the Maker can add the anchor and Gate 1 catches it.

**LP05-F03 | Minor | cat 7 | `part-1/chapter-003-spec.md:832` | STRUCTURAL: no**
Evidence: "the Gate 1 flow review of the v3 draft raised on the address-form relay of 2026-10-08".
What is wrong: an account of a Gate 1 audit of a drafted Chapter that no longer exists. `/clean-slate` says keep the ruling and its date and drop the account of the audit it arose in. The rulings stand; the clause is residue.
Also at: `chapter-003-spec.md:830` ("that the Gate 1 flow review of the v3 draft flagged"); `:857` (the Check #21 outcomes of that Gate 1, "Rask, Tregear and Roke SILENT"; the author's KEEP PROFILE and DEFER rulings in the same note are lawful). In `part-2/chapter-001-spec.md`, lines 731-734 are author rulings of 2026-11-02 given on the staged text: they quote its lines ("Keep the king and the queen on the road to Azorion, and in Azorion ..." at 731; the Marshal's Lee Halt line at 732) and name beats found nowhere in the plan body (Grep of the body: "chin strap", "her baby", "grey coat", "carter and the boy" occur only at lines 733 and 734, e.g. "Aalia may leave a thing crooked (the soldier's chin strap, Area 01)"). The rulings are lawful and stay; their pointers to prose that no longer exists, and the unsynced body (lines 112, 161, 171, 719, 728 still read "the road to Azorion and home, and defend them if struck"), are the residue. The notes date the `[EVOLVE]` rulings 2026-11-02 (line 734) while `ledger-character-hero/_index.md` lines 53, 59, 63 and `aalia.md:100` date them 2026-11-03; disk cannot show which is right.

**LP05-F04 | Minor | cat 7 | `part-1/chapter-003-spec.md:742` | STRUCTURAL: no**
Evidence: "per the scratchpad draft `brackenhold-manuals-draft.md`".
What is wrong: dead file pointer. Grep of the repo (session log excluded) finds the name only in this spec; Glob of `.claude` finds no such file. The note says the Canon Amendment text of that draft is what the author confirms "when the Gate 2 time comes", but the work is done: Part 42 lists Brackenhold (16 hits in `manual-and-weapon-style-law/SKILL.md`), the validator knows it (13 hits in `manual_ledger_query.py`), and `ledger-manuals/kingdoms/brackenhold.csv` exists. A Gate 2 instance would look for text that exists nowhere.
Also at: chapter-003 lines 308, 777, 795, 798, 802 (the same draft) and 835, 837 ("the build plan", not on disk: `.claude/temp/` holds none); `part-2/chapter-001-spec.md:672` ("The draft is held in `.claude/temp/chapter-spec-2-001-DRAFT.md`"; no such file; the spec-build draft of 2026-10-31, long confirmed).

**LP05-F05 | Minor | cat 7 | `part-1/chapter-003-spec.md:8` | STRUCTURAL: no**
Evidence: "(neither holds a row this Chapter uses yet)".
What is wrong: spec statements about the state of the ledgers or of the spec itself that are no longer true (ledger supersedes spec).
- chapter-003 line 8 and 776: the registers hold rows: `ledger-named-moves/_index.md` lines 84-96 (Practised Hand, Rushing Axeblade, Levering Hookpull, Shoulder Hammer, Hide Brace, Brawnhaft, Rubble Axefall, Staticsnatch, Subjugating Hookback, Axefall Decree, Unmoving Backbrace, Angled Counterguard, Watchful Restoration; First Area "Not yet established", Active) and `ledger-named-items/_index.md` lines 128-130 (Hourline, First Grip, Brightwater Wash).
- chapter-003 line 666: the stamp's source note says "the ledger state as read on 2026-10-08" while the header stamp (line 8) reads `story start`, 2026-12-07.
- chapter-003 lines 308, 315: "his full side-character file `wulfric-rask`"; `ledger-character-side/wulfric-rask.md:1` reads "MOVED (pointer stub; no record is kept here)" and `ledger-character-villain/wulfric-rask.md:4` "Villain — Tier B ... mapped by the author on 2026-10-18"; no variance note in the spec. The cited code `B39-L15-ORDER-99` still exists in the villain file.
- part-2 lines 155 and 747: "enters no register until the Gate 2" for Gullrock, Lee Halt, Barley Halt and the Table Room; the ledgers hold `ledger-worlds-location/lee-halt.md` (line 17), `barley-halt.md` and `ledger-worlds-travel/gullrock.md` (line 16), each recording the author's answer of 2026-12-11 "keep, open to change" (also `ledger-worlds-distance/_index.md:79`), and `azure-sky-palace.md` §5.8 holds the Table Room; the spec records no such answer.
- part-2 line 772: "it keeps v1.9 ... and names v1.10 beside it" about the stamp; the stamp (line 8) names neither.
- part-2 line 750: the group heading "Open (to be put to the author before the confirm prompt)" over a note already corrected as closed (draft-time wording on a CONFIRMED spec).

**LP05-F06 | Minor | cat 7 | `part-1/chapter-003-spec.md:713` | STRUCTURAL: no**
Evidence: "`valia` Section 12, deferred row 1, 2026-10-06".
What is wrong: scrub damage, a pointer to a ledger row that no longer exists. The "Deferred Check #21 questions" table of `valia.md` (lines 1141-1144) and of `varys.md` (lines 1110-1113) is empty to its header, as `/clean-slate` requires. The author's deferrals now live only in this spec's line 857.
Also at: line 714 ("the items `varys` Section 12 leaves pending after the rulings of 2026-10-06").

**LP05-F07 | Minor | cat 7 | `part-1/chapter-003-spec.md:48` | STRUCTURAL: no**
Evidence: line 835 "this spec names no Tier D person" against line 48 "Edric Gower, Hobb Marlow, Perrin Lisle, Emmet Wicker, Davin Tarn, Jessa Lowe".
What is wrong: the same plan fact stated two ways. Notes at lines 755, 778, 829, 835, 837 say the spec names no Tier D person (Part 19 Rule 19.1.2.1), while header line 48 lists 19 Tier D names and the body names some (Davin Tarn line 163, Jessa line 322, Hew Larkin, Merrin Oakes, Piers Coyle lines 140 and 819, the renames at 856). The side index (lines 219-235 and 227-228) and the villain index (lines 75-79, the five named raiders) hold them as Tier D rows, and `character-side-character-law/SKILL.md:70` says "A person the Chapter Spec names is never Tier D" yet calls such rows pre-registered plan baseline. The notes are the stale side.
Also at: `part-2/chapter-001-spec.md:51` "No new person is named" and `:87` "the drafting agent names him" against the undated note at `:748` "Name: Bjarne Strand, the Captain of the escort company (Tier D by role); `proposed`" (the side index holds a Tier D row for him, line 292, dated 2026-11-03).

**LP05-F08 | Info | cat 7 | `part-1/chapter-003-spec.md:163, 254, 348` | STRUCTURAL: yes (guardrail wording)**
The three Fight lines carry an Engagement Ledger (Part 44) and no Situation line (Part 45). Lawful as written: `guardrail-situational-combat-selection.md` line 25 says "starting with Chapter 006 ... Chapters 001 to 005 are left as written". That wording presumes Chapters 001 to 005 exist on disk; after the clean-slate they do not, so the author may wish to rule whether the rewrite of Chapter 003 follows Part 45. No action taken.

## FILE 1: `part-1/chapter-003-spec.md`, checks passed

- Header: Spec Status CONFIRMED (line 4); `Last Sync: none` (line 6); stamp starts `story start` (line 8); v1.2 and Last Updated 2026-12-11 agree with registry row (`_index.md` line 105). Six Area blocks; all six `**Area status:**` lines PLANNED (154, 245, 339, 433, 509, 582); Coverage 0/6 agrees.
- Build mode `whole`; Chapter size target 16,800 = 6 x 2,800, equal to the parent entry (line 76). 2,800 is outside 1,600/1,800/2,000 but lawful: Part 38 template line 240 lets a whole-built Chapter state "a raised or custom figure"; every Area names `Budget stretch: up to 0.72`.
- Scene Map 5.0: 3 rows of 9 cells; S8-S10 continue S1-S7 (S1 to S27 unique across part 1). 5.0a: 25 rows of 5 cells. Engagement Ledgers (Areas 01-03): 31 data rows, all 9 cells. Behavioral Plan in all six Areas; 29 Signature rows, all `— |`.
- Levels agree with ledgers (Valia, Isolde, Crowe Ruler L1 Mid; Cog, Yun L2 Low; Kade L2 Mid; Varys L3 Mid; Roke Warrior L1 Mid; Tregear L5 Peak; Rask L9 Peak); ages 33 and 35 agree.
- All 15 Manual Ledger IDs exist with the names the spec uses. All Signature codes found in the owning ledger files. All named ledger entities exist.
- Calendar by the Part 41 formula: Ulenor Day 8 = PD -19 = Nuvil; Ilovany Day 2 = PD 2 = Nuvil; 21 days apart; month lengths 27 and 28; window inside Section 1.1 planned window PD 1-365 (`ledger-worlds-calendar/_index.md:174`); Current Position block empty (story start).
- Clean body: no inline tags; one final `## 7 — Audit and Settlement Notes`; `## 6` reads `not yet written`. Forbidden realm vocabulary: none (Grep over the whole `section-1` spec tree). Residue Grep (`as-built`, `rollback`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `on page`, `established in`): none; `(Ref: 1.` only line 1; `Gate 1`/`Gate 2` hits are rule references or plan statements except those in F03/F04.
- Chain: parent `part-1-spec.md` Chapter 003 entry (lines 65-79) agrees on name, window, threads, On the page, key events, hook, closing beat, pacing, budget, six-item Area outline. The entry's placeholder ***Still Hand Mending*** (line 71) is covered by a variance note in the parent (line 512). Cross-spec claims at lines 861 and 865 verified against chapters 004 (Aster House, Practised Hand, Watchful Restoration) and 005 (the clamp).

READ IN FULL: `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` (865 lines)

## FILE 2: `part-2/chapter-001-spec.md`, checks passed

- Header: CONFIRMED (line 4); `Last Sync: none` (line 6); stamp `story start` (line 8); v1.0 and Last Updated 2026-12-11 agree with registry row (`_index.md` line 112). Six Area blocks; all six Area status lines PLANNED (165, 252, 336, 419, 506, 591); Coverage 0/6 agrees; `## 6` reads `not yet written`.
- Build mode `whole`; 18,000 = 6 x 3,000 (lawful custom figure; equals parent entry line 62); bands 9,900 and 12,960 are 0.55 and 0.72 of 18,000; each Area names `Budget stretch: up to 0.72`; scene budgets 3,000 + 3,000 + 6,000 + 6,000 = 18,000; Chapter pacing Medium agrees with scene pacings.
- Level Table (header block) carries Person, Current level, Level last shown in, Mention, Note; 14 rows; levels agree with ledgers (Aeries Ruler L2 Mid, Aalia L1 Mid, Dalsen L1 Low, Corin Champion L2 Mid, Varys L3 Mid, Valia L1 Mid; Varya and Aegon unawakened; Mear and Tull "a Senior of the middle/lower Levels" as side index lines 144-145; Skeld unawakened line 255); one Mention (the Captain, Area 01) agrees with 5.0a; Level-last-shown references agree with chapter 009's 5.0a (Varys, Valia in Area 06; Mear, Tull in Area 05).
- Scene Map: 4 rows of 9 cells (S1-S4; part-2 IDs restart at S1 as the spec says). Behavioral Plan in all six Areas: 69 Signature rows, all end `| — |`; every Signature or dimension code was found in the owning ledger (aalia, aeries, magnus-dalsen, corin-vale, valia, varys, varya, aegon; Mear and Tull in the side index). No fight, so no Engagement Ledger or Situation line is owed (stated at lines 108, 766).
- Calendar by the Part 41 formula: Sorvelle Day 7 to 10 = PD 129 to 132 = Yevil, Mirovil, Alovil, Sanvil; carry-in Sorevany Day 28 = PD 87 = Yevil; skip PD 88-128 = 41 days; Varya's birthday Arvelle Day 6 = PD 98 = Mavil; Twin Oath Sorvelle 16 = PD 138 = Alovil. Distance ledger: DIST-001, -010, -011, -S1, -S2 exist with the quoted figures.
- Clean body (no inline tags); one final `## 7`; forbidden vocabulary none; residue Grep clean (`(Ref: 1.` only line 1; `Gate 2 of the Chapter` line 8 is a plan statement); pre-draft items R1 (Dalsen Evolution Entry, `magnus-dalsen.md` Section 14) and R5 (Bellway code `None, by the author's ruling`, `bellway.md:68`) are present in the ledgers.
- Chain: parent `part-2-spec.md` Chapter 001 entry (lines 51-65) agrees on name, window, viewpoints, key events, hook, closing beat, pacing, budget and the six-item Area outline; parent row `v1.0, 2026-12-11, 0/6 Chapters` agrees with the parent header.
- Template text `[Extend this list as further removal directives issue.]` (line 106; also chapter-003 line 89) is the Part 38 template's own wording (SKILL.md line 212), not a tag.

READ IN FULL: `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-2/chapter-001-spec.md` (772 lines)

## FOR ANOTHER INSTANCE

- `part-1/chapter-002-spec.md:610` still says "Chapter 003's window (Phase Day 2 to 7)", an old window; Chapter Spec 003 and `part-1-spec.md:461` read Phase Day 2 alone (ruled 2026-10-08); the same note says Chapter 003's first Area is a cut to another thread (it is a flashback; the cut is Area 04).
- `ledger-character-side/wulfric-rask.md` is a pointer stub whose own text says it "is to be deleted"; ledger instances LS/LV decide.
- `ledger-character-hero/valia.md` lines 29, 50, 68, 86, 130, 139 still mark items "flagged for author confirmation" while `chapter-003-spec.md:857` records the author's KEEP PROFILE and DEFER rulings on them and the Section 12 Deferred table is empty (LH).
- Registry `_index.md:26` and `guardrail-story-spec-law.md:23` describe the Area size target as 1,600/1,800/2,000 only; Part 38 template line 240 lets a whole-built Chapter state a custom figure (both Chapters in my group do: 2,800 and 3,000) (CG01).
- `.claude/agent-memory/chapter-editor/reference_chapter_001_part2_pass_lessons.md` (staged-text word counts, quoted wording) and `area-maker/feedback_pilot_style_chapter_lessons.md` describe the staged text of part-2 Chapter 001 (category 5 instance).
- Ledger rows and files for part-2 Chapter 001 plan names (side index rows 292-304 Bjarne Strand and five unnamed persons; `lee-halt.md`, `barley-halt.md`, `gullrock.md`, `azure-sky-palace.md` §5.8) carry descriptive detail first set down in the staged text (e.g. "a square, heavy man, grey at the temples"); lawful under the scrub's keep-facts rule if the author's 2026-12-11 answer covers it; the ledger instances judge.

## NOT READ

None. Every file of the group was read from first line to last (865 and 772 lines).
