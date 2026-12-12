# /run-canon-audit 2026-12-12: instance CM01 log

- Instance: CM01
- Lane: CCIA with AL-9, and the CCIA docs-page check
- Category: 3 (Canon manifest and docs)
- Date: 2026-12-12
- Mode: read-only audit. The only file written is this log.
- File group (under E:\Code\saga-repo\.claude\):
  - canon-manifest\dependency-graph.json (read in full)
  - canon-manifest\domain-map.json (read in full)
  - canon-manifest\ledger-architecture-map.json (read in full)
  - canon-manifest\skill-index.json (top-level structure only, by Grep, per protocol section C; plus targeted ranges listed under READ IN FULL)
  - docs\index.html (read in full)
- Lane guardrails read: guardrails/_index.md, guardrails/audit/guardrail-canon-scorecard.md, guardrails/audit/guardrail-ccia.md, guardrails/audit/guardrail-forced-read-discipline.md, guardrails/authority/guardrail-prohibited-creative-acts.md, guardrails/authority/guardrail-domain-ownership.md, and for cross-checks guardrails/authority/guardrail-authority-tier-system.md, guardrails/commands/guardrail-command-law.md (command table lines 130-180), guardrails/authority/guardrail-consolidated-skill-reading.md (lines 38-57).

## Method

- Disk inventory by Glob: skills 44 folders (`**/SKILL.md` = 44), commands 48 files, agents 5 files, ledger folders 22 (22 `ledger-*/_index.md`). Glob patterns of the form `*/x` return nothing in this tool; `**/` patterns were used. Grep globs that put a sub-path inside braces (for example `{a/x.json,b/y.html}` or `{dir1,dir2}/SKILL.md`) also match nothing and silently give a false negative (one early result, "Heavenly Scale Grade" absent from three skills, was disproved by a direct read of Part 11 line 453). Every negative result that this report relies on (AL-6 vocabulary, "Part 1 Area" in guardrails and skills, "NSA" and "entity registry", "lifespan" in the domain map, "Cultivation Axis" in the manifest) was run with a plain file path, a plain `**/name` glob, or a brace glob without a sub-path (which works: the "Cultivation Axis" search returned a hit in the same call).
- Dependency graph: 324 edges (324 `dependent_part`, 324 `nsa_note`), 2,271 lines, all read. Every Part number is in 1..45. Every top-level Area cited in an edge topic is within the target Part's `area_count` (checked edge by edge in the read). Sub-Area citations spot-checked by Grep: Part 31 Area 21.14 (21.14.1 present), Part 14 Area 5.3 ("5.3 Technology Weapon / Effect Range"), Part 25 Area 29.2, Part 4 Area 1.4 ("1.4 Affinity Talent and Access Rules"), Part 6 Area 3.7 (cited from Part 44), Part 37 Areas 2.1 to 2.10 and 3.8 to 3.12 (Registry and template list), Part 12 Rule 2.2.3, Part 37 Thresholds C-1..C-3, M-1..M-3, L-1, L-2, F-1, V-1, D-1, O-1..O-6. Citations to Part 1 and Part 34 Areas cannot be verified: neither Part has a skill (see F06).
- Skill-index: the top-level structure only, by Grep of `skill_id`, `part`, `title`, `domain`, `output_path`, `area_count` and `canon_version` lines, plus `^## Area ` counts per skill compared with `area_count`.

## Verified clean (no finding)

