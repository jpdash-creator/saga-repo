# /run-canon-audit 2026-12-12 — instance SK01 log

- Instance: SK01
- Lane: CCIA and ALCA rule-facing
- Category: 1 (Skills); one finding is charged to category 3 (see SK01-F03)
- Date: 2026-12-12
- File group: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` (Part 39), lines 1 to 3190 (frontmatter, overview, Areas 1 to 22). Lines 3191 to 7142 belong to SK02.
- Manifest rows: `.claude/canon-manifest/skill-index.json` lines 6873 to 12459 (Part 39 entry); Areas 1 to 22 are lines 6886 to 9342.
- Mode: read-only. This log is the only file written.

## Counts

Critical 0 · Major 0 · Minor 3 · Info 2

## READ IN FULL

READ IN FULL: .claude/skills/character-behavioral-synthesis-law/SKILL.md lines 1 to 3190 (3,190 lines; read in ten chunks)
READ IN FULL: .claude/canon-manifest/skill-index.json lines 6870 to 9348 (Part 39 header fields and the rows of Areas 1 to 22, lines 6873 to 9342, plus the first lines of the Area 23 row)
READ IN FULL: .claude/guardrails/_index.md (138 lines); .claude/guardrails/audit/guardrail-canon-scorecard.md (87); guardrail-ccia.md (40); guardrail-alca.md (67); .claude/guardrails/authority/guardrail-consolidated-skill-reading.md (85); guardrail-domain-ownership.md (33); guardrail-prohibited-creative-acts.md (47)

## NOT READ

none (every file of my group was read from first line to last; lines 3191 to 7142 of the skill belong to SK02 and were only Grepped to verify cross-references)

## Findings

### SK01-F01 — Minor — category 1 — STRUCTURAL: yes
File: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` line 11 (and line 12).
Quote: "**Version:** Canon v10.0 — Last Updated 2026-10-05"
What is wrong (AL-3): the header date predates amendments whose text the same file carries. Line 83 cites "Canon Amendment 2026-10-16"; line 1821 cites "Canon Amendments 2026-10-08 and 2026-10-16"; line 6164 reads "Widened by Part 43 (Character Evolution Law, 2026-10-06)" (also line 6201). The same stale header also affects the "Governing Canon Parts Cross-Reference" on line 12, which lists Parts 2 to 41 and leaves out Part 43, although lines 6164 and 6201 cite it and `dependency-graph.json` lines 2020 and 2096 link Parts 39 and 43 in both directions. Three other skills carry later dates (`narration-content-density-law` line 12, `narration-novel-book-structure-law` line 12 and `spec-story-specification-law` line 10: 2026-10-31), so the date is kept up on amended skills elsewhere. There is no closing audit note in this skill to disagree with the header (no skill carries one by convention; see FOR ANOTHER INSTANCE).
Severity reasoning: harmless to output, stale wording, so Minor.

