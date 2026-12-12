# /run-canon-audit 2026-12-12: instance LP02

- Instance: LP02
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only (this log is the only file written)
- File group (read in full): `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` (Novel-Part Spec, ref 1.1.1)
- Targeted cross-reads (not audited as groups): parent `section-1-spec.md` (Novel-Part 1 entry, lines 55-75, and the Novel-Part 2 window); children `part-1/chapter-001-spec.md` to `chapter-009-spec.md` (headers, viewpoint lines, Area counts, name chain); registry `phase-section-part-chapter-area-specs/_index.md` (rows 90-112); `part-2/part-2-spec.md` (pointer check); Part 38 (`skills/spec-story-specification-law/SKILL.md`, Area 11 and Rules 9.5.3, 9.10.1, 9.10.2); Part 41 (`skills/worlds-calendar-law/SKILL.md`, month table lines 93-97, weekday rule); the ledgers named below.

## Result

COUNTS: Critical 0 · Major 0 · Minor 5 · Info 4
FILES: read in full 1 of 1 | NOT READ: none

## Reads before the group
Read in full: protocol; guardrails/_index.md; guardrails/audit/guardrail-canon-scorecard.md; guardrails/audit/guardrail-alca.md; guardrails/ledger/guardrail-story-spec-law.md; commands/clean-slate.md; guardrails/authority/guardrail-prohibited-creative-acts.md.

## Findings

### LP02-F01 | Minor | category 7 | part-1-spec.md:514 | STRUCTURAL: no
Evidence: "one crate holds ninety *First Grip* sleeves in three widths, thirty of each" and "(the reader reads Varya; the text does not say so)"
What is wrong: the Audit note of 2026-10-17 headed "carry-in from Chapter 003" records specifics of the written Chapter 003 as established facts: crate contents (ninety sleeves in three widths, cord colours, sixty bottles of wash), a fourth width "to be cut 'tonight'" that follows "by the second cart", five forecasts by Yun Ashvale, the state of Ansel Roke's wound, the court's address forms and its bell scheme. The note quotes prose and speaks of "the text". The Chapter 003 prose no longer exists, so the note states a story state that is not true now. This is the clean-slate Remove class "notes that report what a written page showed".
Proof it is prose residue and not plan: a Grep of all of story-memory finds "two rows of stitching", "ninety *First Grip* sleeves" and "sixty bottles" in this one line only. `chapter-003-spec.md` has no match for "stitch", "forecast", "second cart", "narrower" or "ninety"; its plan only says Yun "says in the future indicative what will happen on the floor" (its line 505).
Severity reason (lower of Minor and Major): the Novel-Part Spec is in no per-Area read set, so the note steers only author-supervised spec builds and revisions. The plan lines that lean on these facts sit in Chapter Specs 004 and 007 (see FOR ANOTHER INSTANCE); their instances rate them. If the author reads those lines as steering a rewrite of Chapter 003, the root cause is Major.
For the author's decision (nothing applied): plan the specifics Chapters 004 and 007 need into Chapter Spec 003, so a rewrite reproduces them, or recast or drop this note and the dependent lines.

### LP02-F02 | Minor | category 7 | part-1-spec.md:459 | STRUCTURAL: no
Evidence: "read with the Open note on the pressure in 4C" (line 459); "the departures that remain are in the Variance note in 4E" (line 468); "(text in section 5.4)" (line 505)
What is wrong: three pointers use labels (4C, 4E, section 5.4) of the staged amendment draft of 2026-10-08. No such label exists anywhere in the file (Grep of `\b4[A-F]\b` and `section 5\.[0-9]` finds only these three). The notes they mean exist unlabelled: the Open note at line 474, the Variance note at line 500, and the words-only Variance notes of 2026-10-08 in `chapter-001-spec.md` (lines 615-616) and `chapter-002-spec.md` (lines 698 and 706).
Also at: lines 468 and 505 (same root cause).

### LP02-F03 | Minor | category 7 | part-1-spec.md:222 | STRUCTURAL: no
Evidence: "to be added to the Manual Ledger with new IDs by Canon Amendment when the Chapter is written"
What is wrong: Block 5 (Named moves) says the Brackenhold halberd manuals are still to be added, while the Manual Ledger already holds them since Canon Amendment 2026-10-08 (`ledger-manuals/_index.md:24` "Brackenhold joins the register (Canon Amendment 2026-10-08)"; `ledger-manuals/kingdoms/brackenhold.csv`; `moves/signature/HAL.csv` lines 137 and 143, MAN-SIG-HAL-013). The same paragraph a few sentences later says "taken from its registered Brackenhold manuals", so the paragraph holds both states. Ledger supersedes spec (guardrail-story-spec-law.md); the sentence is stale. The Manual Ledger validator passed (0 FAIL), so the ledger side is sound.

