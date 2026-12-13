# Canon verify, VF08 (fix pass of 2026-12-12)

- Instance: VF08, kind VERIFY. Date: 2026-12-13.
- Logs checked: `2026-12-12_run-canon-audit_SK06.md`, `SK07`, `SK08`, `SK09`, `SK10`.
- Read-only for all audited files. This log is the only file written. `_archive` and `calibration` were not read.
- Method: Grep and targeted Read of the current text. Severity follows `guardrail-canon-scorecard.md`.
- Not counted: SK10-F08 and SK10-F16 (merged by SK10 into F03 and F04), and the "FOR ANOTHER INSTANCE" lines of the logs.
- Info items: an Info item whose looseness or gap is still in the text is OPEN (Info). One that reported no defect is CLOSED.

## Counts

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | | | | | 106 |
| BY-RULING | | | | | 3 |
| OPEN | 0 | 0 | 3 | 32 | 35 |
| NEW | 0 | 0 | 0 | 1 | 1 |

Findings checked: 144 (SK06 40, SK07 17, SK08 23, SK09 37, SK10 27). NEW is outside the 144.

## OPEN, Minor

### SK06-F07 | OPEN | Minor (half fixed)
The four places the finding named now agree that a gap of exactly 3 minor steps is closed. Two other statements of the same boundary in `skills/cultivation-power-and-lifespan-law/SKILL.md` still say "more than 3":
- line 1408: "a pairing still more than 3 minor steps apart after the lift is still closed to the lower side"
- line 2053: "if the executors are a Major Realm apart (17.3) or more than 3 levels (3 minor steps) apart inside one Realm (7.2)"

Line 2097 also reads "a gap above 3 minor steps is not closed by the surge".
To close: say "3 or more minor steps" in these places (Rule 7.2, line 1359).

### SK07-F02 | OPEN | Minor (half fixed; the Major part is closed)
The `domain-map.json` rows for Parts 5, 7 and 33 are corrected. `canon-manifest/dependency-graph.json` lines 51 to 78 still hold HARD Part 5 edges the Part 5 skill does not carry: line 61 "Combat command authority requires Part 16 character classification" and line 75 "Weapon discharge in combat triggers Part 33 Rule 33.11.1". The Part 26 edge (line 68) has no "Part 26" text in the skill either. Grep of the Part 5 skill for "Part 16" and "Part 33" finds nothing.
To close: remove or re-source those edges from the Part 5 skill's own text.

### SK09-F23 | OPEN | Minor
`skills/character-monster-law/SKILL.md` Appendix A still lists `character-what-is-a-character-law` §Areas 1, 12, 17, 18, 19 (line 503) and `ledger-schema-law` §Areas 1 to 5 (line 506). The Part 40 rows of `canon-manifest/skill-index.json` (from line 16020) carry Part 16 Areas 1, 12, 18, 19 only and no Part 37 Area 5 edge (the only Part 37 edge found there is Area 4, line 16225).
To close: add the Part 16 Area 17 and Part 37 Area 5 edges, and bring the extra edges and Appendix A into step.

## OPEN, Info

Paths are under `.claude/`. "P3" is `skills/cultivation-power-and-lifespan-law/SKILL.md`, "P4" `cultivation-affinity-heart-and-soul-law`, "P6" `cultivation-move-taxonomy-law`, "P11" `energy-substance-law`, "P12" `energy-relics-and-artifacts-law`, "P13" `worlds-location-law`, "P14" `worlds-distance-law`, "P15" `worlds-travel-law`, "P41" `worlds-calendar-law`, "P42" `manual-and-weapon-style-law`.

