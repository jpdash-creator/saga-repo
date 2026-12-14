---
name: recast-and-sweep-playbook
description: Detail for dialogue repairs under Part 29's four faults and the per-Area 22-9 and sameness sweeps
metadata:
  type: reference
---

**Speech repair (Part 29 Rules 29.2.4.1 to 29.2.4.6, Canon Amendment 2026-12-15).** Repair only the four faults (sameness, briefing speech, traded one-liners, unanswered line), by changing what the speaker does (what they notice, ask, resist). Never join clipped lines, complete fragments or expand contractions; keep trail-offs, interruptions, pet words, puns and dodges. Add no fact, name or habit.
- Read the speaker first: Tier D `F` and `PSM` tokens sit in the Code cell of the row in `ledger-character-side/_tier-d.md`; heroes have a voice record in the hero file, with a Contraction habit line where recorded. A voice is traits with range, never a sentence formula.
- Keep, and report, spec-planned one-word beats and trail-offs.
- Over the word band, cut other material before the life of the talk; cut speech that is padding.
- Report every changed line before and after, and name the ledger cells and spec notes that quote the old wording.

**22-9 sweep (per Area, not per Chapter; narration only, speech is exempt since 2026-12-15).** Grep `.{0,40}\b(word)\b.{0,40}` with `-o -n`; list the sense of each hit per Area. Usual words: hold, chest, floor, bench, read, weight, line, post, file, round, row, step, keep, cut, head, hand. Zero-word fixes: keep one sense per Area and swap the others (hold becomes bound, pressed, bear, kept; body "chest" becomes ribs or breastbone; "gave the floor to X" becomes "turned to X"; reading text becomes studying or see, sensing keeps "read"; "pressure" for sensed power and "weight" only for a stroke's crushing force, never both).

**Sameness tallies (count before and after).** Vocative-opening speeches (move the name mid or end; keep commands and shouts), `would sooner|would rather`, `I will (say|tell|give)` (keep registered signatures and squad orders), `Madam`, `breath` as a time unit, `finger's breadth`, `began to`, `all at once`, `a moment`, repeated closers, `as ... as` similes. Count the replacement word too: swapping one word everywhere only moves the repetition. A swap that removes a phrase is net negative; spend the saved words on a plain picture, never on new beats.

Corrected 2026-12-12 (canon audit fix pass): the Tier D registry moved to `ledger-character-side/_tier-d.md` by the author's ruling of 2026-12-12, so the speaker-first lesson now names that file.
