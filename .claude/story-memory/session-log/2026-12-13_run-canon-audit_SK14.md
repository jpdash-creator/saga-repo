# /run-canon-audit 2026-12-13 (second run): instance SK14 log

- **Instance:** SK14
- **Lane:** CCIA and ALCA rule-facing
- **Category:** 1 (Skills); manifest findings charged to category 3
- **Date:** 2026-12-13
- **File group:**
  - `skills/society-affiliation-law/SKILL.md` (Part 23) and its rows in `canon-manifest/skill-index.json` (from line 47560)
  - `skills/society-information-and-secrecy-law/SKILL.md` (Part 24) and its rows in `canon-manifest/skill-index.json` (from line 51492)
- **Mode:** read-only; this is the only file written.
- **Note:** per protocol change 3, `skill-index.json` rows were checked by targeted reads and Grep (title, anchor, line_count, a sample of `related` edges), not by reading every edge. This is not an unread-file finding.
- **Guardrails read:** `_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`.

## Coverage

- READ IN FULL: .claude/skills/society-affiliation-law/SKILL.md (1527 lines)
- READ IN FULL: .claude/skills/society-information-and-secrecy-law/SKILL.md (1053 lines)
- AL-6: Grep of both files for the ten forbidden realm terms: no hit.
- AL-3: frontmatter name equals folder name; descriptions, headers, Area counts (28 and 26) and overviews agree; no stale count found.
- Area numbering: Part 23 Areas 1-28 and Part 24 Areas 1-26, no gap or duplicate.
- AL-9: skill_id, part, title, output_path, area_count, all 54 Area titles and anchors agree with the skills; line_count agrees (computed from headings); sampled `related` edges point at existing skills and Areas. domain-map entries for Parts 23 and 24 and the dependency-graph edges (23 on 17, 22; 24 on 22, 31) agree with the skills.
- Cross-references: the numbered Rules and Areas cited outward were verified by Grep or targeted read in Parts 2, 3, 4, 8, 9, 10, 13, 14, 15, 17, 18, 19, 20, 21, 22, 25, 27, 28, 29, 31, 36, 37, 38, 39 (about 85 distinct citations, nearly all of those carrying an Area or Rule number; unnumbered topic claims were spot-checked only).

## Findings

### SK14-F01 | Major | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:373` (also at :391-392, :936, :985); against `skills/cultivation-power-and-lifespan-law/SKILL.md:963-964`.
- Evidence: Part 24 passive sense gives "Approximate cultivation realm (within one major realm)"; Part 3: "A character at a higher Grade than the target can assess the target with perfect precision."
- Wrong: Part 24 makes exact realm an Identity Scan (Core Formation+ soul cultivation, detectable). Part 3 Rule 3.4.2 gives it by perception to any perceiver at a higher Grade, or up to 3 Grades below with reasonable precision. Both cannot be followed in a sensing scene (for example a Ruler reading a Warrior). N24-5 also cites Area 8.2 for resolution by the perceiver's level, which Area 8.2 does not state.

### SK14-F02 | Major | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:606` (table :598-604); claim at `skills/society-civilization-law/SKILL.md:1275`.
- Evidence: Part 21: "the type-to-IEC mapping is held in Part 24 Area 12.1 and is not restated here."
- Wrong: Area 12.1 holds no civilization-type mapping. Its table maps Secrecy Culture Types (CPT) to IEC, and it gives only one type example (BP/CP begins at IEC-3), while saying the civilization type governs the start. No starting IEC is stated for CS, TS, ES or LS civilizations.

### SK14-F03 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-affiliation-law/SKILL.md:82` against :108.
- Evidence: AFF-12 "all non-conflict relations suspended" / "Same two factions at AFF-4 on economic axis (war doesn't stop trade)".
- Wrong: the spectrum table and the multi-axis text cannot both hold for a pair at war.

### SK14-F04 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-affiliation-law/SKILL.md:1503` (Part 18 row); against :86.
- Evidence: "villain AFF positions govern which factions are subordinate to, neutral toward, or opposed"; "secret patron affiliations (AFF hidden-structure category)".
- Wrong: Area 2.1 says rank ties have no spectrum code (they are the Structural Tie), and there is no "AFF hidden-structure category".

