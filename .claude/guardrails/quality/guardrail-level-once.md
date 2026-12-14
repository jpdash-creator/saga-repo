# Guardrail: Level Once (no repeated power levels)

**Source:** Canon Amendment 2026-10-31 (author directive) · amends Part 29 Rule 29.12.1.3 (Cultivation Visibility, Canon Amendment 2026-10-16) · read at **Gate 1 Check #8 element 8-V**
**Applies to:** the Outline Planner (asks the author per person at Chapter Spec creation and revision and writes the level table), the Area Maker (writes to the table), the Chapter Editor (adds or keeps no restated level), the Continuity Checker (**Check #8, element 8-V**), and every command that builds, writes or revises a Chapter or an Area.
**Authority Tier:** 0 — a craft rule under Part 29, same tier as Cultivation Visibility; it narrows how often 29.12.1.3 shows a level and weakens nothing else in it.

## Why this exists

The author's words, verbatim: *"If we have introduced someone with a level, until their level changes, the narration should not pick it up unless specifically asked in the chapter spec. This leads to repetition. Always ask in Chapter spec creation for character if power level should be mentioned or not."*

Cultivation Visibility made every named person's level known to the reader. Applied at every appearance, it had the same level strings stated again in each Chapter. The reader needs to be told once. After that the ledger holds the level and the prose stays quiet.

## The rule

- **Level once.** When a named person's level (realm and level string) has been shown to the reader in an earlier Area or Chapter, narration, dialogue, sensing passages and fight narration do NOT state or re-hint it again until the level changes (breakthrough, seal change or reveal, loss, regression, or any ledger level change), unless the Chapter Spec level table says to mention it for that person.
- **When a level is shown.** A new person's level is shown at first appearance, as before. A changed level is shown again when it changes. A sealed person's current and true level are shown only where the viewpoint knows them, and once, then not repeated until changed.
- **Fights.** Each combatant's level must still be KNOWN to the reader, from an earlier introduction or from a Mention the table asks for, but it is not restated for the fight. Sensed comparison in words between fighters (far above, about equal) stays lawful when the fight needs it and the table does not forbid it.
- **Combat detail is not repeated either** (Canon Amendment 2026-12-15). For a move of Advanced grade or higher, the energy state, mechanics and detection are mostly shown. Below Advanced they are summarised the first time and are not needed from the second time on. A repeated thing is never explained again. Every exchange stays on the page; detail comes when it changes threat, choice or result. A move is still named every time (Check #12). Narration may sum up routine the reader has learned, never a fight, a breakthrough or a turning decision.
- **The spec and the ledger keep the numbers.** The ledger still holds every level. The Engagement Ledger and the gap arithmetic stay in the Chapter Spec (Part 44). Only the prose stops repeating.
- **The Chapter Spec asks, per person.** At Chapter Spec creation and at revision, for EVERY named character who appears in the Chapter, the Outline Planner MUST ask the author through `AskUserQuestion` whether their power level is to be mentioned in this Chapter. Options at minimum: "Not mentioned (already shown, unchanged)", the default where the current level was already shown; "Mention once (new, changed or revealed)"; "Mention in a stated way (fight, ceremony, sensing)". A person never yet shown defaults to Mention once at introduction, and only the way is asked. The questions are grouped into as few `AskUserQuestion` calls as possible (up to four per call).
- **Recorded in the level table.** Each answer is written in the Chapter Spec level table, one row per person, with a **Mention** column and a **level last shown in** reference (the Chapter or Area where the reader last saw the level). An unanswered person is an open item, never the planner's own pick.

## Hard rules

- **Supersedes** "every named person who appears makes their cultivation level known" and "level strings stay, once for each person in a Chapter" (Part 29 Rule 29.12.1.3 as restated in the guardrails and commands).
- **Gate 1 Check #8 element 8-V** reads: a level NOT restated unless the table says Mention; shown at introduction and at change. A restated unchanged level with no Mention in the table is a finding (repetition), reported to the author. A named person whose level the reader has never been shown, a combatant whose level is unknown to the reader, a changed level not shown when it changes, or a Mention the table asks for and the text omits, FAILs Major as before.
- **No new stat dump.** A Mention is woven in by sensing, speech, a short identification or an event, never a list of numbers. The level is still never given as gap arithmetic in prose (Check #23 element 23-7).
- **Not retroactive.** Applies to future writing from the amendment date (2026-10-31). Written Areas and Chapters are left as written.
- **Nothing else is weakened.** Realm accuracy, the Seal, the Part 3 terms and the bold-italic form of a level string when it is shown (Check #12) are unchanged.
