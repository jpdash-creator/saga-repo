# /run-canon-audit 2026-12-13 (second run) — instance SK05 log

- Instance: SK05
- Lane: CCIA and ALCA rule-facing (section A, skill instances)
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only; this is the only file written by SK05
- File group (each read in full, one SKILL.md per folder under `.claude/skills/`):
  - `synergy-cultivation-technology-law` (Part 31), with its manifest rows in `canon-manifest/skill-index.json`
  - `technology-vehicle-law` (Part 32), with its manifest rows
- skill-index.json: rows checked by targeted reads and Grep (title, anchor, line_count, a sample of `related` edges), not by reading every edge (protocol change 3).

## Guardrail and protocol reads

Both protocols; `_index.md`; canon scorecard; CCIA; ALCA; consolidated-skill-reading; domain-ownership; prohibited-creative-acts. From the first-run SK05 log only the header (above its first `## `) was read; one bare two-word Grep match in it was seen incidentally and not used.

## Files read

READ IN FULL: .claude/skills/synergy-cultivation-technology-law/SKILL.md (1961 lines)
READ IN FULL: .claude/skills/technology-vehicle-law/SKILL.md (953 lines)

## Checks that passed

- AL-9: both Parts: skill_id, part, title, output_path, area_count; all 21 + 17 Area titles, anchors and line_counts match the headings. `related` edges sampled (Part 31 Areas 1-3; Part 32 Areas 1, 14, 15) match the Appendix tables and name existing skills and Areas. domain-map rows for Parts 31 and 32 agree; dependency-graph rows for the two Parts read, no broken edge.
- AL-6: no forbidden realm term in either file.
- AL-3: neither file carries a version line or a stale count.
- Frontmatter name equals folder; descriptions match the Parts. Area numbering has no gap or duplicate.
- Cross-citations: verified by heading or rule Grep in about 25 target skills: all the numbered Rules/Laws cited that I listed (Part 3 1.7.3; 6.4.2, 6.4.3, 8.2.1, 15.11.3, 15.12.2; 4.3.3, 13.4.1; 9.1.1; P14-SG-1; P24-DMP-1; 33.9.1) and most Area citations. Some Part 16/17/19/26/27/29 Area citations were not individually opened.

## Findings

### SK05-F01 — Major — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1295` (also 1317)
Evidence: "Part 22 Area 9.3 — must contain at least one Integrated Practitioner at Model C or above"
Wrong: Part 22 Area 9.3 (`society-faction-law` lines 540-544) sets no such prerequisite. It lists CCT-7 access, Core Formation+ cultivators, Tier 8+ CI Technology and two curricula. Line 1317 also derives a CS%/TS% floor from the non-existent prerequisite.

### SK05-F02 — Major — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1309`
Evidence: "FTR requires Tier 3+ technology and Core Formation+"
Wrong: Part 24 (`society-information-and-secrecy-law:637`) says "Requires CCT-6 (Solarian) minimum" (also line 167, CCT-6 to CCT-11). Tier 3 technology is far below CCT-6, and Part 24 states no Core Formation requirement.

### SK05-F03 — Major — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1308` (also 1280, 1307)
Evidence: "tracked with their integration model in Side Character Profile Section 3 (Power Snapshot)"
Wrong: Part 19 (`character-side-character-law:265`, `:485`) and Part 37 (`ledger-schema-law:420`) say integration type is a Hero Ledger Section 2 field and the side ledger carries none. Line 1307 puts the villain's model in Section 3; line 1314 and Part 18 (`character-villain-law:636`) say Section 2.

### SK05-F04 — Major — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:646`
Evidence: "loses one tier ... begin to degrade within years and become non-functional within decades ... (Part 9, Area 8.2)"
Wrong: Part 9 Area 8.2 (`technology-growth-law:607`) gives one tier above the ceiling "5-10 generations if partially maintained; 2-4 if no maintenance". "Years to decades" is its 4+ tier row (line 610).

### SK05-F05 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:259` (table at 43-51; also 261, 343, 345, 347, 349, 329, 399)
Evidence: "SC-III medium warship ... Crew: 30–150."
Wrong: Area 1.2 gives SC-III crew 6-50. Likewise SWC-4 (SC-IV, 150-600 vs 50-500), VWT-1 (SC-II, 10-60 vs 1-6), VWT-2 to VWT-4, LLV-1, GTV-1.