### SK14-F05 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-affiliation-law/SKILL.md:1502` (Part 17 row).
- Evidence: "relational map in Hero Ledger Section 6 (Consequence Arc relational map) that tracks who owes what to whom".
- Wrong: ledger Section 6 (Part 37, `ledger-schema-law` lines 225-233) holds CSS events, debt summary and cascades; no relational map exists there. Relationships are Section 7.

### SK14-F06 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:1027`.
- Evidence: "Part 18 Area 4 (villain power dimension 5 — strategic capability)".
- Wrong: the Part 18 Area 4.2 table (`character-villain-law` lines 195-201) has Information and Strategic Power third; the fifth is Psychological Threat Power.

### SK14-F07 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:868` against :73.
- Evidence: IEF-2 "An informant's identity is classified Tier I for the duration of their service"; the Area 2.1 table lists "informant identity" as a Tier III example.

### SK14-F08 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:691` against :880 (also :620).
- Evidence: "This profile is a Tier II–III information object" / "The target's information profile is classified Tier I during operation".
- Wrong: one object, two tiers. The second half of line 691 ("the buyer ... (typically Tier I information about who commissioned the contract) acquires only the confirmation") is also garbled.

### SK14-F09 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:100` against :114.
- Evidence: ITC-1 "readable by any soul cultivator in range" / SSDP "Only readable by the target ... or by a sufficiently advanced soul cultivator ... actively scanning".

### SK14-F10 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:127` (compare :639).
- Evidence: "reach is determined by the highest-Tier formation array in the chain".
- Wrong: a chain's reach by its highest array would let one high array carry a low chain; the parallel FTR rule says "weakest link". Ambiguous as written.

### SK14-F11 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:56` against :762-767.
- Evidence: P24-9 "selective disclosure (true information timed to maximize damage)"; Area 17.1 "Disinformation is false information" with "Selective Disclosure: True information whose incompleteness creates a false overall picture".
- Wrong: the named form has two definitions, and the P24-9 form (timing) has no mechanics in Area 17.

### SK14-F12 | Minor | category 1 | STRUCTURAL: yes
- Where: `skills/society-information-and-secrecy-law/SKILL.md:1010`.
- Evidence: "[RUN CANON AUDIT] (C-10) includes information state consistency check against character ledger Canon Events Logs."
- Wrong: `commands/run-canon-audit.md` has no such check (Grep for information, Part 24, Events Log, knowledge: no hit).

### SK14-F13 | Minor | category 3 | STRUCTURAL: yes
- Where: `canon-manifest/skill-index.json:51355-51488` (Part 23 Area 28 row; the same list on its other rows) and :51507-51634 (Part 24).
- Evidence: the Part 23 list has no edge to `society-information-and-secrecy-law` Area 19, though Part 23's table cites "Part 24 Area 19.1" and "Area 19.2".
- Wrong: cross-Part citations written as N.M (Part 24 Area 19.1/19.2, Part 25 Area 6.5 and 14.1/14.2, Part 9 Area 9.3, Part 14 Area 4.1 and 5.1) or as a second bare "Area 25" (Part 22) have no `related` edge.

### SK14-F14 | Info | category 1 | STRUCTURAL: no
- Where: `skills/society-information-and-secrecy-law/SKILL.md:233-234`. Two near-identical Category C bullets on actual strength ("A civilization's actual military strength" / "or a civilization's actual strength").

### SK14-F15 | Info | category 1 | STRUCTURAL: no
- Where: `skills/society-information-and-secrecy-law/SKILL.md:596-606`. CPT-2 has no Secrecy Culture or IEC default (Part 25 Area 15.1 also has none).

### SK14-F16 | Info | category 1 | STRUCTURAL: no
- Where: `skills/society-information-and-secrecy-law/SKILL.md:837`. Phase 2 has the double agent feed "genuine intelligence to the employing faction to build credibility"; credibility is normally built with the adversary. Possibly swapped.

### SK14-F17 | Info | category 1 | STRUCTURAL: no
- Where: `skills/society-information-and-secrecy-law/SKILL.md:1023`. Part 13 Area 22.4 is cited for protected zones; it holds combat rules only, with nothing on "information isolation protocols".

## FOR ANOTHER INSTANCE

- none

## Totals

Critical 0 · Major 2 · Minor 11 · Info 4. Nothing unread.
