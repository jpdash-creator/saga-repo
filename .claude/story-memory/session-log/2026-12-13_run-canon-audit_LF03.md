# /run-canon-audit 2026-12-13 — instance LF03 log

- INSTANCE: LF03
- LANE: ALCA Mode B, ledger-facing (section D, ledger instances)
- CATEGORY: 7 (Ledgers and specs)
- DATE: 2026-12-13
- MODE: read-only; this log is the only file written.
- FILE GROUP (under `E:\Code\saga-repo\.claude\story-memory\`):
  - ledger-people-society-faction\: nine-halls.md, northern-accord-expeditionary-wing.md, dark-moon-sect.md, fallen-moon-sect.md, full-moon-sect.md (LF01 owns `_index.md` of that folder; Grep only for my five rows)
  - ledger-people-society-civilization\: _index.md, dragon-mountain.md, empire-of-gods.md, minotaur.md, nine-suns-continent-peoples.md
  - ledger-people-society-affiliation\: _index.md, lyraen-river-compact.md, northern-accord.md
  - ledger-society-information\: _index.md
- TEMPLATES: 2.6 Faction, 2.7 Civilization, 3.3 Affiliation Agreement, 3.4 Information, 2.11 Registry entry

## Preliminary reads
guardrails/_index, canon-scorecard, alca, ledger-schema-law, ledger-update-law, prohibited-creative-acts; commands/clean-slate; Part 37 Areas 2.6, 2.7, 2.11, 3.3, 3.4, 4, 5.

## Files read

READ IN FULL: ledger-people-society-faction/nine-halls.md (310 lines)
READ IN FULL: ledger-people-society-faction/northern-accord-expeditionary-wing.md (360 lines)
READ IN FULL: ledger-people-society-faction/dark-moon-sect.md (111 lines)
READ IN FULL: ledger-people-society-faction/fallen-moon-sect.md (111 lines)
READ IN FULL: ledger-people-society-faction/full-moon-sect.md (111 lines)
READ IN FULL: ledger-people-society-civilization/_index.md (75 lines)
READ IN FULL: ledger-people-society-civilization/dragon-mountain.md (70 lines)
READ IN FULL: ledger-people-society-civilization/empire-of-gods.md (61 lines)
READ IN FULL: ledger-people-society-civilization/minotaur.md (231 lines)
READ IN FULL: ledger-people-society-civilization/nine-suns-continent-peoples.md (115 lines)
READ IN FULL: ledger-people-society-affiliation/_index.md (141 lines)
READ IN FULL: ledger-people-society-affiliation/lyraen-river-compact.md (84 lines)
READ IN FULL: ledger-people-society-affiliation/northern-accord.md (128 lines)
READ IN FULL: ledger-society-information/_index.md (77 lines)

## Findings (all category 7; paths under `.claude/story-memory/`)

**LF03-F01 · Minor · STRUCTURAL: no.** `ledger-people-society-civilization/_index.md:69-70` marks `empire-of-gods.md` and `dragon-mountain.md` "STUB (Part 28 Area 17.3 Proportionality Exception)", but neither file has any Lore section (Grep "lore": 0 hits), against Part 37 Area 2.7 Section 5 and the index mandate at line 44 ("Every civilization entity file must carry a dedicated Lore"). `dragon-mountain.md:14-58` also keeps a faction layout (no classification/axes or cultural architecture blocks). Minor and not Major: both are Phase 2+ Forbidden Entities and `_index.md:74` records lore as deferred.

**LF03-F02 · Minor · no.** `ledger-people-society-faction/nine-halls.md:53` "No instructor, steward or officer of the halls is named in canon beyond the two above" (and "the instructors are **unnamed**"), while line 55 names two instructors, Hesta Cardew and Ben Morris. Also at `northern-accord-expeditionary-wing.md:69` ("Named Members (other): None. Every other soldier of the Wing is unnamed"), against its own nine named of the Ninth and the seven named at line 71.

**LF03-F03 · Minor · no.** Quotations of `azure-sky-kingdom-state.md` §7.9 no longer match the source. `nine-halls.md:149` (also 248) quotes "but Ashvale will not force the crossing" and calls it exact; source line 187 reads "does not force the crossing". `northern-accord-expeditionary-wing.md:154` quotes "will continue to be held by the same seven [squads]"; source line 190 reads "continues to be held by the same seven squads" (the bracket note is also stale).

**LF03-F04 · Minor · no.** `nine-halls.md:11` "and *sole* is taken at its word": the quoted sentence no longer contains "sole" (source `azure-sky-kingdom-state.md:36` "the crown's cultivation authority (anyone can learn, 2026-10-07)"). Also "sole-authority line" at lines 114 and 178. Rothe's lack of authority is still stated plainly, so nothing is steered wrongly.

**LF03-F05 · Minor · no.** Edit/scrub damage: `nine-halls.md:15` and `:307` "before Chapter is drafted" (chapter reference dropped); `northern-accord-expeditionary-wing.md:330` "The rulings that made the file possible, all, all author-locked"; same file line 33, two fields run together ("§7).**Formation Rung:** **COMPANY.**").

**LF03-F06 · Minor · no.** `ledger-people-society-faction/dark-moon-sect.md:59` "Oaths and Binding Agreements (Part 23): Not yet established" (also `fallen-moon-sect.md:59`, `full-moon-sect.md:59`), while `ledger-people-society-affiliation/northern-accord.md:39` and its `_index.md:51` record the Three Moon Sects as observers to the Northern Accord. No pointer either way. Phase 2+ entities, so steers no Phase 1 prose.

**LF03-F07 · Minor · no.** `ledger-society-information/_index.md:6` header "Last Updated: 2026-12-11" while its one row (line 42) reads 2026-12-13.

**LF03-F08 · Minor · no.** `ledger-people-society-affiliation/_index.md:53-54` Registry A rows put "—" in Entity File (and Last Updated) instead of "none — this entry is the entity's whole ledger record" and a date (Part 37 Area 2.11).

**LF03-F09 · Info · no.** `ledger-people-society-civilization/minotaur.md:65-78` Species Language has no sound palette and no "language sheet open (OPEN-AUTHOR)" wording (Part 37 Area 2.7 species block). Area 5 lets a gained field wait for the next Gate 2 touch.

## Checks run
- AL-4: templates 2.6, 2.7, 3.3, 3.4, 2.11. Fields the templates gained and these files lack are lawful (Area 5, Canon Amendment 2026-12-12) and not reported.
- AL-5: index rows against files (faction rows for my five, civilization, affiliation, information) agree apart from the above; side-ledger and Tier D rows exist for the persons named in nine-halls and the Wing; L19 codes in the Wing table exist in the four members' files; Named Move and named-item index hits exist for Chaprachup, Chalakudhaal, First Grip, Brightwater Wash.
- AL-6: Grep of the forbidden realm terms over the group: no hit.
- AL-7/8/10: king levels, Rothe's level, Moon of Saha cap and entry floor, nine-suns cross-references spot-checked.
- Clean-slate residue: marker Grep run; every hit is a rule, a template label or "to be established in prose". No written-history residue found beyond F05.
- Some repo-wide Greps timed out; cross-checks they covered were re-run by single file where possible. Not re-run: windward-range pilgrimage wording (spot check only, not a finding).

## FOR ANOTHER INSTANCE
- `ledger-character-hero/bison.md:499, 576, 595` say the old-tongue lexicon is "complete at two technique-names"; `bison.md:68` and `minotaur.md:72` record five startle-fragments by author ruling.

## Totals
Critical 0 · Major 0 · Minor 8 · Info 1. Read in full 14 of 14. NOT READ: none.