### SK01-F02 — Minor — category 1 — STRUCTURAL: yes
File: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` line 3065 (Area 22, Layer L18 Boundary); also at line 3187 (Area 22.3 Cross-References).
Quote: "Part 22 owns faction oaths and who may administer them." (line 3187: "Part 22 owns faction oath administration")
What is wrong (CCIA relationship accuracy, AL-2): Part 22 (`society-faction-law`) holds no rule on faction oaths or who administers them. Its one "oath" hit is a family of offences ("breaking an oath, a contract or a trust", SKILL.md line 297); Area 22 "Faction Internal Governance Law" (lines 1072 to 1110) covers governance archetypes, succession and membership only; `domain-map.json` line 138 gives Part 22 "Faction classification, faction CS%/TS% reference ranges, SII". The oath as an affiliation binder sits in Part 23 (`society-affiliation-law` line 934, "Blood Oath Affiliations"). An agent following the L18 boundary looks for faction oath administration in Part 22 and finds nothing, so it would have to guess which Part rules. The same sentence already sends the agreement to Part 23 and the breach to Part 27.
Severity reasoning: the boundary sentence still routes agreements and breach correctly, so no registration is steered wrong; Minor.

### SK01-F03 — Minor — category 3 (the wrong rule is manifest metadata, read under AL-9) — STRUCTURAL: yes
File: `.claude/canon-manifest/skill-index.json`, Part 39 `related` edges; first place lines 6939 to 6961 (Area 1 row), repeated in every Area row 1 to 22 (lines 6886 to 9342) and, by the same template, in the Area rows 23 to 50 (not read by me).
Quote: `"consolidated": "character-what-is-a-character-law", "area": 14` with source "Part 16 owns classification and the young-character bands"
What is wrong: the same block of 17 `related` edges is copied unchanged into every Area row (374 edges across the 22 rows I read; 17 distinct), and four edges name an Area that does not hold what their `source` text says:
1. Part 16 Area 14 is "Narration Standards for Characters"; the young-character bands are Area 16, "Young Character and Child Governance Law" (`character-what-is-a-character-law` SKILL.md line 641), and Part 39 itself cites Part 16 Area 16 (SKILL.md lines 172, 2903, 2913, 3055).
2. Part 17 Area 8 is "Hero Relationships and Faction Architecture", but the source reads "Hero registration and growth-phase conduct" (registration is Area 6 "The Hero Ledger", growth is Area 2).
3. Part 19 Area 6 is "The Side Character Profile", but the source reads "The Depth Spectrum tiers drive Part 39 per-tier registration requirements"; the Depth Spectrum is Part 19 Area 1.2 (`character-side-character-law` SKILL.md line 53), as Part 39 itself says on line 273.
4. Part 27 Area 2 is "Physical Consequences", but the source reads "Part 27 grades consequence ... never sets a CSS grade"; the Consequence Severity Scale is defined in Part 27 Area 1 (`character-consequence-law` SKILL.md lines 48 to 50).
`dependency-graph.json` lines 1053 to 1177 carries the same Part 39 edges at Part level with no Area locator, so only `skill-index.json` has the locator problem. The other 13 edges point at Areas that exist; I judged their locators plausible (Part 20 Area 3 "The Ideology Ledger" for "Part 20 owns ideology" and Part 6 Area 9 "Signature Move Identity Law" for "Part 6 owns Named Moves" are the loosest).
Severity reasoning: every target Area exists (no broken reference) and `guardrail-consolidated-skill-reading.md` has the reader open the whole Part skill anyway, so a wrong locator costs a wasted jump, not a wrong rule; Minor.

### SK01-F04 — Info — category 1 — STRUCTURAL: yes
File: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` line 331 (Rule 39.4.3.2a item 2); also at lines 5951, 5956, 5973 and 6012 (SK02's range).
Quote: "`Tier D code, Area P.S.N.CCC.AA`"
What is wrong (AL-2, a sibling amendment not carried into Part 39): Part 39 writes provenance and Owed-Beat references in the form `Area P.S.N.CCC.AA` and never mentions a Chapter built whole. Canon Amendment 2026-10-07 (`guardrails/_index.md` lines 28 to 33) lets a Chapter be built whole with no Area files, and `spec-story-specification-law` carries it: Rule 2.3.6 (SKILL.md line 366; also line 236) says that for an Area block of a `whole` Chapter the reference is the Chapter reference, `WRITTEN(P.S.P.CCC)`, "because no Area file exists". The Continuity Checker agent likewise writes the Chapter reference only and never prints a reference below the Chapter. So the case Part 39's string cannot be formed for (a Tier D code or an Owed Beat first met in a whole-built Chapter) is covered by Part 38 and the agent, and Part 39 lacks the matching sentence. Part 38 spells the address `P.S.P.CCC.AA` and Part 39 `P.S.N.CCC.AA` (same five positions).
Severity reasoning: the agent layer resolves it and nothing is steered wrong; between Minor and Info, the lower one: Info. (My first draft of this note wrongly said Part 38 was silent on whole-built Chapters; I re-opened Part 38 lines 236 and 363 to 371 and corrected it.)

### SK01-F05 — Info — category 1 — STRUCTURAL: no
File: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` line 2911 (Area 21, Layer L17 Governs).
Quote: "how the intimate register differs from every other"
What is wrong: the Governs sentence names a topic with no dimension in the catalog. L17 has eight dimensions (STAGE, SHOW, COURT, AFFECT, BOND, JEALOUS, APART, END); the Governs sentence omits STAGE and names an "intimate register" that only `B39-L17-AFFECT-01` touches. The Governs lines of L02 (line 571) and L07 (line 1341) are also shorter than their catalogs, so these lines are summaries and nothing steers wrong.

## Checks that passed (no finding)

- Frontmatter `name: character-behavioral-synthesis-law` equals the folder name; description matches what the Part governs (14 Principles, Sovereignty Delineation, 36 Layers across 8 Groups, Checks #20 and #21, N39-1 to N39-16, Amendment Protocol); Tier 0 and Canon v10.0 agree with the body, the manifest and `consolidated-skill-reading.md`.
- Coverage: Area headings 1 to 50 exist exactly once, in order (Grep of `^## Area \d+`); Layer `Lnn` is Area `nn + 4` for all 36; the 8 Group headings match the Layer ranges; Appendix A has A.1 to A.7 (six profiles and "Four Codes"); Appendix B exists; N39-1 to N39-16 are all present (lines 6340 to 6370).
- Numbers: the 18 `Dimensions:` lines of Areas 5 to 22 equal the dimension tables I read (153 in L01 to L18); the whole file sums to 291 with L35's 3 retired (288 live), as Area 3.1, Rule 39.4.1.1, Rule 39.21.1.2 and the manifest say. Appendix B per-dimension option counts for L01 to L18 equal the catalogs (L01 POSTURE, GAIT, HANDS 11, all other 10; L14 DELTA and TRIGGER 10, PHYSICAL and FORBIDDEN 0, STABILITY and WITNESS 6). Appendix B totals reconcile: L01 to L18 = 1,505 options, L19 to L36 = 1,346 options, total 2,851 as line 7136 says; 286 AUTHOR-SPECIFIED slots = 291 - 3 retired - 2 free-text.
- Option numbering: every dimension of L01 to L18 runs 01 to nn then 99, no gap, no duplicate. Rule numbering in Areas 1 to 22 has no gap or duplicate (Rules 39.18.1.0, 39.4.3.1a and 39.4.3.2a are deliberate insertions; Rule 39.18.1.0 points back to Rule 39.3.2.1).
- Rule 39.3.5.4 arithmetic: 24 open Layers + 12 barred = 36; every barred dimension and link named in Rules 39.3.5.4 and 39.3.5.5 exists (L10-NAME-01 to 04, L10-OATH-04/07/08, L25 MOVE/ESCAL/KILL/TARGET, L27 PIS3/PIS5/PIS7, L30 BAND/ANCHOR/PRECOC/BEHIND/CROSS/RETAIN, L24 SESSION/PLACE/BREAK/POST/PLATEAU/RESOURCE/AFFIN/HEART/SENSE, L05-ELIXIR, B39-L32-TYPE-06). Token count 17 to 20 (20 to 23 with three anchors) recomputes. Check #20 element names in the Area 4 Tier D box (20-1 to 20-12, 20-3 retired) equal Area 43's list (lines 6112 to 6123).
- Repetition whose copies agree: the Tier D rules stated in Section 3.5, the Area 4 box, Rule 39.4.3.1a and Rule 39.4.3.2a agree; the "about 100 rows" Tier D split in Rule 39.3.5.6 item 7 equals `character-side-character-law` line 148; Rule 39.4.2.1's "No character at any tier" is expressly narrowed for Tier D in the Area 4 box.
- AL-6: Grep of the whole file (not only my half) for Nascent, Foundation Establishment, Qi Condensation, Golden Core, Spirit Severing, Dao Seeking, Mahayana, Tribulation Transcendence, Eternal Life and Immortal Ascension: 0 hits. "Qi Deviation" (lines 777, 1119) is a real Part 3 term (`cultivation-power-and-lifespan-law` Area 15).
- AL-9 against `skill-index.json` for the Part 39 entry: `skill_id`, `part` 39, `domain` character, `title`, `authority_tier` 0, `output_path` (file exists), `area_count` 50, `layer_count` 36, `dimension_count` 291, `canon_version` "10.0" all agree. For Areas 1 to 22 the `title`, `anchor` (slug of "area-N-title"), `layer` and `dimensions` of every row agree with the skill, and every `line_count` equals the lines from the Area heading to the next Area heading (40, 33, 150, 96, 217, 150, 166, 134, 138, 182, 166, 150, 156, 202, 134, 154, 198, 92, 166, 152, 152, 138). All 17 distinct edge targets (skill and Area) exist; four have the locator problem of SK01-F03. `dependency-graph.json` lists 18 edges where Part 39 depends on another Part (lines 1053 to 1177: Parts 28, 29, 36, 26, 27, 20, 16, 17, 18, 19, 5, 6, 3, 25, 30, 2, 24, 4) and further two-way edges with Parts 36, 29, 37, 38, 40, 41, 42, 43 and 45 (lines 1180 to 2266); their topics agree with the skill; `domain-map.json` lines 218 to 222 ("36 Behavioral Layers L01-L36 and their 291 dimensions ... Gate 1 Checks #20 and #21") agree with the skill.
- Residue: no character name, chapter, or "written Area" claim appears in lines 1 to 3190 (the skill is craft law; the unwritten story state does not touch it).

## Citation verification tally (relationship accuracy)

- Numbered Rules and Thresholds of other Parts cited in lines 1 to 3190: 21 cited, 21 verified to exist and say what is claimed (Part 29 Rules 29.2.1.1b, 29.2.1.1c, 29.2.1.7, 29.2.1.7a, 29.4.4.1, 29.4.4.2, 29.4.4.4; Part 28 Rule 6.2; Part 19 Rules 19.1.2.4, 19.1.2.6, 19.1.2.7, 19.9.2.1; Part 17 Rules 17.8.6 and 17.8.6.7; Part 16 Rules 16.16.2.1 and 16.16.3.1; Part 3 Rules 1.7.1 and 1.7.3; Part 2 Rule 4.3; Part 37 Thresholds C-1 and C-2).
- Area-level and section-level citations of other Parts: 65 cited, 65 verified to exist with a heading of the right subject (Parts 2, 3, 4, 5, 16, 17, 18, 19, 20, 25, 26, 27, 28, 29, 30, 36, 37, 40); semantic mismatch found only in the Part 22 oath claim (SK01-F02). Ownership statements about Parts 8, 11, 14, 23, 24 and 31 were checked by Grep of the subject in the cited skill and hold; Part 21 and Part 24 were accepted from their titles.
- Part 39 internal cross-references into SK02's range: Rules 39.23.1.1 to 39.23.1.5, 39.30.1.1, 39.30.1.2, 39.34.1.1, 39.38.1.1, 39.41.5.2, 39.45.1.3, Standard N39-12, Sections 11.3a, 11.4a and 41.3, Area 43 element list: all exist and say what is claimed.

## FOR ANOTHER INSTANCE

- SK02: `character-behavioral-synthesis-law/SKILL.md` line 6125 (Area 43, Monsters paragraph) ends "the count of 22 checks is unchanged"; Gate 1 now has 24 checks (`guardrails/_index.md` line 86), so the count is stale (AL-3). Lines 5951, 5956, 5973 and 6012 also hold the `Area P.S.N.CCC.AA` form of SK01-F04.
- CG01: `guardrails/audit/guardrail-alca.md` line 36 says the AL ids are cited by "the Parts' closing audit notes", but a Grep for `AL-1`, `AL-3`, `Audit Hook` and `closing audit` finds hits in only 3 of the 44 skills (`ledger-schema-law` 14 hits, `narration-dialogue-and-social-interaction-law` 2, `narration-novel-creative-flexibility-law` 2); Part 39 has no closing audit note.
- The instance that owns Part 36: `narration-novel-thematic-law/SKILL.md` line 11 reads "Last Updated: 2026-10-05", the same date and pattern as SK01-F01; not checked against Part 36's body.
- CM01: the manifest Part-level edges of Part 39 omit the three SOFT edges that `dependency-graph.json` lists (Parts 2, 24 and 4 at lines 1157 to 1177); `skill-index.json` carries only the 17 HARD ones. Probably by design; noted only.