- Skill folders to skill-index rows: 44 folders, 44 `skill_id` rows, one each, no extra, no missing. Every `output_path` is `.claude/skills/<its own skill_id>/SKILL.md` and exists. `reference-military-organization-and-rank` is the one `part: null` row (`consolidated: false`, `reference_only: true`, area_count 0) and the consolidated-skill-reading guardrail calls it non-canon, so no domain-map or graph row is owed.
- Domain map: 45 rows, Parts 1 to 45 each exactly once; each of the 43 Part skills (Parts 2-33, 35-45) has exactly one row. Authority tiers for Parts 2 to 33 and 35 to 45 agree with `guardrail-authority-tier-system.md` (Tier 0: 28, 29, 36, 39; the rest Tier 1). Skill-index `domain` groups agree with folder prefixes for 43 of 44 rows (exception: F13).
- area_count against `^## Area ` headings: 41 equal. Part 2 (10 vs 13 headings) and Part 37 (7 vs 8) differ only by placeholder headings inside fenced template examples (Part 2 lines 969, 1052, 1065; Part 37 line 2167), not real Areas. Part 42 differs for real (F05).
- Ledger architecture map: 22 folder rows equal the 22 `ledger-*` folders on disk and the 22 rows of the Part 37 Area 4 Ledger Folder Registry (`ledger-schema-law/SKILL.md` lines 2224-2247), and each row's `template_source` Area equals the registry's Schema column. The map's order matches "the eighteenth ... twenty-second" statements in domain-map.json:228.
- Domain-map spot checks against skills: Part 37 threshold list and "22 folders" ✓; Part 39 "291" (9 hits) ✓; Part 45 "fourteen readings / fifteen situations" ✓; Part 41 Orvil as the third weekday ✓ (`worlds-calendar-law/SKILL.md:3, :19, :77`; matches docs/index.html:1293 and :896).
- AL-6: no forbidden realm term in dependency-graph.json, domain-map.json, ledger-architecture-map.json, skill-index.json or docs/index.html (Grep of all ten terms, no match).
- Docs page: every C-number badge (39 commands) matches `guardrail-command-law.md` lines 134-174; the seven commands the law leaves without a code (`/new-character`, `/character-behavior`, `/compile-novel-md`, `/restore-archive`, `/find`, `/timeline`, `/threads`; command-law lines 176-177) are carded without a number. The four agent cards' model, effort, tools and memory lines equal the frontmatter of `agents/outline-planner.md`, `area-maker.md`, `continuity-checker.md` and `area-scorer.md`. Scripts and flags named on cards exist: `saga_image_creator.py phase|section` with `--phase --section --name --prompt --mode`, `reset_story.py` with `--dry-run --keep-specs --keep-agent-memory --ledgers-only`, `chapter_builder.py` with `--overwrite`. `/run-canon-audit` card matches `run-canon-audit.md` lines 28-72. Page nav anchors all have sections.

## Findings

CM01-F01 | Major | Cat 3 | .claude/canon-manifest/dependency-graph.json:122-124
- Evidence: `"dependent_part": 8, "authority_part": 33, "topic": "Type 8 domain levels are weapon tier source"` (HARD).
- Wrong: the edge makes Part 8 depend on Part 33 for the weapon tier source. The same graph holds the opposite HARD edge at :577-579 (`"dependent_part": 33, "authority_part": 8`, "Weapon tier source is Part 8 Type 8 domain levels"); domain-map.json:54 gives Part 8 "weapon tier source"; `technology-weapon-law/SKILL.md:17` says "Part 8's Type 8 Military & Defense Technology domain is the authoritative source for weapon tier assignments". So the symbolic layer holds a HARD cycle 8 <-> 33 and two contradictory authority claims, and the forced-read guardrail makes that layer prevail over inference. Major, not Critical: the correct edge, the domain map and both skills agree on the direction.
- STRUCTURAL: yes (manifest edit)

CM01-F02 | Major | Cat 3 | .claude/canon-manifest/domain-map.json:72
- Evidence: `"CPM Grade 1–20, energy resource types, Heavenly Scale Grade 1–17"` (Part 11 entry).
- Wrong, two parts. (a) Numbers: Part 11 has fourteen levels per state (Grades 1 to 9, then Rare, Epic, Legendary, Ancient, Mythic; `energy-substance-law/SKILL.md:457-459`), and dependency-graph.json:33 itself says "14 levels per state", yet domain-map.json:72 and skill-index.json:1684, :1690, :1696 say "CPM Grade 1–20". (b) Ownership: Heavenly Scale Grade (0 to 17) belongs to Part 3 Area 3.3 (`energy-substance-law/SKILL.md:453`: "Heavenly Scale Grade 0 to 17 (Part 3, Area 3.3)"), but the registry of exclusive authority (`guardrail-domain-ownership.md`) registers it under Part 11 and never names it under Part 3. Linked legacy edges name Part 4 (Affinity, Heart and Soul) as the CPM Grade framework though Part 4 holds none ("CPM Grade" occurs in five skill lines in all: Part 3:2563, Part 4:1057, Part 11:1435, Part 31:82 and 681): dependency-graph.json:19 (3 to 4, "Realm definitions require CPM Grade mappings"), :138 (11 to 4, "Energy resource grades use CPM Grade framework"), :173 (13 to 4, "Energy Field rating maps to CPM Grade"). skill-index.json:382-436 puts the first of these on Part 4's own row, pointing at Part 3 Areas 1 to 10, the opposite direction, and `cultivation-affinity-heart-and-soul-law/SKILL.md:1057` repeats that row.
- Why Major: the domain map is the exclusive-authority registry and it registers the wrong Part for one subject and a wrong range for another. Lower than Critical because Part 11's own text disambiguates both.
- also at: skill-index.json:1684, 1690, 1696, 382-436; dependency-graph.json:19, 138, 173; cultivation-affinity-heart-and-soul-law/SKILL.md:1057.
- STRUCTURAL: yes

