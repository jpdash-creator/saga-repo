# Canon fix verification, 2026-12-13: instance VF10

- Kind: VERIFY (read-only; this log is the only file written).
- Logs checked: `2026-12-12_run-canon-audit_` SK16, SK17, SK18, SK19 (68 findings).
- Rulings read: `.claude/temp/canon-fix/decisions.md` (D1 to D118) and `approval.md`.
- Severity follows `guardrails/audit/guardrail-canon-scorecard.md`.

## Count table

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | 0 | 3 | 44 | 12 | 59 |
| BY-RULING | 0 | 0 | 0 | 1 | 1 |
| OPEN | 0 | 0 | 2 | 6 | 8 |
| NEW | 0 | 0 | 0 | 0 | 0 |

## OPEN findings

Paths are under `E:\Code\saga-repo\.claude\`.

### SK17-F04 | OPEN | Minor (half fixed)
- Fixed: `canon-manifest/dependency-graph.json` now holds 2 on 6, 2 on 27 and 2 on 29.
- Still there: `canon-manifest/skill-index.json:85, 92, 99` give Part 2 Areas 2, 3 and 4 `"related": []`, although Appendix A.1 (`skills/narration-novel-book-structure-law/SKILL.md:1479`) says: "The following table applies to Area 1 (Five-Tier Narrative Hierarchy), Area 2 (Conversation Rules), Area 3 (Combat and Move Rules), and Area 4 (Point of View Governance)." Area 3 also holds no Part 5 edge. Part 29 Areas 2 to 19 (`skill-index.json:8178` to `:8297`) are still `[]` although its Appendix A is "Shared Across All 19 Areas". The graph edge 29 on 41 (`dependency-graph.json:1745-1746`) still has no mention of Part 41 in the Part 29 skill.
- To close: repeat the shared Appendix A rows on every Area they name, or record the author's ruling that the Area-1-only format stands (MF01 lists it as an open format point; no D number covers it).

### SK18-F10 | OPEN | Minor (half fixed)
- Fixed: `skills/ledger-schema-law/SKILL.md:420` now reads "Meridian Root (Part 3 Area 5)", and the graph moved Meridian Root to 37 on 3.
- Still there: `skills/ledger-schema-law/SKILL.md:2317` "| Part 4 → Part 37 | Affinity, Soul Talent, Meridian fields | HARD | Character schemas S2 |". The Part still gives the meridian field to Part 4. MF02 open point 6 records the same line.
- To close: drop "Meridian" from the Part 4 row and name Meridian Root in the Part 3 row (line 2316).

### SK16-F19 | OPEN | Info
- `canon-manifest/dependency-graph.json` still holds Part 35 as dependent only on 2, 38, 36, 28 and 41 (lines 1199 to 1225 and 1759). The category-governing edges of Part 35 Area 7 (`skills/narration-content-density-law/SKILL.md:568-578`, Parts 3, 4, 5, 6, 8 and others) are absent. The edge 35 on 41 is kept on purpose (MF02 open point 5).
- To close: add the Area 7 edges, or the author rules that the graph may stay a subset (MF02 open point 3 is a fix-instance note, not a ruling).

### SK17-F06 | OPEN | Info
- `skills/narration-novel-book-structure-law/SKILL.md:44` and `:47` still run P2-2, P2-4 with no P2-1 or P2-3; section 1.6 (line 249) still goes to 1.6.2 (line 253) with no 1.6.1. No citation is broken.
- To close: one note that the numbers are retired, or a ruling to leave them.

### SK17-F16 | OPEN | Info
- `skills/narration-dialogue-and-social-interaction-law/SKILL.md:106` still ends "An Area that is roundabout, ... or restates dialogue in narration FAILs this item.", with no threshold, while `guardrails/quality/guardrail-plain-language.md:251` and `:268` FAIL "at three or more in one Area block". The calibration picks still differ (three against four).
- To close: add the three-instance threshold, or a pointer to element 22-D, to Rule 29.2.1.7b.

### SK17-F17 | OPEN | Info
- Same Part 29 file, `:1393`: `*"Forty head. Forty-six on the writ. Six short."*` is unchanged, and no sentence says how a PSM-1 clipped signature (line 1401) sits beside Rule 29.2.1.7a(4) (line 103).
- To close: one sentence in Rule 29.4.4.1 or 29.2.1.7a saying how PSM-1 is delivered.

### SK17-F18 | OPEN | Info
- Same file, `:271`: "or an answer that answers the wrong question" is still a friction beat, and line 103 still says "a non-answering exchange FAILs"; neither says which is which.
- To close: one clause saying a single deliberate wrong-question beat is not a non-answering exchange.

### SK17-F19 | OPEN | Info
- Same file, `:52`: "unless the scene is specifically constructed around the comedy or tension of anachronism (the Chapter Spec names any such scene, ...)". `guardrail-plain-language.md:259` element 22-3 blocks modern slang with no such exception.
- To close: state the exception at element 22-3, or remove it from P29-7.

## NEW findings

None seen.

## Note (not counted)

- The label "Voice Signature", which SK18-F04 removed from the tier guardrail and the gate law, still stands at `agents/area-maker.md:174`, `agents/continuity-checker.md:345` and `canon-manifest/dependency-graph.json:467`. The finding did not cite these places; it steers nothing.
- SK18 observations I-1 to I-6 were unscored and are not counted.

## BY-RULING

- SK19-F09 | BY-RULING | D40 (PS19-Q4: no renumbering). The "Part Spec" wording slip in the same finding is fixed.

## CLOSED

### SK16
- SK16-F01 | CLOSED (line 559 cites Part 14 Area 6.1 and Part 12 Area 7.2, star system scale)
- SK16-F02 | CLOSED (Area 9.2 catch-all; Part 10 S5 clause; D49, D106)
- SK16-F03 | CLOSED
- SK16-F04 | CLOSED (P30-L1 through P30-L9)
- SK16-F05 | CLOSED
- SK16-F06 | CLOSED (Rule 19.2 lists CREATE CHAPTER and REVISE CHAPTER; whole-built cases added)
- SK16-F07 | CLOSED (D48)
- SK16-F08 | CLOSED (ALCA AL-10)
- SK16-F09 | CLOSED (D43: exception kept, both guardrails say so)
- SK16-F10 | CLOSED (skill and naming guardrail now agree on prong 3)
- SK16-F11 | CLOSED
- SK16-F12 | CLOSED ("three or four in all")
- SK16-F13 | CLOSED
- SK16-F14 | CLOSED
- SK16-F15 | CLOSED
- SK16-F16 | CLOSED (Part 28 Area rows carry their edges)
- SK16-F17 | CLOSED
- SK16-F18 | CLOSED
- SK16-F20 | CLOSED
- SK16-F21 | CLOSED
- SK16-F22 | CLOSED (seven rows in skill and guardrail)
- SK16-F23 | CLOSED
- SK16-F24 | CLOSED
- SK16-F25 | CLOSED
- SK16-F26 | CLOSED
- SK16-F27 | CLOSED

### SK17
- SK17-F01 | CLOSED
- SK17-F02 | CLOSED (no legacy gate name left in skills)
- SK17-F03 | CLOSED
- SK17-F05 | CLOSED
- SK17-F07 | CLOSED
- SK17-F08 | CLOSED (Rules 5.3.5 and 6.3.4a scope the derived wording)
- SK17-F09 | CLOSED (Check #4)
- SK17-F10 | CLOSED
- SK17-F11 | CLOSED (gate law line 25 and the agent files)
- SK17-F12 | CLOSED
- SK17-F13 | CLOSED (D47)
- SK17-F14 | CLOSED
- SK17-F15 | CLOSED

### SK18
- SK18-F01 | CLOSED
- SK18-F02 | CLOSED
- SK18-F03 | CLOSED
- SK18-F04 | CLOSED (see note)
- SK18-F05 | CLOSED
- SK18-F06 | CLOSED (Area 1 SOFT; Areas 2, 5, 7 HARD)
- SK18-F07 | CLOSED
- SK18-F08 | CLOSED
- SK18-F09 | CLOSED
- SK18-F11 | CLOSED (D44: "required" dropped)

### SK19
- SK19-F01 | CLOSED (Part 38, spec guardrail and registry carry C-44)
- SK19-F02 | CLOSED (D5)
- SK19-F03 | CLOSED
- SK19-F04 | CLOSED
- SK19-F05 | CLOSED (line counts match; Part 38 has no Area cross-reference tables)
- SK19-F06 | CLOSED
- SK19-F07 | CLOSED
- SK19-F08 | CLOSED
- SK19-F10 | CLOSED
- SK19-F11 | CLOSED
