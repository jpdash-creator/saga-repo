# Canon fix pass 2026-12-12: verification log VF09

- **Instance:** VF09, kind VERIFY. Nothing was fixed; this log is the only file written.
- **Logs verified:** `2026-12-12_run-canon-audit_` SK11, SK12, SK13, SK14, SK15 (92 findings).
- **Method:** each finding checked by Grep or Read of the current text. Severity per `guardrail-canon-scorecard.md`.

## Count table

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | | | | | 72 |
| BY-RULING | | | | | 6 |
| OPEN | 0 | 0 | 1 | 13 | 14 |
| NEW | 0 | 0 | 0 | 0 | 0 |
| Total | | | | | 92 |

| Log | CLOSED | BY-RULING | OPEN |
|---|---|---|---|
| SK11 (21) | 16 | 0 | 5 |
| SK12 (11) | 11 | 0 | 0 |
| SK13 (25) | 22 | 2 | 1 |
| SK14 (12) | 11 | 0 | 1 |
| SK15 (23) | 12 | 4 | 7 |

Note on the Info items: most OPEN Info items were left on purpose by a "Not applicable / no change" note in a fix proposal (`temp/canon-fix/proposals/`). No D ruling and no Open note covers them, so they are marked OPEN under the strict reading. They carry no deduction.

## OPEN, in full

### SK14-F09 | Minor | half fixed
- Fixed: the 24 to 31 edge now cites Part 31 Area 18 (`canon-manifest/dependency-graph.json:397`), and the appendix sentence of Parts 23 and 24 no longer says every edge is held in the graph.
- Still there: the graph's two HARD edges (`dependency-graph.json:381-386`, 23 on 22; `:395-400`, 24 on 31) have no HARD `related` entry in `skill-index.json`. Part 23's rows (from `:5139`) show the SOFT Part 17 edge and no `society-faction-law` entry; Part 24's (from `:5408`) show only SOFT `society-faction-law` entries and no `synergy-cultivation-technology-law` entry.
- To close: add the two HARD edges to the `related` arrays (or record that `related` does not mirror the graph).

### SK11-F04 | Info
- `character-what-is-a-character-law/SKILL.md:657`: "Rule 16.16.1.1 (the age-band definition) governs". The bands are the table above, not that Rule. Left by PS11 Not applicable 1.
- To close: point at the Area 16.1 band table.

### SK11-F11 | Info
- `character-villain-law/SKILL.md` Area 5.3: Rules 18.5.3.1 and 18.5.3.3 still do not exist. Left by PS11 Not applicable 2.
- To close: a one-line numbering note, or nothing if the author accepts the gap.

### SK11-F13 | Info
- Line 11 of `character-hero-law`, `character-villain-law` and `character-side-character-law`: the cross-reference lists still end at Part 31 or 33 and omit Parts 37 to 42 that the bodies cite. Left by PS11 Not applicable 3.
- To close: add the cited Parts to the three headers.

### SK11-F18 | Info
- `character-what-is-a-character-law/SKILL.md:633` and `:635`: "a hero, a villain, a Tier A character and a Tier B character" have a full file and all thirty-six Layers, with no side-villain qualifier. Left by PS11 Not applicable 4.
- To close: read "a primary or unmapped villain".

### SK11-F21 | Info
- `character-what-is-a-character-law/SKILL.md:585` (N16-2): "never stated baldly in prose narrative", with no pointer to Part 29 Rule 29.12.1.3. Left by PS11 Not applicable 5.
- To close: a one-line pointer to Rule 29.12.1.3.

### SK13-F18 | Info
- `canon-manifest/skill-index.json:4875` and the following Part 22 rows: the SOFT edges to `society-civilization-law` still read "Civilization contains/sponsors Factions per Part 22", the text of the reverse graph edge; the 22 to 21 graph edge reads "Faction parent civilization context from Part 21" (`dependency-graph.json:362`).
- To close: carry the 22 to 21 topic text into Part 22's rows.