CM01-F03 | Minor | Cat 3 | .claude/canon-manifest/skill-index.json:1316 (to :1370)
- Evidence: `"source": "Cultivation realm progression requires soul system definitions"` (ten HARD edges on Part 9 Area 1, each to Part 3 Areas 1 to 10).
- Wrong: the graph records this text once, as Part 3 depending on Part 4 (dependency-graph.json:24-26). The skill-index hangs ten HARD edges with it on Part 9 (Technology Growth Law), and `technology-growth-law/SKILL.md:920` repeats it. Part 9's other fifteen Areas have `related: []`, and the graph holds no edge for Part 9 or Part 10 except the universal Part 1 edge (dependency-graph.json:808-820). The two manifest files disagree on which Parts the edge joins, and Parts 9 and 10 have no true edge in either.
- Why Minor: no ruling depends on it; each Part is read in full.
- STRUCTURAL: yes

CM01-F04 | Minor | Cat 3 | .claude/canon-manifest/domain-map.json:24
- Evidence: `"All cultivation realms, breakthrough conditions, realm classification, realm names"` (Part 3 entry).
- Wrong: the registry text names only realms. The skill's own Domain line (`cultivation-power-and-lifespan-law/SKILL.md:10`) also carries Lifespan Mechanics, Power Density and the Heavenly Scale, Growth Speed, Power Comparison with Limit Break, Damage Tolerance, Qi Reserve and Meridian Architecture. "lifespan" appears nowhere in domain-map.json (Grep, no match), so a subject-first route for lifespan or the Heavenly Scale finds no owner in the registry (see F02).
- Why Minor: skill-index titles route these topics correctly.
- STRUCTURAL: yes

CM01-F05 | Minor | Cat 3 | .claude/canon-manifest/skill-index.json:13410
- Evidence: `"area_count": 15` (Part 42, manual-and-weapon-style-law).
- Wrong: `manual-and-weapon-style-law/SKILL.md` has 16 `## Area` headings; Area 16 "The Cultivation Axis (Canon Amendment 2026-10-16)" (:1445) has no row in the `areas` array (Areas 1 to 15 only). No manifest file mentions the axis: domain-map.json:252 (Part 42 entry) and ledger-architecture-map.json:151 (`ledger-manuals`: "the 79 weapon types, the kingdom stocks of Azure Sky and Gale ...") say nothing of it, although the Manual Ledger now holds the second axis (65 disciplines in the validate output of the run protocol).
- Why Minor: Part 42 is read in full, so the gap hides Area 16 from routing and not from the read.
- also at: domain-map.json:252; ledger-architecture-map.json:151.
- STRUCTURAL: yes

CM01-F06 | Minor | Cat 3 | .claude/canon-manifest/domain-map.json:5 (and :11; dependency-graph.json:761)
- Evidence: `"domain": "Canon Governance and Audit", "authority_part": 1, "authority_tier": 0`.
- Wrong: Parts 1 and 34 are registered at Tier 0 (domain-map.json:5, :11) and 39 graph edges name Part 1 as authority (the universal edge at :761 and 38 more, citing Part 1 Areas 1 to 8, 5.1, 5.4 and 5.5), yet neither Part has a skill, a skill-index row or any document that says where its Areas live: Grep finds "Part 1 Area" in no guardrail and no skill. The tier guardrail (`guardrail-authority-tier-system.md:11-38`) lists exactly Parts 36, 28, 29, 39 and the plain-language guardrail at Tier 0 and places Parts 1 and 34 in neither tier; `guardrails/_index.md:91` says "five distinct layers". The universal edge reads "applies to all Parts 2-34", so Parts 35, 36 and 39 to 45 carry no Part 1 edge. Part 34's "entity registry, CCIA run log" (domain-map.json:12) name no artifact.
- Why Minor: every agent reads the guardrail layer first, so nothing depends on resolving "Part 1 Area N".
- STRUCTURAL: yes

