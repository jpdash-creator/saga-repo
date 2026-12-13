# /run-canon-audit 2026-12-13 : instance SK06 log

- Instance: SK06
- Lane: CCIA and ALCA rule-facing (protocol section A, skill instances)
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only; this log is the only file written
- File group (each SKILL.md read in full, with its rows in `canon-manifest/skill-index.json`):
  1. `.claude/skills/cultivation-power-and-lifespan-law/SKILL.md` (Part 3)
  2. `.claude/skills/cultivation-affinity-heart-and-soul-law/SKILL.md` (Part 4)
- Special duty: AL-6, the ladder of Part 3 against the forbidden realm list.
- Manifest rows: checked by targeted reads and Grep (titles, anchor sample, line_count of every Area row, a sample of `related` edges against the skills' cross-reference tables), per protocol change 3; not an unread-file finding.
- Guardrails read: `_index.md`, canon-scorecard, ccia, alca, consolidated-skill-reading, domain-ownership, prohibited-creative-acts.

READ IN FULL: .claude/skills/cultivation-power-and-lifespan-law/SKILL.md (2617 lines)
READ IN FULL: .claude/skills/cultivation-affinity-heart-and-soul-law/SKILL.md (1069 lines)

## Checks with no finding

- AL-6: no forbidden realm term in either file (one hit, Part 3 line 232, "nascent Core", is the plain adjective).
- Frontmatter name equals folder name; descriptions match the Parts. Area numbering 1 to 21 and 1 to 3 whole, no gap or duplicate.
- Relative Power grids, step sizes, realm entries and summary tables of Part 3 agree with each other. Part 4: 50 affinity types counted (15+8+6+2+11+4+4), every type has a cue row.
- Manifest: 21 and 3 Areas; every Area line_count matches the skill (last Area of each runs to end of file); titles match; `related` edges mirror the two cross-reference tables (sample).
- Cross-Part citations: spread verified by Grep or targeted read, about 70 distinct targets for Part 3 (of roughly 120) and about 40 for Part 4 (of roughly 50), in Parts 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 24, 25, 28, 29, 30, 31, 36, 39, 40, 44. The rest not verified.

## Findings (Critical 0, Major 2, Minor 9, Info 3)

### SK06-F01 | Major | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2599 (Area 21.8, Part 19 row)
- Evidence: "rival cultivation realm must be within one Major Realm tier of the hero's ... a Five-Tier gap violates the law"
- Wrong: Part 19 Rule 19.2.1.3 (character-side-character-law line 168) says only that a rival needs areas of genuine superiority. It sets no realm limit; Grep of Part 19 finds no "Major Realm" or "Five-Tier". The row invents a constraint an agent could enforce.

### SK06-F02 | Major | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2580 (Area 21.8, Part 12 row)
- Evidence: "Part 12's one-Tier-above activation rule during breakthrough state (Part 12, Area 4.2)"
- Wrong: Part 12 Area 4.2 (energy-relics-and-artifacts-law lines 289 to 301) has no breakthrough-state rule; one Tier above is simply "Risky", and no such rule was found elsewhere in Part 12. Broken reference.

### SK06-F03 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:1991 (Area 15.5, Grade 5); also at 1763, 1767 (Area 13.4)
- Evidence: "If the Core is at risk, Core-grade or Divine Liquid CPM is the only resource capable of stabilizing"
- Wrong: Area 18.2 (line 2222) and Part 11 Area 8.2 make Divine Liquid lethal below Divine Transformation, which every Core cultivator is. 13.4 likewise sends Divine Liquid or Shards to meridian damage with no realm limit (Shards have no safe grade in Mortal Tier 2, Part 11 Rule 7.3.1). Minor: Core and Divine resources are far outside Phase 1.

### SK06-F04 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:234 (Area 1.4) against 2138 (Area 17.2)
- Evidence: "the only way to meaningfully harm a cultivator is to target the Core directly" / "enemies cannot target the energy source"
- Wrong: two statements about a Core Solidification cultivator that cannot both be applied.

### SK06-F05 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2097 (Area 16.6)
- Evidence: "can raise the cultivator up to a 3-minor-step gap below the opponent and never across it"
- Wrong: a 3-step gap is already decisive (Area 7.2). If the surge can never bring the user closer than 3 below, it changes no collision result, yet the same bullet implies it closes gaps under 3 ("a gap of 3 or more minor steps is not closed"). An agent cannot tell what the surge does. Rule 7.5.7 "the greater of a surge and a limit break counts" inherits the doubt.

### SK06-F06 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:1347 (Area 7.1, Unit note)
- Evidence: "Only the 3-Level Rule and a hero's Combat Level Advantage count minor steps."
- Wrong: Rule 7.5.3 also counts the limit break lift in minor steps (and Areas 7.2 and 14.5 give modifiers as minor steps). Stale after Area 7.5 was added.

### SK06-F07 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2053 (Area 16.3)
- Evidence: "a Major Realm apart (17.3) or 3 levels (3 minor steps) or more apart inside one Realm"
- Wrong: Area 7.1 Step 2 and 7.2 apply the 3-Level Rule across a Cultivation Realm boundary too; this wording drops that case.

### SK06-F08 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2500 (Area 21.3; rows 2496 to 2500)
- Evidence: "Qi detection within ~2 m" (Senior), "within 10 m" (Warrior), "within 50 m" (Monarch)
- Wrong: Part 14 Area 4.1 (worlds-distance-law lines 388 to 392) gives Maximum Passive Awareness of about 20 m, 100 m, 500 m, 1 km and 5 km for the same realms. 21.1 calls 21.3 passive and says only active soul sense is larger. Which passive range applies is not decidable.

### SK06-F09 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-power-and-lifespan-law/SKILL.md:2588; also at 2589, 2600
- Evidence: "a Core Realm cultivator personally remembers several thousand years (Area 2: Absolute God about 5,000, Core Formation about 10,000)"
- Wrong: Absolute God is Xiantian, not Core; Core lifespans in Area 2.2 run 10,000 to 50,000.

### SK06-F10 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-affinity-heart-and-soul-law/SKILL.md:972 (Area 3.7)
- Evidence: "They fight at degraded access efficiency permanently"
- Wrong: the same Area (line 978) says the damage heals by rediscovering the will architecture. The same list also does not say whether "Heart damage" and "the Broken Heart" are one state (3.3 names one damage state) or two ("In extreme cases").

### SK06-F11 | Minor | category 1 | STRUCTURAL: yes
- File: cultivation-affinity-heart-and-soul-law/SKILL.md:1036 (Cross-Part Dependencies, Part 6 row)
- Evidence: "Heart's pressure-performance influence (Part 4, Area 3.5–3.8) governs the Heart-influenced success rate modifiers"
- Wrong: Areas 3.5 to 3.8 are cultivation and soul interaction, damage and narration; the pressure behaviour is in Area 3.3 (and 3.1), which Part 6 line 153 itself cites.

### SK06-F12 | Info
- cultivation-power-and-lifespan-law/SKILL.md:1081: "(Rule 1.2.1)", also 1087, 1090, 1098; there is no Rule 1.2.1, only Area 1.2.1. The target is findable.

### SK06-F13 | Info
- cultivation-power-and-lifespan-law/SKILL.md:185 and affinity skill line 565: "affinity and sovereignty" set actual power, but neither Part defines "sovereignty" (Part 42 Area 6.5 holds a sovereignty ladder tied to Level 8 and 9).

### SK06-F14 | Info
- cultivation-power-and-lifespan-law/SKILL.md:2595: "when Core Formation achieves space flight", while Part 15 Area 4.2 gives True God space flight.
