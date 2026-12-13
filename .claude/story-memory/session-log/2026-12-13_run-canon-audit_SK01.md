# /run-canon-audit 2026-12-13 (second run) — instance SK01 log

- Instance: SK01
- Lane: CCIA and ALCA rule-facing
- Category: 1 (Skills); SK01-F04 is charged to category 3
- Date: 2026-12-13
- File group: `.claude/skills/character-behavioral-synthesis-law/SKILL.md` (Part 39), frontmatter, overview and Areas 1 to 22 (lines 1 to 3190). Area 23 onward belongs to SK02.
- Manifest rows: the Part 39 entry of `canon-manifest/skill-index.json` (from line 71763), Areas 1 to 22, checked by targeted reads and Grep (protocol change 3): top fields, titles, all 22 line_count values, and a sample of `related` edges (Areas 1, 21 and the Area-specific edges of Areas 5 to 22). Not every edge was read; this is by design and is not an unread-file finding.
- Mode: read-only. This log is the only file written.

## Read

READ IN FULL: .claude/skills/character-behavioral-synthesis-law/SKILL.md, lines 1 to 3190 (the SK01 half).

## Checks that passed

- Area numbering 1 to 22 and Layer to Area mapping; per-Layer dimension counts match headings; 288 dimension headings in the file, declared counts sum to 291.
- Manifest titles, anchors sampled, area_count 50, layer_count 36, dimension_count 291; all 22 line_count values match heading-to-heading counts; domain-map authority_part 39; dependency-graph Part 39 entries present.
- AL-6: no forbidden realm term (Grep of the whole file).
- Frontmatter name equals folder; Canon v10.0; Last Updated 2026-12-12.
- Cross-Part citations: about 70 verified by Grep or targeted read in Parts 2, 3, 4, 5, 16, 17, 18, 19, 20, 23, 25, 26, 27, 28, 29, 30, 36, 37, 38, 40, 43, of the citations in the range (spread; general "Part N owns X" sentences for Parts 6, 8, 11, 14, 24, 31 were not opened).

## Findings

### SK01-F01 — Major — category 1 — STRUCTURAL: yes
- `.claude/skills/character-behavioral-synthesis-law/SKILL.md:321` (Rule 39.4.3.1a)
- Evidence: "The row is written once and is not rewritten per appearance."
- Also at: line 234 (Rule 39.3.5.6 item 4, "no agent rewrites the row, except to write a replacement that the checker has ruled"); line 323 ("WHAT THE ROW CARRIES" lists no Current Condition); `.claude/skills/character-side-character-law/SKILL.md:80`.
- Against: `.claude/skills/ledger-schema-law/SKILL.md:1145` (Part 37 Area 2.11): a Tier D row has a Current Condition (L) column and "the Post-Write Ledger Update rewrites it after every Area"; line 1147 and the template at 1150 list it. `guardrail-ledger-update-law.md:15-17` reads it before every Area.
- Wrong: Part 39 (and Part 19) still say the row is never rewritten and omit the column added by the 2026-12-12 amendment. An agent following them would not record a returning Tier D person's wound, state of mind or debt, so it is lost.

### SK01-F02 — Minor — category 1 — STRUCTURAL: yes
- `SKILL.md:1821` (Rule 39.14.1.2)
- Evidence: "Part 29 Rule 29.4.4.4 looks for an authentic-imperfection beat per dialogue scene as a guide."
- Wrong: stale. Part 29 Rule 29.4.4.4 (`narration-dialogue-and-social-interaction-law/SKILL.md:271`) now reads at least a few such beats in an Area that carries speech (three is the guide post), and calls the one-beat guide the earlier one (Canon Amendment 2026-10-08). The guide is information only.

### SK01-F03 — Minor — category 1 — STRUCTURAL: yes
- `SKILL.md:713` (Area 6.3)
- Evidence: "Part 36 Area 9 (Sensory Palette Law) is the quota; L02 is the palette."
- Also at: line 573 ("the standards for how much"), line 578 ("has met the quota").
- Wrong: Part 36 Area 9.1 (`narration-novel-thematic-law/SKILL.md:389`) says it governs sensory detail "as a quality law, not a quota law" with no mandatory sensory floor per Area, save a spec-marked anchor. An agent could apply a sensory quota.

### SK01-F04 — Minor — category 3 — STRUCTURAL: yes
- `.claude/canon-manifest/skill-index.json:74468` (Part 39 Area 22 row)
- Evidence: row's only Area-specific edge is "Area 22 Cross-References: Part 27 Area 4".
- Wrong: the Part 39 Area rows lack edges the skill's own cross-references name. Area 22 lacks Part 23 (skill lines 3065, 3187, Area 15.3); no Part 39 row at all has a `society-affiliation-law` or `society-information-and-secrecy-law` edge (Areas 13, 16, 17, 22 cite Parts 23 and 24). Area 21 lacks Part 17 Area 8 and Part 25 Areas 9 to 11 (line 3055); Area 10 lacks Part 26 Area 10 (line 1333); Area 16 lacks Part 27 Area 4 (line 2289). The pattern: citations written as "Areas N to M", "its Area N" or "Rule N" got no edge.

## FOR ANOTHER INSTANCE

- `character-side-character-law/SKILL.md:80` (Rule on Tier D rows "written once ... not rewritten") conflicts with Part 37 Area 2.11 line 1145; reported here as part of SK01-F01.

## Counts

Critical 0 · Major 1 · Minor 3 · Info 0. Unread in this group: none.