- **SK06-I01.** P3 lines 963 and 964: "A character within 3 Grades can assess the target's Grade with reasonable precision." and "A character at a higher Grade than the target can assess the target with perfect precision." The bands still overlap. To close: limit the first line to targets at or above the perceiver.
- **SK06-I02.** P3 line 613: "at the upper end of that level's lifespan window", where the cap follows the Realm (Rule 2.3.5, line 687). To close: "that realm's".
- **SK06-I03.** P3 line 966 (Rule 3.4.3, hiding one's own aura) and line 2178 "**Active Aura Suppression:**" (projecting at a target). To close: give one of the two another name.
- **SK06-I04.** P3 line 1137: "The candle on the sill leaned toward her", still a high-Grade cue in the Rule 4.9.3 example. To close: use a Mortal Tier 2 cue of Rule 4.9.1.
- **SK06-I05.** P3 Area 19.1 index (from line 2312) still has no row for Areas 1.7, 4.8, 4.9 or 7.5; line 2337 names Area 7.4 only for Mortal Tier 1 comparison. To close: add the rows.
- **SK06-I12.** `canon-manifest/dependency-graph.json`: edges on Part 3 were added for Parts 9, 10 and 11, but there is still none with `authority_part` 3 for Parts 8, 14, 15, 17 to 27, 29, 30 or 35, which the Part 3 master table (P3 lines 2566 to 2600) names. To close: add them or say the graph holds Appendix A edges only.
- **SK06-I13.** P3 line 1921: "(more than two rungs above physical rung)" against the Two-Rung Limit. To close: say how the state arises (physical regression).
- **SK06-I14.** P4 line 579: "increases power output by 30–50%", with no word that it sits outside the one-minor-step cap of Area 1.5. To close: one pointer sentence to Part 7 Area 2.6.
- **SK06-I15.** P4 line 688: "A Raw Root cultivator with Transcendent (5) Soul Sensitivity might still achieve Soul Shade (Rung 2)", unreachable against the Rule 2.5 awakening floor. To close: change the example.
- **SK06-I16.** P4 line 806: "five levels and one damage state, the Broken Heart", while Area 3.7 treats Heart damage as a spread of effects. To close: align the two.
- **SK06-I17.** P4 lines 854 to 864 (Blazing Heart): output rises with prolonged combat and no ceiling is stated in the entry. To close: point to the ceiling of Areas 3.1 and 3.5.
- **SK06-I20.** `canon-manifest/dependency-graph.json` still holds only nine edges with `authority_part` 4 (Parts 3 twice, 9, 11, 13, 37, 39, 42, 44) against about twenty in the Part 4 table. To close: add them or state the graph's rule.
- **SK08-I1.** P6 lines 137 and 162 are lone "Rule 1.4.5" and "Rule 1.5.6"; narration labels start at N6-12 (lines 1241, 1310 to 1318). To close: renumber, or leave on an author ruling.
- **SK08-I3.** P42 line 737: "the first nine families" does not match the registry order of Rule 42.9.2.1. To close: "nine of the families" with their names.
- **SK08-I4.** P42 line 126: "the sword-family Signature manuals of the heroes" listed as personal, while Rule 42.11.3.1 files them as institutional. To close: drop the words.
- **SK08-I5.** P42 line 1153: AG4 takes QI-HIGH from the Rare Elite cell against the wording of Rule 42.11.6.3. To close: state the exception.
- **SK08-I6.** The `line_count` lag is fixed. `canon-manifest/skill-index.json` Part 6 Area 1 `related` edges (from line 685) still stop at Part 5 Area 10, while the P6 table says Areas 1 to 16. To close: add Areas 11 to 16.
- **SK08-I9.** `canon-manifest/dependency-graph.json` has `dependent_part` 6 edges only on Parts 1, 3, 8, 37, 40 and 42; Parts 4, 7, 11, 12 and others that the P6 table declares are absent. To close: add them or state the graph's rule.
- **SK09-I01.** P11 line 532: "the in-scene power ceiling the location ledger records (Part 3, Rule 1.7.3)"; the definition is Rule 1.7.1 (P3 line 547). To close: "Rule 1.7.1".
- **SK09-I02.** P11 line 1036: Spirit Marrow yields "Shard-to-Core equivalent materials", while line 1038 classes it by the beast's Core, which is Core state. The Shard case has no rule. To close: say what a Shard-equivalent yield is.
- **SK09-I03.** P11 line 888 sends to "the rapid-absorption technique of Area 9.3" and line 896 back to "Area 9.2". To close: describe it once and point one way.
- **SK09-I06.** P12 line 865: Tier 1 tops at "100 Gems"; line 866 starts Tier 2 at "about 50 to 5,000 Gems". To close: align the floor or say the bands overlap.
- **SK09-I07.** P12 line 987 cites Part 11 "Areas 4–5" and line 1096 "Areas 2, 4, 12". To close: use one list.
- **SK09-I08.** P12 line 684: a Rare-or-higher specimen "needs the requirement of the next row down the table"; Divine Liquid is the last row. To close: say what Rare-or-higher Divine Liquid needs.
- **SK09-I09.** P12 line 180 (Tier 1 inscription needs a Champion) against line 256 "Same tier (Mortal Tier 2)"; no minimum is given for Tier 2. To close: align the two.
- **SK09-I11.** P12 line 354 still models prose with "***Heaven Piercing Thrust***", a three-word name, with no note that it is an illustration. To close: add the note or use a lawful name.
- **SK10-I01.** P13 lines 565, 851 and 855: "Life/Wood affinity", not a Part 4 name. To close: "Life or Wood/Nature", or Mixed.
- **SK10-I02.** P13 line 67: "contains only the tier immediately below it", against line 85 "Contains all sub-World tiers". To close: "directly contains".
- **SK10-I05.** P14 line 257 (Tier 10, "10–100 kly, Full Galaxy scale") against line 369 "50–150 kly". The Tier 11 band now covers the cluster range. To close: widen the Tier 10 label or drop "Full Galaxy".
- **SK10-I08.** P15 Areas 11.2 and 12.1: derived transit times stay loosely rounded (line 593: "500,000–2,000,000× light | 2–8 weeks"). To close: recompute, or flag the rows as approximate (the author's call, per PS10).
- **SK10-I10.** P41 Area 5 rule tags (lines 221 to 270) still run D-1, D-5, D-8, D-2, D-3, D-4, D-7, D-6, D-9, D-11, D-12; no D-10. To close: renumber, or leave on an author ruling.
- **SK10-I12.** `canon-manifest/dependency-graph.json` still holds seven edges with `dependent_part` 14 or 15, against 25 and 24 rows in the skills' tables. To close: add them or state the graph's rule.

## NEW

### VF08-N01 | NEW | Info
`skills/manual-and-weapon-style-law/SKILL.md` line 731 (Rule 42.9.3.3), after the SK08-F02 fix, gives two totals for one noun: "By these counts the registry holds 4,442 generic manuals" and, later in the same Rule, "and the registry holds 4,344 generic manuals". The second is correct (4,344 + 4 + 10 = 4,358, the validator figure). To close: say "the column counts alone would give 4,442".

## BY-RULING

- SK09-F17: BY-RULING. P12 line 531 records the Divine Liquid absorption relic as OPEN-AUTHOR (PS09 Q3, default D40).
- SK10-F07: BY-RULING. D67: the label is now "Territory Extent", the longest reach along the surface, and every figure stays (30 Mm rows at P14 lines 333 to 335).
- SK10-F13: BY-RULING. P15 line 611 records Technology Tiers 15 and up as OPEN-AUTHOR.

## CLOSED

### SK06
- SK06-F01: CLOSED (D44; Part 37 pointers removed, inheritance stated)
- SK06-F02: CLOSED
- SK06-F03: CLOSED (D61)
- SK06-F04: CLOSED
- SK06-F05: CLOSED
- SK06-F06: CLOSED (D59)
- SK06-F08: CLOSED
- SK06-F09: CLOSED
- SK06-F10: CLOSED (all five pointers)
- SK06-F11: CLOSED
- SK06-F12: CLOSED (line_count 97)
- SK06-F13: CLOSED
- SK06-F14: CLOSED
- SK06-F15: CLOSED (D58)
- SK06-F16: CLOSED (D60)
- SK06-F17: CLOSED
- SK06-F18: CLOSED
- SK06-F19: CLOSED
- SK06-I06: CLOSED (no defect; all citations resolve)
- SK06-I07: CLOSED (no defect)
- SK06-I08: CLOSED (Part 28 line 700 reworded, D43)
- SK06-I09: CLOSED (Rule 7.5.9 no longer lists the caps as open)
- SK06-I10: CLOSED
- SK06-I11: CLOSED
- SK06-I18: CLOSED (no defect; labelled OPEN-AREA)
- SK06-I19: CLOSED
- SK06-I21: CLOSED (no defect)

### SK07
- SK07-F01: CLOSED (Part 6 has 3.7.4 and 3.7.5)
- SK07-F03: CLOSED
- SK07-F04: CLOSED
- SK07-F05: CLOSED
- SK07-F06: CLOSED (D62)
- SK07-F07: CLOSED
- SK07-F08: CLOSED (scope rewritten in Parts 44 and 45 and the guardrails)
- SK07-F09: CLOSED
- SK07-F10: CLOSED
- SK07-F11: CLOSED
- SK07-F12: CLOSED
- SK07-F13: CLOSED
- SK07-F14: CLOSED
- SK07-F15: CLOSED
- SK07-F16: CLOSED (no conflict)
- SK07-F17: CLOSED

### SK08
- SK08-F01: CLOSED
- SK08-F02: CLOSED (see VF08-N01)
- SK08-F03: CLOSED (no hit in skills, agents, guardrails or agent memory)
- SK08-F04: CLOSED
- SK08-F05: CLOSED
- SK08-F06: CLOSED
- SK08-F07: CLOSED
- SK08-F08: CLOSED
- SK08-F09: CLOSED
- SK08-F10: CLOSED
- SK08-F11: CLOSED
- SK08-F12: CLOSED
- SK08-F13: CLOSED
- SK08-F14: CLOSED
- SK08-I2: CLOSED
- SK08-I7: CLOSED (a dated record)
- SK08-I8: CLOSED

### SK09
- SK09-F01: CLOSED (D10)
- SK09-F02: CLOSED (D11)
- SK09-F03: CLOSED (id stated with its Area)
- SK09-F04: CLOSED
- SK09-F05: CLOSED
- SK09-F06: CLOSED
- SK09-F07: CLOSED (no skill carries the old sentence)
- SK09-F08: CLOSED
- SK09-F09: CLOSED
- SK09-F10: CLOSED
- SK09-F11: CLOSED
- SK09-F12: CLOSED
- SK09-F13: CLOSED
- SK09-F14: CLOSED (D104)
- SK09-F15: CLOSED
- SK09-F16: CLOSED
- SK09-F18: CLOSED
- SK09-F19: CLOSED
- SK09-F20: CLOSED
- SK09-F21: CLOSED
- SK09-F22: CLOSED
- SK09-I04: CLOSED (no defect)
- SK09-I05: CLOSED (no defect)
- SK09-I10: CLOSED (no defect)
- SK09-I12: CLOSED (all 44 rows carry canon_version)
- SK09-I13: CLOSED (no defect; no guess needed)
- SK09-I14: CLOSED (no defect)

### SK10
- SK10-F01: CLOSED
- SK10-F02: CLOSED
- SK10-F03: CLOSED
- SK10-F04: CLOSED
- SK10-F05: CLOSED
- SK10-F06: CLOSED
- SK10-F09: CLOSED
- SK10-F10: CLOSED
- SK10-F11: CLOSED (D68)
- SK10-F12: CLOSED
- SK10-F14: CLOSED
- SK10-F15: CLOSED
- SK10-F17: CLOSED (Part 13 Areas 7, 8, 21 and 27 carry edges; the shared tables stay on Area 1, the manifest's usual convention)
- SK10-I03: CLOSED
- SK10-I04: CLOSED
- SK10-I06: CLOSED (no defect)
- SK10-I07: CLOSED
- SK10-I09: CLOSED
- SK10-I11: CLOSED
