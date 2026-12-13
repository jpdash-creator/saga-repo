# /run-canon-audit (second run) 2026-12-13 — instance SK08 log

- INSTANCE: SK08
- LANE: CCIA and ALCA rule-facing (section A, skill instance)
- CATEGORY: 1 (Skills)
- DATE: 2026-12-13
- FILE GROUP:
  - `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` (Part 6); its rows in `canon-manifest/skill-index.json`
  - `.claude/skills/manual-and-weapon-style-law/SKILL.md` (Part 42); its rows in `canon-manifest/skill-index.json`
- Special focus: the two Parts must agree on move types, grades, the access table, move counts per manual and the Move-Naming Law.
- Mode: read-only. The only file written is this log. No agent-memory note.

READ IN FULL: .claude/skills/cultivation-move-taxonomy-law/SKILL.md (1415 lines)
READ IN FULL: .claude/skills/manual-and-weapon-style-law/SKILL.md (1547 lines)

## Checks that passed

- Frontmatter `name` equals folder name for both skills.
- AL-6: no forbidden realm term in either file (Grep).
- Special focus: the eight types agree; Part 42 matrix (Rule 42.3.2.2) equals Part 6 Table 4.1 cell for cell; unlock realms agree with the table; all 88 cells of the composition table (Rule 42.2.3.2) re-derived from Rule 42.2.3.1 and correct; move-count ranges consistent with the fixed counts; Move-Naming Law agrees between Part 6 Area 6.2 and Rule 42.12.2.3; School Move Rule 9.1.1 text agrees with Amendment 1.
- Counts: 79 weapon types and 20/19/40 prominence; 4,442 / 4,344 generic manuals; cultivation counts per class (59/48/35/30) and 65 disciplines.
- AL-9: skill-index.json rows for Part 6 (12 Areas) and Part 42 (16 Areas): area_count, titles/anchors, every line_count match the skills. `related` edges sampled (Part 6 Area 1; Part 42 Areas 1 and 16); those sampled name existing skills and Areas. Edges not all read (protocol change 3). dependency-graph.json and domain-map.json Grepped for Parts 6 and 42 and agree. Amendments 2, 3, 4, 5, 6, 7, 8, 10, 11 of Part 42 Area 15 found applied in their target Parts (spot checks).
- Cross-Part citations: roughly 90 targets verified by Grep or targeted read in Parts 3, 4, 5, 7, 11, 12, 14, 16, 17, 18, 24, 25, 26, 27, 28, 30, 33, 35, 37, 41. Not every cited Area-level reference in the two dependency tables was opened (notably Parts 2, 8, 22, 23, 29, 31, 32, 38, 39, 40, 45).

## Findings

### SK08-F01 — Major — category 1 — STRUCTURAL: yes
`manual-and-weapon-style-law/SKILL.md:448` (with :515). Quote: "the student holds a manual of the same weapon type of the next lower grade".
Signature Mortal Tier 2 manuals (min_realm Warrior to Ruler L1 Mid) carry LINK-PRIOR by default (Rule 42.6.6.1), so they require an Elite manual; every Elite manual is Xiantian or Monarch-gated (checked `manuals/elite/KAT.csv`: 14 XT, 2 Monarch), which a Warrior to Ruler cannot be admitted to. The test of Rule 42.11.6.1 is therefore unmeetable by admission for the four Mortal Tier 2 Signature manuals of each kingdom. The 15 institutional hero kit rows (`character-kits.csv` rows 3-18: VRS, VLA, AER, AAL) hold no lower-grade manual; `manual_ledger_query.py` link_prior reports NOT met for them. Also: on the cultivation axis "same weapon type" has no stated reading for a discipline; `eligibility-rules.md:25` says only "an earlier manual of the same weapon", which disagrees with the Part.