### LP02-F04 | Minor | category 7 | part-1-spec.md:150 | STRUCTURAL: no
Evidence: "Hercules (Areas 01 and 02), Aeries (Area 03) ... on the page: Hercules and Bison; Aeries and Aalia; Valia and Varys"
What is wrong: the "On the page" lines of the Chapter 006, 007 and 008 entries list a protagonist in two of the three parts (viewpoint and on the page), and the entries of Chapters 006 to 009 carry Area numbers and counts of Areas. Part 38 Rule 11.3.3 (and the template line "all eight protagonists, each in exactly one part") says each protagonist appears in exactly one part and the line "states no count". This spec's own notes say the Novel-Part Spec does not store the viewpoint of each Area: line 438 "no upper spec stores them (Rules 9.5.3 and 11.3.4)", line 542 "no Area numbers inside the entry", line 565. Today every number agrees with the Chapter Specs (header Viewpoint lines of chapter-006 to chapter-009: 006 Hercules 01-04, Bison 05, Hercules 06, the man 07; 007 Kellan 01, Varya 02-03, Aegon 04-05, Varys 06; 008 Hercules 01-02, Aeries 03, Aalia 04, Valia 05, Varys 06; 009 Corin Vale 01, 03-06, Stavik 02, 07-08), so no value is wrong now. The risk is staleness when a Chapter Spec re-cuts Areas (Rule 11.4.2: re-cutting Areas is the Chapter Spec's own business).
Also at: lines 118 (Hercules and Bison in both parts), 134 (Varya, Aegon, Varys in both parts); Area numbers in notes 628, 639, 654, 662, 673, 679, 707.