### SK05-F06 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:329` (also 331, 333, 343)
Evidence: "FTL speed: 50–200× light ... The fastest vessel in a Tier 9 fleet"
Wrong: LLV-2 (331) is 100-500x and VWT-1 (343) 200-1,000x. LLV-3 (333) is "slower than scout" at the same 50-200x.

### SK05-F07 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:763`
Evidence: "±30 AU navigation error per 100 ly"
Wrong: Part 15 Area 14.2 (`worlds-travel-law:682-684`) gives Tier 8 (IS-Band, no beacons) ±100 AU per 100 ly. Part 32 Area 16.2 makes Part 15 authoritative.

### SK05-F08 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:237` (also 93, 301)
Evidence: "System Workers (infrastructure and industrial), and Deep Station Platforms"
Wrong: promised categories have no entry: Deep Station Platforms (Area 3), Hybrid Ground-Atmospheric (Area 2); Area 4's "Void Runners / Explorers / Carriers" names appear nowhere in the body.

### SK05-F09 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/technology-vehicle-law/SKILL.md:926` (mirrored in `canon-manifest/skill-index.json:65096-65156`)
Evidence: "§Areas 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 | HARD | Vehicle CS%/TS% governance (Area 21.12)"
Wrong: the link names Areas 1-10 and omits Area 21, where 21.12 lives.

### SK05-F10 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1305` (against 357, 1232)
Evidence: "CHV-A (Formation-Assisted) corresponds to early Model A synergy — the cultivator's formation energy supplements the vessel"
Wrong: Area 5.1 and 17.2 define Model A as "no energetic or architectural connection"; CHV-A (Part 32 Area 7.3) includes a CPM energy feed.

### SK05-F11 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:176` (against 201, 1136)
Evidence: "comparable to Level 7 technology systems while operating in a Level 5 civilization"
Wrong: two tiers above; Area 3.4 says "up to one tier" and Area 15.2 "Tier N+1".

### SK05-F12 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1297`
Evidence: "New Elite Problem (Part 31 Area 15.2)"
Wrong: 15.2 is "Cultivation as Technology Accelerant"; the new social class is 15.3.

### SK05-F13 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:906`
Evidence: "The three Hybrid Classes (Part 12, Area 5.1; Part 7; Part 8, Area 6.3)"
Wrong: Part 12 Area 5.1 is the eight functional categories (A-H) and holds no Hybrid Class. The classes are Part 7 Area 5.2. Graded Minor, not Major: the same list also names the right sources.

### SK05-F14 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:505` (also 1289; `technology-science-law:880`; `dependency-graph.json:2538`)
Evidence: "Part 31 governs the synergy mechanisms ... (the productivity multipliers and contribution pathways)"
Wrong: Part 31 states no multiplier; the figures are in Part 9 Area 6.6, and Part 10 Area 13.2 (line 771) says the percentages are Part 9 governance. Two claimed owners.

### SK05-F15 — Minor — category 1 — STRUCTURAL: yes
`.claude/skills/synergy-cultivation-technology-law/SKILL.md:1857-1868`
Evidence: "Vehicle / Vessel Category | Typical CS% | Typical TS%"
Wrong: beyond SC-I, SC-II to SC-V rows exist only for CHV craft, so an ordinary technology vehicle of those scales has no range; CHV-E has no row.

### SK05-F16 — Info
`synergy-cultivation-technology-law:1954`: Appendix A, and so every Part 31 manifest row, links only Part 7, though Area 18 names over twenty Parts. It is stated as intended ("one row"), so Info.

### SK05-F17 — Info
`technology-vehicle-law:399`: 50,000 ly at 50,000-200,000x is 3 to 12 months, not "3–10 months".

### SK05-F18 — Info
`synergy-cultivation-technology-law:1305` says CHV-D corresponds to Model C; Part 32 Area 7.2 says "Model C or D" (the same row later says "Model C/D" for the Dawncraft).

## FOR ANOTHER INSTANCE

- `ledger-schema-law` Area 2.10 (lines 1062, 1083): "Vehicle Grade (Part 32)" and an "Aerial / Ground / Aquatic / Space / Hybrid" type list do not exist in Part 32 (which uses band, tier, scale class, config code).
- `character-villain-law:636` says villain Integration type is in Villain Ledger Section 2; I saw no such field named in the Part 37 villain template.

## Result

Read in full 2 of 2. NOT READ: none. Critical 0 · Major 4 · Minor 11 · Info 3.
