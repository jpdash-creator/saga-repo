# /run-canon-audit 2026-12-13 · Instance SK09 log

- **Instance:** SK09
- **Lane:** CCIA and ALCA rule-facing (base protocol section A, skill instance)
- **Category:** 1 (Skills)
- **Date:** 2026-12-13
- **Mode:** read-only. The only file written is this log.
- **File group (from the header of the first run's SK09 log):**
  1. `E:\Code\saga-repo\.claude\skills\energy-substance-law\SKILL.md` (Part 11; area_count 14)
  2. `E:\Code\saga-repo\.claude\skills\energy-relics-and-artifacts-law\SKILL.md` (Part 12; area_count 17)
  3. `E:\Code\saga-repo\.claude\skills\character-monster-law\SKILL.md` (Part 40; area_count 15)
- **Protocols read:** `.claude/temp/audit2-protocol.md`; base protocol `2026-12-12_run-canon-audit_00-protocol.md`. Nothing of the first run's findings was read (header only).
- **Guardrails read:** `_index.md`, canon-scorecard, ccia, alca, consolidated-skill-reading, domain-ownership, prohibited-creative-acts.

## Coverage

- READ IN FULL: `.claude/skills/energy-substance-law/SKILL.md` (1476 lines)
- READ IN FULL: `.claude/skills/energy-relics-and-artifacts-law/SKILL.md` (1103 lines)
- READ IN FULL: `.claude/skills/character-monster-law/SKILL.md` (514 lines)
- NOT READ: none.
- AL-6: forbidden realm vocabulary grep, 0 hits in the three files.
- Frontmatter name equals folder name, description fits, Area numbering has no gap or duplicate in all three.
- AL-9: `skill-index.json` checked by targeted reads and Grep (change 3 of the second-run protocol), not edge by edge. part, title, output_path, area_count and Area titles match for all three; anchors seen match; line_count matches all 14 Part 11 rows, 4 sampled Part 12 rows and the Part 40 rows seen (within the one-line end convention). `related` edges sampled (Part 11 Area 1, Part 40 Area 1) agree with the skills' Appendix A. `dependency-graph.json` and `domain-map.json` entries for these Parts checked by Grep: consistent. No manifest finding.
- Cross-references: every numbered Rule or Law cited from another Part was found (Part 28 "Rule 20.2/20.3/20.4" point at Areas 20.2 to 20.4, the repo-wide form, not reported), plus a wide spread of cited Areas in Parts 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16, 18, 21, 22, 23, 24, 25, 30, 31, 32, 37. Broken or wrong pointers are F10 to F13 and F19 below. Not exhaustive for plain Area citations.

## Findings

### Major

**SK09-F01** · Major · cat 1 · `energy-substance-law/SKILL.md:265` against `:1146` · STRUCTURAL: yes
- Evidence: "Creating a Core from Shards requires Core Realm cultivation" / "Shard-to-Core: Core Solidification minimum".
- Wrong: Area 2.4 lets any Core Realm cultivator make a Core from Shards; Rule 12.5.3.2 bars Core Formation and Core Assimilation. An agent can write a lawful-looking scene that breaks the other rule.

**SK09-F02** · Major · cat 1 · `energy-substance-law/SKILL.md:993` against `:463` (also `:524`, `:288`) · STRUCTURAL: yes
- Evidence: "Exceptional-lineage or ancient beasts at any of these levels" / "are tuned to the same Summit Realm as Grade 9 of their state".
- Wrong: Area 11.1 lets a Core Formation beast yield a Rare or higher Core. Rule 4.3.3 tunes every such Core to the Divine Sea Realm, above Grade 9. Area 4.5.4 also gives "Xiantian-level energy" as the typical source of a Rare specimen. An agent cannot tell what a Rare beast Core from a low beast holds or who can safely use it.

**SK09-F03** · Major · cat 1 · `energy-relics-and-artifacts-law/SKILL.md:503-507` against `:678-694` · STRUCTURAL: yes
- Evidence: "Compound | Sect grounds ... | Tier 1–2 boundary | ... | Shard/Core steady supply" / "Core substance (all grades) | Tier 3 containment object minimum".
- Wrong: Area 9.1 says an array that holds a substance needs that substance's Tier (Shard: Tier 2, Core: Tier 3). The 7.2.1 table feeds Shards to a Tier 1 Chamber array, Cores to a Tier 1–2 Compound array and to Tier 2–3 Regional arrays.

**SK09-F04** · Major · cat 1 · `energy-relics-and-artifacts-law/SKILL.md:632` against `:635` · STRUCTURAL: yes
- Evidence: "Shattering and fragmentation repair need Tier 3 minimum" / "Soul Erosion and Fragmentation Healing: Addressed by Tier 2–3 soul healing artifacts".
- Wrong: fragmentation repair is given two minimum Tiers three lines apart.

### Minor

**SK09-F05** · Minor · `energy-substance-law/SKILL.md:328` against `:270` · STRUCTURAL: yes
- Evidence: "Divine Liquid is the only substance that passively enriches lower-state substances" / "A Core of Grade 4 or higher ... will ... spontaneously upgrade lower-state substances".
- Wrong: direct contradiction (Area 4.1 also lists proximity to higher-grade substances as an upgrade route).

**SK09-F06** · Minor · `character-monster-law/SKILL.md:81` and `:177` against `:226` · STRUCTURAL: yes
- Evidence: "Every Kind records the twelve traits below as its Baseline (B)" / Tier C Kind: "Kind Registry row with the same six-trait behaviour line".
- Wrong: a Tier C or D Kind without a file holds six traits or one line, not twelve (Part 37 line 1857 follows the table). Minor, not Major, because the schema an agent writes from is clear.

**SK09-F07** · Minor · `energy-substance-law/SKILL.md:67` against `:310` · STRUCTURAL: yes
- Evidence: "Divine Liquid ... produced only by Divine Sea Realm residence ..., by the death of a Heaven Treading or above cultivator, or by cosmological-scale energy events".
- Wrong: Area 2.5 adds a fourth source (ancient ley line sites of tens of thousands of years) that the "only" list leaves out.

**SK09-F08** · Minor · `energy-substance-law/SKILL.md:751` against `:772` · STRUCTURAL: yes
- Evidence: "Resonance reinforcement is possible if both are same affinity (same-affinity synergy — see Rule 7.6.2)" / "sequentially (not simultaneously)".
- Wrong: the concurrent-absorption row borrows a benefit from a rule that applies only to sequential absorption.

**SK09-F09** · Minor · `energy-substance-law/SKILL.md:949` against `:937` · STRUCTURAL: yes
- Evidence: "maintained by embedded Core substances rather than by any individual cultivator's active attention" / "A technique cannot be entirely external-powered".
- Wrong: 10.3 allows an indefinitely running Core-backed technique with no cultivator; 10.2 always requires some personal cost.

**SK09-F10** · Minor · `energy-substance-law/SKILL.md:659` (also cultivation-power-and-lifespan-law:2574, society-civilization-law:1159 and :1264) · STRUCTURAL: yes
- Evidence: "Principle P11-6 (Area 6.1): no energy substance can force a cultivator past a realm boundary".
- Wrong: no principle is labelled P11-6 (or P11-anything) in Area 6.1 or anywhere in Part 11.

**SK09-F11** · Minor · `energy-substance-law/SKILL.md:1444` · STRUCTURAL: yes
- Evidence: "small Passive Zones extend ~1–5 km; Vortex Zones extend to ~100 km scale" (attributed to Part 14).
- Wrong: Part 14 holds no Formation Zone radii or fringe values; its Area 15.1 (worlds-distance-law:866) says the field extends to the boundary Part 13 sets.

**SK09-F12** · Minor · `energy-substance-law/SKILL.md:1442` · STRUCTURAL: yes
- Evidence: "The CPM grade access table (Part 31, Area 9.2) maps each CI Technology level".
- Wrong: that table is Part 31 Area 9.1 (with Rule 9.1.1); Area 9.2 is the Energy Technology level table.

**SK09-F13** · Minor · `energy-relics-and-artifacts-law/SKILL.md:1066` · STRUCTURAL: yes
- Evidence: "Part 12 Area 7, Tier 4 arrays classified as \"Sacred Ground Approximation\"".
- Wrong: Area 7 has no such class; the term is Part 31's (synergy-cultivation-technology-law:125).

**SK09-F14** · Minor · `energy-relics-and-artifacts-law/SKILL.md:556` (also `:506`) · STRUCTURAL: yes
- Evidence: "cannot elevate ambient energy beyond one class higher than its Tier supports. A Tier 1 formation array can achieve Class 2–3".
- Wrong: "one class higher than its Tier supports" cannot be applied; the 7.2.1 Regional row (Tier 2–3, Class 6) also exceeds the Tier 2 limit of Class 4–5 given here.

**SK09-F15** · Minor · `energy-relics-and-artifacts-law/SKILL.md:857` against `:141` · STRUCTURAL: yes
- Evidence: "Primordial objects do not conform to the Tier classification system" / "Tier 5 — Primordial Grade".
- Wrong: the Origin Class text contradicts the Tier list (and Area 2.1's CPM material line for Tier 5).

**SK09-F16** · Minor · `energy-relics-and-artifacts-law/SKILL.md:698` · STRUCTURAL: yes
- Evidence: "Core substance-grade base materials (Tier 3 minimum)".
- Wrong: the Divine Liquid vessel must be a Tier 4 relic (line 680), and Area 3.3 gives Tier 4 a higher minimum base material; which governs is not said.

**SK09-F17** · Minor · `energy-relics-and-artifacts-law/SKILL.md:607` · STRUCTURAL: yes
- Evidence: "that results in Core Solidification-class catastrophic failure may be beyond Tier 4 artifact repair".
- Wrong: garbled sentence; the injury meant cannot be identified.

**SK09-F18** · Minor · `energy-relics-and-artifacts-law/SKILL.md:180` · STRUCTURAL: yes
- Evidence: "Tier 1 requires at minimum a Mortal Tier 2 Champion cultivator; Tier 3 requires Core Realm; Tier 4 requires Divine Realm".
- Wrong: the Tier 2 inscriber requirement is missing.

**SK09-F19** · Minor · `character-monster-law/SKILL.md:54` (also character-what-is-a-character-law:534 and :537; Part 12 as a whole) · STRUCTURAL: yes
- Evidence: "A Formation Spirit or a Relic Intelligence | Part 12; Part 16 Area 12.2"; Part 16: "Part 12 primary governance".
- Wrong: Part 16 makes Part 12 the primary authority, and Part 12 has no rule or mention of either being.

**SK09-F20** · Minor · `character-monster-law/SKILL.md:159` (also ledger-schema-law:1175) · STRUCTURAL: yes
- Evidence: "The Kind's or Individual's own entry (its Section 3 ...) holds the defining block".
- Wrong: a Tier C or D Individual has no file and no Section 3, and the Tier C table columns carry no ability, although Part 40 Rule 40.6.1.1 (line 226) puts "its one distinct ability" in that entry. A move's defining block has no stated home.

**SK09-F21** · Minor · `energy-substance-law/SKILL.md:11` (also energy-relics-and-artifacts-law:11, character-monster-law:11) · STRUCTURAL: yes
- Evidence: "Governing Canon Parts Cross-Reference: Parts 2, 3, 4, ... 37, 40".
- Wrong: the lists leave out cited Parts: Part 11 omits 42 (line 974); Part 12 omits 26 and 42 (lines 1081, 165); Part 40 omits 10 and 21 (lines 55, 57).

### Info

- **SK09-I01** · Part 12 lines 282-283: the Activation Ceiling and the Realm Ceiling both cite Part 3 Area 16.5.3 and are hard to tell apart.
- **SK09-I02** · Part 11 line 297 ("two or more Major Realms below") against the Area 8.2 Core row (any bystander below threshold takes immediate severe harm): a bystander one Major Realm below is read two ways in emphasis.
- **SK09-I03** · Part 12 line 121 (Tier 3 spatial: "mountain ranges") against line 378 ("mountain valley to small city"): different upper scale.

## FOR ANOTHER INSTANCE

- Part 3 Area 18.4 (cultivation-power-and-lifespan-law:2278) "allows parallel absorption pathways" reads against Part 11 Rule 7.6.1 (two substances cannot safely be absorbed at once).
- Part 37 line 1175: the Tier C monster Individual table has no ability column (see F20).

## Counts

Critical 0 · Major 4 · Minor 17 · Info 3. Files 3 of 3 read in full.