### LP02-F05 | Minor | category 7 | part-1-spec.md:582 | STRUCTURAL: no
Evidence: "Blocking items for the Chapter Spec build, not for this spec."
What is wrong: the Open notes of v1.6 at lines 582, 583 and 585 were raised for the Chapter 005 build. Chapter Spec 1.1.1.005 is CONFIRMED (registry line 107) and answers them, but no note in this file closes them. The file closes comparable items elsewhere (line 621 "Audit (resolved)", lines 681-683 "answers the Deferred note"). `/status`, the Area-time gate and the final sweep read open items in this section, so they re-list these as open. Genuinely still open and correct: line 474 (carried on by the author's answer at line 723) and line 581 (the Gale frontier map ruling; `ledger-worlds-kingdom-state/brackenhold.md:23` says it is not yet reconciled).
Also at: lines 583 and 585.

### LP02-F06 | Info | category 7 | part-1-spec.md:7 | STRUCTURAL: no
Evidence: "the Continuity Checker's light audit of it is not yet run" (v1.8) and "the Continuity Checker's light audit of the chain runs before that confirm" (v1.11)
Observation: the header Light Continuity Audit line records no verdict for the light audits of v1.8 and v1.11 (the chain audit of 2026-10-21, FAIL then PASS, is recorded for v1.10). Template field: "[PASS YYYY-MM-DD / pending]". The Chapter 009 header carries the same gap (`chapter-009-spec.md:7`). A record gap that steers nothing.

### LP02-F07 | Info | category 7 | part-1-spec.md:222 | STRUCTURAL: no
Evidence: "Valia (***Practised Hand***, first shown in Chapter 001" against "Valia's one named technique is ***Still Hand Mending***"
Observation: Block 5 holds both names in one paragraph, the Chapter 001 entry (line 38) says "no technique" for Valia, and the Chapter 003 entry (line 71) names the placeholder. This is a recorded variance: lines 512 and 552 record the author's answer (2026-10-18) that the entries of Chapters 001 and 003 stand as the plan baseline while the Chapter Specs use Practised Hand. Not a finding; listed so the author can see the body still holds both.

### LP02-F08 | Info | category 7 | part-1-spec.md:260 | STRUCTURAL: no
Observation: Block 10 lists "Carried to the next Novel-Part" before "Novel-Part digest"; the Part 38 Rule 11.2.1 template (SKILL.md lines 1361-1364) lists the digest first. Both fields read "(at completion; not yet written)". Harmless.

### LP02-F09 | Info | category 7 (for the commands instance) | commands/clean-slate.md:75 | STRUCTURAL: no
Observation: clean-slate.md "Spec header: `**Last Sync:** none`" is written for specs in general. Part 38 Rule 11.3.1 says a Novel-Part Spec has no Last Sync line ("no Gate 2 writes a Novel-Part Spec"), so `part-1-spec.md` correctly has none. Not a defect of this file; the clean-slate wording applies to Chapter Specs only.

## Checks run with no finding
- AL-6 forbidden realm vocabulary: Grep, case-insensitive, of all ten terms of guardrail-prohibited-creative-acts.md over the whole file: 0 hits.
- Clean body (Rule 9.10.1): Grep for inline `[SETTLED|OPEN|ASKED|SKIPPED|FROM|DEFERRED ...]` tags: 0. The Audit and Settlement Notes section is block 11, the last section (line 265).
- Clean-slate residue Greps: `(Ref: 1.` only the spec's own title ref (line 1); `Last Sync`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `as-built`, `rollback`, `rolled back`, `established in`: 0 hits. `Gate 2` hits (lines 222, 304, 311, 335, 404, 405, 415, 421, 484, 497) and `Gate 1` hits (518, 533, 609) are plan or rule references, not records. `Area block` hits are plan wording. Block 10 reads "not yet written".
- Block structure: blocks 0 to 11 present in template order; all nine Chapter entries carry every required field (Rule 11.3.2) and the derived Status line (Rule 11.3.5); Scene Map across Chapters is an empty table with its header; Block 4 has the eight protagonists; every entry accounts for all eight protagonists (Rule 11.3.3). The Area outline counts need not equal Area counts (Rule 11.3.4 "The number of scenes in the line is not a count of Areas"), so 9 outline items for 8 Areas (Chapter 009) and 5 for 6 (Chapter 007) are lawful.
- Table integrity: 27 table rows (block 3: header, separator and 14 rows; block 7: header, separator and 9 rows) all have 4 cells; the Scene Map header has 7 cells; no broken row.
- Header: Spec Status CONFIRMED; Spec Version v1.11; Last Updated 2026-12-11; built-against stamp begins `story start`; no Last Sync line (correct for this kind).
- Registry (`_index.md:96`): CONFIRMED, v1.11, 2026-12-11, Coverage 0/9 Chapters: agrees with the header and with nine entries.
- Chain, parent: `section-1-spec.md:55-75` Novel-Part 1 entry agrees on name ("The Two Mornings"), window (Phase Day 1 to 92), opening and closing state, and all nine Chapter labels; Novel-Part 2 opening on Phase Day 92 agrees (section-1-spec.md:81). Section Spec registry row CONFIRMED v1.10.
- Chain, children: all nine Chapter Specs are CONFIRMED and carry the name chain "Novel-Part 1 — The Two Mornings"; names and numbers match the entries; Chapter pacing and size target match for all nine (001 Slow 7,400; 002 Medium 9,000; 003 Medium 16,800; 004 Medium 17,100; 005 Medium 18,000; 006 Medium 21,000; 007 Medium 18,000; 008 Medium 18,000; 009 Medium 24,000); Area counts 4, 5, 6, 6, 6, 7, 6, 6, 8 (54) agree with the word-budget statements ("six Area targets", "seven Area targets") and with the viewpoint Area lists; every child reads `Last Sync: none`; no child spec is COMPLETED (all nine headers read CONFIRMED); the 54 `Area status:` lines were only counted per file, and their values are for the Chapter Spec instances to check.
- No record of the nine Chapters as written or completed: none found.
- Calendar (Part 41): month table Ilovany 28, Melorany 31, Sorevany 33, Arvelle 30, Sorvelle 36 (worlds-calendar-law lines 93-97); Day One is Orvil and the week runs Sanvil, Mavil, Orvil, Nuvil, Yevil, Mirovil, Alovil. Every Phase Day and weekday figure in the spec was recomputed and agrees: Chapter 003 Day 2 Nuvil and flashback Ulenor Day 8 = Phase Day -19 Nuvil; Chapter 004 Day 8 Orvil; Chapter 005 Day 9 Nuvil, Day 12 Alovil, Day 14 Mavil; Chapter 006 Day 15 Orvil (PD 43), Day 17 Yevil (PD 45), Day 20 Sanvil (PD 48); Chapters 007 and 008 Day 21 Mavil (PD 49); Chapter 009 Day 24 Sanvil (PD 83), Day 27 Nuvil (PD 86, equal to the worked example at worlds-calendar-law line 163), Day 28 Yevil (PD 87); "thirty-four days on" (49 to 83); window end Sorevany Day 33 = PD 92; Varya Arvelle Day 6 = PD 98 and Aegon Sorvelle Day 10 = PD 132 (also `varya.md:21`, `aegon.md:20`). Section 1 planned window Phase Day 1 to 365 (`ledger-worlds-calendar/_index.md:174`). All Chapter windows nest in the Novel-Part window; the flashback is outside it, lawfully (Rule 41.6.1.3).
- AL-5 pointers: every ledger name in the built-against stamp and the notes exists as a file: 8 hero files; side files bramwell-cog, corin-vale, brannic-ost, vaneth, yun-ashvale, kellan-rothe, ossian-kade, bastion-crowe, isolde-farrow, tamsin-holt, max-pryce, wulfric-rask (side file is a documented pointer stub to the villain file), osgar-brack (villain); 22 place and kingdom files (azorion to ironshore, incl. highgale, windward-range, greenhollow-cross, cindervast, ironshore, brackenhold); 8 faction files (northern-accord-expeditionary-wing, nine-halls, azure-sky-kingdom-state, gale-kingdom-state, azure-sky-military, aster-house, redhaft-vanguard, gale-kingdom-military). The side index holds Ansel Roke, Hadric Stoll, Elowen Tregear, Kerra Tonkin, Bennet Kestle, Wenna Tarr, Halric Mear, Brya Tull, Marta Kell, Ewan Mabry, Gunnar Stavik, Magnus Dalsen and Dagmar Sund. DIST-002 and DIST-010 exist (`ledger-worlds-distance/_index.md:56, 64`) and say what lines 404 and 601 say of them. Skyvein Forest, the Twin Courts Bridge and Bluecleft have location rows. Named moves Burnished Envelop, Practised Hand, Watchful Restoration, Axefall Decree, Subjugating Hookback, Staticsnatch and Basketscreen are the current names in `ledger-manuals` (the `_rename-map` files hold their old names); "Still Hand Mending" appears in no manual (a placeholder, as the note says). The pointer at line 724 lands: `part-2-spec.md` has "Chapter 001 — Azorion & Highgale" and "Chapter 005 — A Sign at the Border" carrying Valia's third line and the talk of Aeries and Aalia.
- AL-5/AL-8 facts: Bison "Champion Level 8 High" effective (`bison.md:27`); Corin Vale "Champion Level 2 Mid" (`corin-vale.md:33`); Healer Prime of Azorion (`aster-house.md`, `valia.md`), Headmaster (`yun-ashvale.md`), Head Elder (`kellan-rothe.md`) agree with the spec. The Canon Amendment of 2026-10-22 (one early battle, about 86 combatants, one Champion-level officer) is in Part 30 (`narration-novel-macro-story-law/SKILL.md:450`). The one monster-king mention in Chapter 006 is the allowed exception (Law P30-L9 as amended); no other sentient monster; no Sapphire Line wording; "Empire of Gods" appears only in negations.
- Superseded notes: the notes of 2026-10-05 on the former two-day march, the one-Kind beasts, Bison's Chapter 006 viewpoint and the corridor Hourline are each answered by a later "replaces ... kept as history" note (lines 639, 640, 679, 705-709), so they are history and not contradictions.

## FOR ANOTHER INSTANCE
- `phase-section-part-chapter-area-specs/_index.md:106` and `:109` give Last Updated 2026-12-11 for 1.1.1.004 and 1.1.1.007, while `chapter-004-spec.md:6` and `chapter-007-spec.md:6` read 2026-12-12 (registry rows 103 and 104 for 001 and 002 do agree with their headers).
- `chapter-004-spec.md:246` and `:804` ("Yun's forecast of Chapter 003 is quoted exactly") and `chapter-007-spec.md:29` plan on Chapter 003 specifics (the forecast, the fourth width "by the second cart") that `chapter-003-spec.md` does not plan; same root cause as LP02-F01.

## Read record
READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\part-1-spec.md (732 lines; read in chunks of 30 to 100 lines, lines 1-732, last line 732 reached)
NOT READ: none.