CM01-F07 | Minor | Cat 3 | .claude/docs/index.html:267 (also :277, :378, :373-556)
- Evidence: `<b>4 agents</b> under` ... `<div class="stat"><b>4</b><span>Agents</span></div>`.
- Wrong: `agents/` holds five files. `chapter-editor` (agents/chapter-editor.md: claude-sonnet-5-5, max, Read/Write/Edit/Grep/Glob/SendMessage, memory project) has no card in the Agents section (four cards, at :389, :433, :475, :515); the page names it only inside the `/create-chapter` and `/revise-chapter` cards (:771, :775, :967, :971), and :378 says "one of these four".
- Why Minor: the page steers nothing; the agent file governs.
- STRUCTURAL: no

CM01-F08 | Minor | Cat 3 | .claude/docs/index.html:269 (also :278, :280, :1481, :562)
- Evidence: `scoring. <b>45 slash commands</b> under` (:269) against `<div class="stat"><b>47</b><span>Commands</span>` (:278).
- Wrong: `commands/` holds 48 files; the page gives 45 and 47. `/next-area` (C-4) has no card (the pipeline diagram stands in, with no badge) and `/clean-slate` (C-44) has no card and is named nowhere on the page. The stat "9 Human-only destructive commands" (:280) matches neither the page's own badges (10 distinct commands) nor disk (11 files carry `disable-model-invocation: true`, clean-slate among them). The footer reads "Canon v10.0, last updated 2026-10-05" (:1481) though the page carries text dated 2026-10-07 and 2026-10-19 and the commands changed on 2026-12-11 and 12.
- Why Minor: counts and a date on a hand-kept page; steers nothing.
- STRUCTURAL: no

CM01-F09 | Minor | Cat 3 | .claude/docs/index.html:507 (also :508, :509)
- Evidence: `the count stays 22` (three bullets of the continuity-checker card).
- Wrong: the same card says "Post-Draft 24-check audit" (:500) and the pipeline diagram says "24 checks" (:637); the three bullets keep the Gate 1 count of the time before Checks #23 and #24. The page contradicts itself.
- STRUCTURAL: no

CM01-F10 | Minor | Cat 3 | .claude/docs/index.html:348 (also :836, :896, :831-839, :888-899)
- Evidence: `<code>/start-story</code> drafts Area 1, audits it and prints the full text.`
- Wrong: `start-story.md:15` and `:121` and `next-chapter.md:40` and `:123` make `/create-chapter` (a whole Chapter) the default after the Chapter Spec is confirmed, with `/next-area` only when asked or when Build mode is `by-area`. The First-session card (:348), the `/start-story` card (:896, "proceed exactly as /next-area") and the `/next-chapter` card (:836, "Run /next-area with is_first_area_of_chapter=true") still describe the Area-first path, although the page's own overview (:285-287) says the default is the whole Chapter.
- Why Minor: the command files govern; the page steers nothing.
- STRUCTURAL: no

CM01-F11 | Info | Cat 3 | .claude/canon-manifest/skill-index.json:6884 (also 12468, 12929, 13411, 13998, 14216, 14425)
- Evidence: `"canon_version": "10.0"` on 7 of 44 rows (Parts 39 to 45); for Parts 43 to 45 the key sits after the `areas` array, for Parts 39 to 42 after `area_count`.
- Observation: the other 37 rows and the three other manifest files carry no version or date field. Every value present equals Canon v10.0, so nothing disagrees, but manifest currency cannot be read from the files.
- STRUCTURAL: yes

