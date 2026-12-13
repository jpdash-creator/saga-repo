# /run-canon-audit 2026-12-13 (second run): instance LW01 log

- **Instance:** LW01
- **Lane:** ALCA Mode B, ledger-facing (section D of the base protocol)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-13
- **Read-only instance.** The only file written is this log.
- **File group:** `.claude/story-memory/ledger-worlds-location/_index.md` plus 26 entity files (aerie-palace,
  aerie-plateau, ashford, azor-river, azorion, azure-sky-kingdom, azure-sky-palace, barley-halt, bellway,
  bluecleft-mine, central-highlands, eastern-windward, ember-reach, fallowfield, farrowharbor, gale-kingdom,
  greater-eastern-ocean, greenhollow-cross, greyspan, hammer-and-hilt-gate, highgale, lee-halt, long-coast,
  lower-road, lyraen-river, millbrook).
- **Index ownership:** every index row is checked against the entity files on disk both ways.

## Read set done before the group

Base protocol, second-run protocol, guardrails `_index.md`, canon-scorecard, ALCA, prohibited-creative-acts,
ledger-schema-law guardrail, ledger-update-law, `commands/clean-slate.md`, Part 37 templates 2.4 and 2.11.

## Per-file record

READ IN FULL: ledger-worlds-location/_index.md (264 lines)
READ IN FULL: ledger-worlds-location/aerie-palace.md (131 lines)
READ IN FULL: ledger-worlds-location/aerie-plateau.md (119 lines)
READ IN FULL: ledger-worlds-location/ashford.md (94 lines)
READ IN FULL: ledger-worlds-location/azor-river.md (97 lines)
READ IN FULL: ledger-worlds-location/azorion.md (206 lines)
READ IN FULL: ledger-worlds-location/azure-sky-kingdom.md (240 lines)
READ IN FULL: ledger-worlds-location/azure-sky-palace.md (206 lines)

READ IN FULL: ledger-worlds-location/barley-halt.md (80 lines)
READ IN FULL: ledger-worlds-location/bellway.md (80 lines)
READ IN FULL: ledger-worlds-location/bluecleft-mine.md (90 lines)
READ IN FULL: ledger-worlds-location/central-highlands.md (79 lines)
READ IN FULL: ledger-worlds-location/eastern-windward.md (78 lines)
READ IN FULL: ledger-worlds-location/ember-reach.md (82 lines)
READ IN FULL: ledger-worlds-location/fallowfield.md (88 lines)
READ IN FULL: ledger-worlds-location/farrowharbor.md (93 lines)
READ IN FULL: ledger-worlds-location/gale-kingdom.md (191 lines)

READ IN FULL: ledger-worlds-location/greater-eastern-ocean.md (78 lines)
READ IN FULL: ledger-worlds-location/greenhollow-cross.md (287 lines)
READ IN FULL: ledger-worlds-location/greyspan.md (92 lines)
READ IN FULL: ledger-worlds-location/hammer-and-hilt-gate.md (94 lines)
READ IN FULL: ledger-worlds-location/highgale.md (135 lines)
READ IN FULL: ledger-worlds-location/lee-halt.md (78 lines)
READ IN FULL: ledger-worlds-location/long-coast.md (76 lines)
READ IN FULL: ledger-worlds-location/lower-road.md (115 lines)
READ IN FULL: ledger-worlds-location/lyraen-river.md (99 lines)
READ IN FULL: ledger-worlds-location/millbrook.md (96 lines)
All 26 entity files and the index read in full. Cross-reference checks follow.

## Checks done

- Index: 81 rows counted against the stated total; 52 entity files and rows agree both ways; row versions and dates
  agree with the file headers (pointer rows carry v1.0 whatever their host file's version; read as the row's own).
- Forbidden realm vocabulary: one hit in the folder, `sol-star-system.md:115`, inside a prohibition list (not my file).
- Distances (DIST-001, 002, 004 to 016), kingdom CS%/TS%, Tier D villagers and named side people, kingdom-state,
  travel and faction pointers, nine-suns section citations: no defect found.
- Clean-slate residue sweep: Events Logs empty to their headers; only the two lines of F08.

## Findings (all STRUCTURAL: no; category 7)

- **LW01-F01, Minor.** `azure-sky-palace.md:86` (against :181). "where she lives in the palace is not yet established",
  but 5.8 describes Varya's stair and the room at its head. The Section 3 line is stale.
- **LW01-F02, Minor.** `azorion.md:189`. "the stub in `bellway.md` is unchanged", but `bellway.md:79` now reads Code
  Status None, by the author's ruling of 2026-10-31.
- **LW01-F03, Minor.** `azorion.md:174`. "(Gale, the border village) take their season names at the Chapter that first
  shows", but the village's names were set on 2026-10-07 (`azure-sky-kingdom.md:205`, `greenhollow-cross.md:242`).
- **LW01-F04, Minor.** `greenhollow-cross.md:81`. "whether it holds a headman ... [is] not established", followed by
  "The village has a Village Chief". Also at :76, which lists the hazard axis as open though 5.12 records hazards.
- **LW01-F05, Minor.** `azure-sky-kingdom.md:225`. The bar has "the old stone hanging at the other end", then "the old
  stone cracked ... a bag of sand in its place". Also at `_index.md:96`: "with a stone for counterweight".
- **LW01-F06, Minor.** `highgale.md:72` gives the lore depth as "(STUB)"; `_index.md:254` records it PARTIAL.
- **LW01-F07, Minor.** `central-highlands.md:37`. "Azure Sky pulls the regional TS% above zero" on a 55% figure; the
  clause says nothing usable.
- **LW01-F08, Minor.** `ember-reach.md:35` "stone-affinity polities noted in prose", and `long-coast.md:25`, an italic
  quoted sentence of narration found nowhere else in `skills/` or `story-memory/`: both point at prose while the story
  is unwritten.
- **LW01-F09, Minor.** `_index.md:150` (also :151, :154). The Current Location cell of Doran Fell, Edran Voss and Selene
  Marrow reads "Tier A position: plan baseline, not yet shown in an Area", which is not a location.

## Counts

Critical 0, Major 0, Minor 9, Info 0. Unread: none.

More candidates: greenhollow 5.1 "headman" vs Chief and 5 preamble "hazard axes open"; highgale STUB vs index
PARTIAL; index Position Registry three "Tier A position" cells.

More candidates: central-highlands S2 "pulls TS% above zero"; ember-reach S2 "noted in prose"; azorion 5.14 village
season names "at the Chapter that first shows" vs kingdom 5.14; bellway None vs azorion block.

Candidate notes (to verify before findings): palace S3 "where Varya lives not established" vs 5.8; kingdom 5.16
hay market gate stone/sand; aerie-palace S2 distance line vs DIST-012; azorion code block "Bellway stub unchanged".
