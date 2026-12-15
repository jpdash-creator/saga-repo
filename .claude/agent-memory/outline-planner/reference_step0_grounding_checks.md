---
name: reference-step0-grounding-checks
description: Checks that surfaced real blockers or traps while grounding /create-chapter Step 0 (code state, Pending tables, move verification, stale ledger wording, map conflicts, Check #21 precedent)
metadata:
  type: reference
---

**State from the files, never from a session log.** A session-log line about a ledger lane's writes is a pointer only. Confirm each collective code by Grep of `Code Status` in the entity file, and read the `## Pending author confirmations` table of the hero index (line ~45) and the villain index (line ~96): they list the flagged lines Gate 1 Check #21 will raise.

**Verify every move of a Chapter in two Greps.** (1) `^(ID1|ID2|...),.{0,110}` with `-o` over `ledger-manuals/moves` and `ledger-manuals/cultivation/moves/` returns name, grade, type and unlock for each ID. (2) Grep `kingdoms/gale.csv`, `kingdoms/brackenhold.csv` and `cultivation/kingdoms/` for the manual IDs (access rows). In the Named-Move register a hit on a "new" move name inside a "word echoes" note is an echo note, not a row.

**A location with no ledger file.** A spec's "none, the planner's reading" for a place where named people fight is not a ruling. The command words Rule 39.23.1.5 as blocking; Chapter 003 treated its road stub as OPEN-AUTHOR and drafted. Ask it, with "none, by your ruling" as the Recommended answer, and fold incidental background formations (a garrison that only stands by) into the same question.

**New frontier or place in a spec.** Read the kingdom-state file (Territorial Extent), `windward-range` 5.1, `azure-sky-kingdom` 5.1 and the Cultural Association lines before accepting the placement; the map rulings of 2026-10-18 can conflict with the plan and with Part 30 village wording. Put the conflict to the author as the Open map note, with a defer option.

**Stale ledger wording to put in the maker's launch brief.** On speech, Canon Amendment 2026-12-15 governs: narration never contracts, speech may by each speaker's recorded Contraction habit, and a ledger note that bars contractions or orders full sentences is stale. `aerie-palace` 5.3 uses "hum" (an author-removed concept for this Chapter). `aeries` `B39-L03-LEAK-99` says "the pupil wrong" (a form hint barred by the row 13 exclusion). Hero Section 9 arc cells read OPEN-AUTHOR until Gate 2 writes the spec's Settled values.

**Check #21 at Step 0, precedent.** Chapter 002 Step 0 asked the flagged hero lines and the author ruled DEFER; Chapters 003 and 004 were ruled at Gate 1 with the text printed (KEEP PROFILE, EVOLVE, DEFER). Offer "ask at Gate 1" as the Recommended option and "confirm as registered now" as the alternative; the author rules heroes, Tier A and Tier B people, villains and monsters, the checker rules Tiers C and D.

**Whole-mode Chapter Spec, Step 1 confirm (Chapter 1.1.2.001, 2026-10-31).** A confirmed spec still hid real holes; run these in one parallel batch. (1) Seams: put each Area's Closing/last anchor beside the next Area's Carry-over, Opening type and the Scene Map join text; a seam Area that ends mid-event while the next opens "after it" needs a listed bridge. (2) Geography: walk the anchors in order against the place ledgers and DIST rows (which bank, which side the road reaches first; read the sides from `lyraen-river.md` and the place ledgers, never from this note). (3) Parent coverage: Grep the Novel-Part entry's Threads in and Linked setup keys for every carry-in and look for each in the Chapter Spec (Stirrup Ford was "touched" in the entry and absent below, with no variance note). (4) Header cells against Area "Characters appearing" (Thread Map said on the page where the block had a person off). (5) Pre-draft steps on disk: Grep `Section 14` of each widened Tier B file, `Code Status` of each location, and whether a proposed place has any ledger home for its "None, by the author's ruling" line (`lyraen-river.md` had no code block at all). (6) Calendar: weekday by both formulas, Gate 2 rows are one per date line ("date segment N"), and a night after dusk stays the same day.

**Why:** found while grounding Chapter 005 Step 0 (2026-10-18); each item would otherwise have reached Gate 1 as a surprise stop or a false claim.

**How to apply:** run these before writing the Step 0 report; list the maker-brief traps as one block at the end of the report.

Corrected 2026-12-13 (canon audit fix pass, after the Canon Amendment of 2026-12-12): Tier B behaviour rulings now go to the author. An immutable, a departure from a speaker's own recorded voice and a villain whose tier reads UNMAPPED always go to the author.