### SK08-F02 — Major — category 1 — STRUCTURAL: yes
`cultivation-move-taxonomy-law/SKILL.md:1236`. Quote: "substitute the Effective Force Rating ... computed per the Part 3 Area 21 capability envelope cross-reference".
Part 3 defines no Effective Force Rating and no way to combine SADS maturity with realm (Grep over all skills: the term exists only in Part 6). Part 3 Area 21 gives realm envelopes only. An S-3 against S-1 collision (Bison's innate moves) cannot be computed.

### SK08-F03 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:446`. Quote: "At Divine, Mythic is the only classification that applies meaningfully."
Against :62 ("All eight move types are accessible and fully deployable at the Divine Realm") and Rule 4.2.5 (:660, Divine cultivators keep using Basic to Advanced). Part 3 Area 16.2 (:2033) carries the same sentence.

### SK08-F04 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:135`. Quote: "mastery caps that are slightly below the theoretical maximum for Fusion, Catastrophic, and Mythic moves".
Only Fusion figures are given; the Raw/Iron/Bronze caps for Catastrophic and Mythic are stated nowhere.

### SK08-F05 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:149-154`. Quote: "Iron Heart: Under maximum pressure, Advanced move success rates hold; Elite and Signature see 5% reduction."
No rate for Fusion, Catastrophic or Mythic under Iron Heart, none for Mythic under Blazing or Unbreakable, and no Broken Heart row, although Part 3 Area 16.4 sends the reader here for it ("Broken Heart inverts").

### SK08-F06 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:1279`. Quote: "An S-8 composite is always at least one Type-tier above the highest-Type constituent".
The same rule says a composite that meets Area 10.1 is Type 6, which is below a Catastrophic constituent; and a one-Type bump from Elite yields the identity-bound Signature type.

### SK08-F07 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:1296`. Quote: "*Direct Transmission (Area 7.1.1)*".
Area 7.1 has Methods L-1 to L-5, no 7.1.1 to 7.1.5 (also :1297-1300).

### SK08-F08 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:1215`. Quote: "it heals on the species' biological curve per Part 16 Area 18.5".
Part 16 Area 18.5 (SADS and Cultivation Access Profile) holds no healing curve.

### SK08-F09 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:775`. Quote: "Every new move name passes steps 1, 2 and 5 of Part 28 Area 20.3".
Part 28 Area 20.3 step 6 (originality: no name equal to a widely known published proper name) applies to every new name and is left out.

### SK08-F10 — Minor — STRUCTURAL: yes
`cultivation-move-taxonomy-law:1022`. Quote: "every Named Move ... is rendered with three-layer depth".
Part 28 DP-9 (`narration-novel-creative-flexibility-law:282`) lists more mandatory elements for a full treatment, among them "the opponent's detection, assessment, and response", which Part 6's three layers do not include.

### SK08-F11 — Minor — STRUCTURAL: yes
`manual-and-weapon-style-law:1499` against `cultivation-move-taxonomy-law:90`. Quote: "holds the discipline's affinity at the level of `affinity_req` ... otherwise it is Latent."
Part 6 says a cultivator can use techniques of an affinity not possessed, weakly; Part 42 makes a manual move of that affinity Latent, never executed (Rule 42.13.1.3). Neither Part points at the other.

### SK08-F12 — Minor — STRUCTURAL: yes
`manual-and-weapon-style-law:1146` against :1153. Quote: "the cost class of the highest type that group can use (a Standard or Possible cell)".
AG4's highest Standard or Possible type gives QI-MOD (Signature is Variable); its Elite and Fusion cells are Rare, and the Rule reads Rare only for groups with only Rare cells. The table says QI-HIGH.

### SK08-F13 — Minor — STRUCTURAL: yes
`manual-and-weapon-style-law:880` (also Rules 42.10.5.1 and 42.12.5.1). Quote: "then `Area NN — Title (Ref: P.S.N.CCC.AA)`".
Only the Area form is stated. A Chapter built whole has no Area; Part 37 (:26) and the tool (RE_FIRST_AREA) also accept `Chapter NNN — Title (Ref: P.S.N.CCC)`.

### SK08-F14 — Minor — AL-3 — STRUCTURAL: yes
`manual-and-weapon-style-law:1451` (also :1437, :1422). Quote: "Q11. Approve the Manual Kit pointer line in the hero ledgers (Amendment 4)?"
All eight hero ledgers already carry the line. :1422 still says other skills carry "Parts ... 40 and 41" in their Authority Tier lines; they now read "40 to 45" (history wording with "forty skills").

### SK08-F15 — Info
`manual-and-weapon-style-law:1306-1328` and Appendix A: no row for Parts 24, 27 or 45, which the body cites (:666, :158, :1160) and dependency-graph.json partly records.

### SK08-F16 — Info
`manual-and-weapon-style-law:768-783`: the folder map omits `cultivation/`, `names.json`, `_rename-map/` and `_design-cultivation-axis.md` (each described elsewhere in the Part).

## FOR ANOTHER INSTANCE

- `worlds-distance-law:454-465` (Part 14 Area 4.3): no row for Core Assimilation or Core Solidification, which Part 6 Rule 3.10.1 reads by realm.
- `ledger-schema-law:1837` (Part 37 Area 3.9): the `Entity File` rule allows only a user or group ledger entry; Part 42 Rule 42.12.5.1 writes a CSV path and move_id.
- `ledger-manuals/eligibility-rules.md:25`: LINK-PRIOR reads "an earlier manual", not the next lower grade (see F01).

## Totals

Critical 0, Major 2, Minor 12, Info 2. NOT READ: none.
