# Canon verify 2026-12-12: instance VF07 (logs SK01 to SK05)

Read-only check of the audit findings against the files as they stand. This log is the only file written.
Paths are under `E:\Code\saga-repo\.claude\`.

## Counts

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | 0 | 1 | 65 | 14 | 80 |
| BY-RULING | 0 | 0 | 1 | 1 | 2 |
| OPEN | 0 | 0 | 3 | 12 | 15 |
| NEW | 0 | 0 | 0 | 0 | 0 |
| Total | 0 | 1 | 69 | 27 | 97 |

No new defect was seen. This was not a fresh audit: only the cited places and their cross-references were read.
SK04's unnumbered "Information" lists and the logs' "FOR ANOTHER INSTANCE" items are not counted (they are not findings).

## OPEN

### Minor

1. **SK02-F05 (half fixed), Minor, category 3.** The four wrong Area targets are corrected. The same Part-level edge block still repeats on all 50 Part 39 rows of `canon-manifest/skill-index.json` (Area 1 from line 10146; Area 44 from line 15206), so no row carries its own Area's edges, against `guardrails/authority/guardrail-consolidated-skill-reading.md:54-56` ("that Area's cross-Part `related` edges"). The fix log MF01 records it as left (not an author ruling). Closes it: give each row its own edges, or amend the guardrail sentence to allow a Part-level block on every row.
2. **SK04-F19 (half fixed), Minor, category 3.** The wrong `source` strings are replaced and the Area-specific tables of Parts 9 and 10 are in. The shared Appendix A blocks still sit on Area 1 only; e.g. `skill-index.json:1408-1413` (Part 9 Area 2) reads `"related": []` although Part 9 Appendix A.1 applies to Areas 1, 2, 3, 4, 6, 9 to 14 and 16; Part 33 Areas 2 to 18 are likewise `[]` although its Appendix A applies to all 18. Closes it: repeat the shared edges on the Areas each table names, or amend the guardrail sentence.
3. **SK04-F21 (half fixed), Minor, category 3.** The reversed 8-on-33 topic is corrected and 9-to-10 edges are added (`dependency-graph.json:2305-2322`). The graph still holds no edge between Parts 9 or 10 and Parts 8, 31, 11, 21, 22 or 25 (the only `authority_part` 9 or 10 entries are lines 2306 and 2320), although both skills' Area 16 tables call the Part 8 link bidirectional. MF02 open point 3 records the graph as a subset (not an author ruling). Closes it: add the Part 8, 31, 11, 21, 22 and 25 edges of the two Area 16 tables.

### Info

4. **SK02-F12 (half fixed).** `skills/character-behavioral-synthesis-law/SKILL.md:5692` still reads "the contradiction pair, the costly behavior, signature recurrence, the marked off-register note, and the demonstrated-not-named requirement", not naming `L36-SUBOPT` or `L36-TEXTURE` (lines 5763, 5779). The Area 30 and 34 sites are fixed; PS02 Not applicable 7 judged this site as matching Area 40.2. Closes it: name the two dimensions, or the author accepts it as is.
5. **SK02-F14.** `canon-manifest/skill-index.json:16012` `"line_count": 720` (Part 39 Area 50) still absorbs Appendix A and B; no appendix row exists. Closes it: add appendix anchors.
6. **SK03-I2.** `skills/technology-scale-law/SKILL.md:1861` "no threat to Mortal Tier 1" cultivator and no threat to "organized groups" stands against the Mortal Tier 1-2 equivalence at line 1025 and the "well-organized military" line at 1537. Closes it: one clause saying the first is about individuals.
7. **SK03-I3.** Tier 4 scale name differs: line 567 "Continental/Advanced Industrial Scale", line 867 "Continental/Global World", line 2174 "Continental/Global". Closes it: one label.
8. **SK03-I4.** Line 988 "Areas 7.1 to 7.3 are held by Part 31; this Part holds 7.4." Closes it: say "this Part's former Areas 7.1 to 7.3".
9. **SK03-I5.** Em dashes remain in the sample prose at lines 2258 and 2710. Closes it: recast without the dash (no Area text is affected).
10. **SK03-I6.** Line 2731 still copies both kingdoms' technology levels (it now names the kingdom-state ledgers as holding the detail). Closes it: replace the values with the pointer.
11. **SK03-I8.** `skill-index.json` Part 8 `related` edges are still on Area 1 and none on Area 8; `dependency-graph.json` holds 12 Part 8 edges against some 28 partner rows in Area 14. Closes it: add the Area 8 edges.
12. **SK03-I9.** Line 938 "Tier 1–2 ... no interface capability with cultivation energy" stands beside the sensing wording of Area 2.13 Levels 1-2. Closes it: "no integration interface".
13. **SK03-I10.** Line 1525 "Materials Science Level N makes Common Grade N." with no limit at Grade 9. Closes it: add "up to Level 9".
14. **SK03-I12.** Line 1453 "deploying Level 7 stellar weapons" while Type 8 Level 7 is "System Strike" and stellar detonation is Level 8. Closes it: "Level 8".
15. **SK05-F13.** `skills/synergy-cultivation-technology-law/SKILL.md:1639` "SC-1 to SC-3" (star clusters) and line 1861 "SC-I Personal Scale" (vehicle Scale Class) share the prefix inside Area 21. PS05 Not applicable 1 judged it no defect (owner Parts' names). Closes it: the author accepts it, or a few words naming each prefix.

## BY-RULING

- SK04-F13 (Minor): D40, default PS04-Q4: `technology-science-law` line 522 records the two later Core stages as `OPEN-AUTHOR`.
- SK05-F12 (Info): D40, default PS05-Q4 "No change": Part 31 line 1305 keeps "early Model A".

## CLOSED

SK01: F01, F02, F03, F04, F05 (all CLOSED).

SK02: F01 CLOSED, F02 CLOSED, F03 CLOSED, F04 CLOSED, F06 CLOSED, F07 CLOSED, F08 CLOSED (D110), F09 CLOSED (D109), F10 CLOSED (D69), F11 CLOSED, F13 CLOSED, F15 CLOSED, F16 CLOSED.

SK03: F01 CLOSED, F02 CLOSED, F03 CLOSED, F04 CLOSED, F05 CLOSED (D50), F06 CLOSED, F07 CLOSED, F08 CLOSED, F09 CLOSED (D51), F10 CLOSED, F11 CLOSED, F12 CLOSED, F13 CLOSED, F14 CLOSED, F15 CLOSED, F17 CLOSED, I1 CLOSED, I7 CLOSED, I11 CLOSED, I13 CLOSED.

SK04: F01 CLOSED, F02 CLOSED (D52), F03 CLOSED, F04 CLOSED, F05 CLOSED, F06 CLOSED (D53), F07 CLOSED, F08 CLOSED (D49), F09 CLOSED, F10 CLOSED, F11 CLOSED (D54), F12 CLOSED, F14 CLOSED, F15 CLOSED (D55), F16 CLOSED (D56), F17 CLOSED (D57), F18 CLOSED, F20 CLOSED, F22 CLOSED.

SK05: F01 CLOSED (D9), F02 CLOSED, F03 CLOSED, F04 CLOSED, F05 CLOSED, F06 CLOSED, F07 CLOSED, F08 CLOSED, F09 CLOSED, F10 CLOSED, F11 CLOSED, F14 CLOSED, F15 CLOSED, F16 CLOSED, F17 CLOSED, F18 CLOSED, F19 CLOSED, F20 CLOSED, F21 CLOSED, F22 CLOSED, F23 CLOSED, F24 CLOSED, F25 CLOSED.