CM01-F12 | Info | Cat 3 | .claude/canon-manifest/ledger-architecture-map.json:157
- Evidence: `"ledger_folder": "ledger-character-hero, ledger-character-villain, ledger-character-side, ledger-character-monster (Section 14, Evolution Entries)"`
- Observation: the map has 23 rows for 22 folders; the 23rd is a section-level row whose key is not a folder name. It is deliberate (Part 43, added 2026-10-06); a reader that expects one row per folder (registry total "22") would count 23.
- STRUCTURAL: no

CM01-F13 | Info | Cat 3 | .claude/canon-manifest/skill-index.json:13406
- Evidence: `"domain": "cultivation"` on `manual-and-weapon-style-law`.
- Observation: the other 43 rows' `domain` equals the folder-name prefix; here the prefix is `manual-`. `guardrails/_index.md` and the tier guardrail call Part 42 "in the cultivation group", so only the folder name departs.
- STRUCTURAL: no

CM01-F14 | Info | Cat 3 | .claude/canon-manifest/domain-map.json:12
- Evidence: `"Inter-Part relationships, entity registry, CCIA run log, NSA framework"` and `nsa_note` on all 324 edges of dependency-graph.json.
- Observation: "NSA" is never expanded or defined on disk. Outside the manifest it occurs once, as the name of FCIA dimension 12, "NSA (knowledge-graph) Propagation" (`guardrail-fcia.md:14`), with no definition; "entity registry" (Part 34) and "CCIA run log" occur in no guardrail, skill, command or agent file (the four `ledger-schema-law` hits for "entity registry" are the unrelated phrase "per-entity registry"). So `nsa_note` can only be read as a severity word, and Part 34's registry and run log name no artifact.
- STRUCTURAL: no

## Counts

Critical 0 · Major 2 · Minor 8 · Info 4

## READ IN FULL

READ IN FULL: .claude/canon-manifest/dependency-graph.json (2271 lines)
READ IN FULL: .claude/canon-manifest/domain-map.json (272 lines)
READ IN FULL: .claude/canon-manifest/ledger-architecture-map.json (163 lines)
READ IN FULL: .claude/docs/index.html (1496 lines)
skill-index.json (14,437 lines): not in the full-read set by protocol section C. Read by Grep: every `skill_id`, `part`, `title`, `domain`, `output_path`, `area_count`, `canon_version` line and the `^## Area ` count of every skill. Read as ranges: lines 1-40, 364-395, 1298-1330, 1366-1410, 1666-1704, 13404-13434, 14426-14437.

## NOT READ

None of the files assigned for a full read was left unread. skill-index.json rows beyond the ranges above are read by the skill instances (protocol section C).
Not verified, for honesty: the semantic claims of the 324 graph edges were read for Part and Area existence and for the legacy edges (lines 1-750) against the domain map and skills; edges added after the consolidation (Parts 37 to 45) were checked for Area existence only, not each claim; the claim "realm milestones (Area 1.4)" at dependency-graph.json:1825 was checked for the Area's existence (Part 4 Area 1.4 exists) and not for its wording.

## FOR ANOTHER INSTANCE

- SK instance for Part 4 (`cultivation-affinity-heart-and-soul-law`): SKILL.md:1057 (Appendix A) repeats the CPM edge in the direction opposite to dependency-graph.json:19 (see F02).
- SK instance for Part 9 (`technology-growth-law`): SKILL.md:920 repeats "Cultivation realm progression requires soul system definitions" (Part 9 to Part 3), which the graph records as Part 3 to Part 4 (see F03).
- SK instance for Part 42 (`manual-and-weapon-style-law`): 16 Area headings against the manifest's 15 (see F05).
- CG01 (guardrails): `guardrails/_index.md:5` ("all four Starward Saga agents"), `:86-87` ("43 skills in all", "commands C-1 to C-43") and `:95` ("42 in total") disagree with disk (5 agents; 44 skill folders, 43 Parts plus the reference skill; C-44 `/clean-slate` at `guardrail-command-law.md:174`); `guardrail-consolidated-skill-reading.md` line 47 says "beside the 43" and line 48 "not counted among the 42"; the guardrails never say what Parts 1 and 34 are (see F06).
- HC instance for `run-canon-audit.md` (commands): step 1 (line 34) says "five continuity-checker agents in parallel", while this run splits each lane across several instances by disjoint file groups; the docs card repeats the five (docs/index.html:1006), consistent with the command file.