### SK15-I01 | Info | half fixed
- `society-culture-and-social-law/SKILL.md:1250` names only Layers L05 and L23, while `dependency-graph.json:1131` names Part 39 Layer L20. The graph records 40 on 25 (`:1479`) and 42 on 25 (`:1871`), and Area 28 has no row for Part 40 or 42. The rewritten sentence at `:1315` says "the per-Part rows above state every dependency of this Part", which holds only if inbound edges are not counted (the same sentence is in Parts 21 to 24, whose tables also lack rows for some inbound edges).
- To close: add L20 to the Part 39 row and rows for Parts 40 and 42, or limit the sentence to the Part's own dependencies.

### SK15-I03 | Info
- `society-culture-and-social-law/SKILL.md:742-748`: the four stages are still "Phase 1" to "Phase 4", the word of the novel hierarchy. Left by PS15 Not applicable 8.
- To close: call them "Stage 1" to "Stage 4".

### SK15-I05 | Info
- `society-culture-and-social-law/SKILL.md:1248`: the Part 32 row still carries the "Vehicle Prestige Scale" rule that no numbered Area states. Left by PS15 Not applicable 8.
- To close: state it in a numbered Area and point the row there.

### SK15-I08 | Info
- `narration-novel-macro-story-law/SKILL.md:876-880`: Appendix A still has three rows and does not say the graph is the register of edges. Left by PS15 Not applicable 9.
- To close: add that sentence.

### SK15-I09 | Info
- `narration-novel-macro-story-law/SKILL.md:110, 336, 452, 457, 458, 466`: "Chapter 006" / "Chapter Spec 006" with no Novel-Part qualifier. Left by PS15 Not applicable 9.
- To close: write the Chapter reference with its Novel-Part.

### SK15-I10 | Info
- `narration-novel-macro-story-law/SKILL.md:3` and `:10`: the description and Domain line still do not list the Setups table or the Check #11 element list. Left by PS15 Not applicable 9.
- To close: add both to the two lines.

### SK15-I11 | Info
- `narration-novel-macro-story-law/SKILL.md:815`: "the Twinpost" is still named only there. Left by PS15 Not applicable 9.
- To close: name the place in the 2026-10-22 text and Setups row 11.

## NEW

None.

## CLOSED and BY-RULING, one line each

SK11:
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 CLOSED
- F12 CLOSED
- F14 CLOSED (D6)
- F15 CLOSED
- F16 CLOSED
- F17 CLOSED
- F19 CLOSED
- F20 CLOSED

SK12:
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED (D63)
- F05 CLOSED (D64)
- F06 CLOSED (the two counted pointers; the two loose pointers left by D40, PS12-Q4)
- F07 CLOSED
- F08 CLOSED (D7)
- F09 CLOSED
- F10 CLOSED
- F11 CLOSED

SK13:
- F01 CLOSED
- F02 CLOSED (D65)
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED (D66)
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 BY-RULING (D40; PS13-Q6 "No change"; Part 9 holds the OPEN-AUTHOR)
- F10 CLOSED
- F11 CLOSED
- F12 CLOSED
- F13 CLOSED
- F14 CLOSED
- F15 CLOSED
- F16 CLOSED
- F17 CLOSED
- F19 CLOSED
- F20 CLOSED
- F21 CLOSED (D29, D42)
- F22 BY-RULING (D29: block R10 stays; description and disclaimers now name it)
- F23 CLOSED
- F24 CLOSED
- F25 CLOSED

SK14:
- F01 CLOSED (the pair label stays by D40, PS14-Q1)
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED (D40, PS14-Q2)
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F10 CLOSED (D40, PS14-Q3)
- F11 CLOSED
- F12 CLOSED (D29)

SK15:
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED (length recorded OPEN-AREA)
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED (D28)
- F09 CLOSED
- F10 CLOSED
- F11 CLOSED
- I02 BY-RULING (the audit's own note: not charged; no D ruling)
- I04 BY-RULING (the audit's own note: intended overlap, not a defect)
- I06 BY-RULING (the audit's own note: not charged)
- I07 CLOSED
- I12 BY-RULING (the audit's own note: compressed wording, not a conflict)
