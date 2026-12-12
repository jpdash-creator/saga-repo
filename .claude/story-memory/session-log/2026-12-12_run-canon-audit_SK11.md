# /run-canon-audit 2026-12-12: instance SK11 log

- **Instance:** SK11
- **Run:** /run-canon-audit (C-10), 2026-12-12
- **Lane:** CCIA and ALCA rule-facing (protocol section A, skill instances)
- **Category:** 1 (Skills)
- **Date:** 2026-12-12
- **Mode:** read-only; the only file written is this log
- **File group** (folders under `E:\Code\saga-repo\.claude\skills\`, one `SKILL.md` each; manifest rows in `canon-manifest/skill-index.json`):
  - `character-what-is-a-character-law` (Part 16): manifest lines 2690 to 2894
  - `character-hero-law` (Part 17): manifest lines 2895 to 3071
  - `character-villain-law` (Part 18): manifest lines 3072 to 3248
  - `character-side-character-law` (Part 19): manifest lines 3249 to 3425
  - `character-evolution-law` (Part 43): manifest lines 13853 to 13999
- **Special care:** the four character Parts (16, 17, 18, 19) must agree on the tier tables (A to D), on what each tier must register, and on where the line between hero, villain, side character and monster runs.
- **Guardrails read first:** `guardrails/_index.md`, `guardrail-canon-scorecard.md`, `guardrail-ccia.md`, `guardrail-alca.md`, `guardrail-consolidated-skill-reading.md`, `guardrail-domain-ownership.md`, `guardrail-prohibited-creative-acts.md` (all read in full).

## Findings log (appended per file)

### File 1 of 5: `skills/character-what-is-a-character-law/SKILL.md` (Part 16, 1,028 lines)

Checks run: CCIA (redundancy, conflict, ambiguity, relationship accuracy, coverage), AL-1, AL-2, AL-3, AL-6, AL-9, frontmatter name and description.
- AL-6 forbidden realm vocabulary: Grep of all ten forbidden terms plus "Nascent", case-insensitive, on this file's own path, 0 hits (the same Grep was run on each of the other four files of the group by direct path, 0 hits each; an earlier combined Grep that used a brace glob matched no file and was discarded).
- Coverage: 19 Areas present, numbered 1 to 19 with no gap or duplicate; Appendix A and B present; N16-1 to N16-17 all present (Area 14 N16-1..8, Area 17.7 N16-9..11, Area 18.8 N16-12..14, Area 19.5 N16-15..17), matching the frontmatter and Overview. The numbering notes of Areas 17 to 19 (rule ids 17.17.x, 18.18.x, 19.19.x) are explained in each Area and cannot collide with Parts 17 to 19, which have 15 Areas each.
- Relationship accuracy: about 72 distinct numbered citations (Rules, Areas, Standards, commands) extracted and 72 verified by Grep or targeted read in the cited skill: Part 3 (Areas 1, 2, 5, 7.1, 7.2, 7.4, 8, 17.3, 21; Rule 1.2.1), Part 4 (Areas 1 to 3, 2.5), Part 5 Area 4, Part 6 (N6-12, N6-14, Areas 12.2, 12.3, 12.5, 12.7), Parts 7 and 8 (Area 6.2; Part 8 Area 8.2 is the realm-to-tier match as claimed), Part 17 (Rules 17.1.3.1, 17.8.6.8; Areas 2.4, 7), Part 18 (Area 6.3, N18-1..8), Part 19 (Area 1.2, Rule 19.1.2.4, N19-1..8), Part 20 (Areas 1.1, 3, 3.7, 8.2), Part 22 Area 5.4, Part 26 (Areas 4, 6), Part 28 Rule 12.3.2, Part 29 (Rule 29.2.1.1d, Areas 4, 4.2, 5, 6), Part 30 (1.3.1a, 1.3.2a: ages 33 to 35 and 8 to 17 agree), Part 31 (Areas 5, 12, 15.1), Part 33 Rule 33.4.1, Part 37 (Areas 2, 2.11), Part 38 (Area 2.4, Rule 38.2.2a.1), Part 39 (Rules 39.3.5.6 item 2, 39.4.3.1, 39.4.3.1a, 39.21.1.2; Section 3.5; Areas 4, 41), Part 40 (Areas 1.1, 1.2, 11; N40-7), Part 41 (Areas 2, 8; 365 Saha days), Commands C-10 and C-19, FCIA FC-4 and FC-13. All resolve.
- AL-9 manifest rows (skill-index.json 2690 to 2894): skill_id, part 16, title, output_path, area_count 19, all 19 Area numbers, titles and anchors agree with the headings; each Area's line_count agrees with the heading spans (Area 19 is 93 against 94 by my count, which is information only); the 10 `related` edges (Area 1 to Part 5 Areas 1 to 10) agree with Appendix A and Part 5 has 16 Areas. dependency-graph.json and domain-map.json (which key by Part number, not skill id) hold Part 16 rows that agree with the Part: edges 16 to 3, 8, 13, 17, 18, 19, 31, 40, 41 and from 5, 13, 17, 18, 19, 29, 37, 39, 40, 41, 43, 44, 45; domain "Character Classification" tier 1.
- Tier statements compared later with Parts 17 to 19 (see the cross-Part tier section at the end of this log): L633 (Part 37 row), L635 (Part 39 row), L637 (routing row).

Findings for this file:

**SK11-F01 | Minor | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:96-99 | STRUCTURAL: yes**
- Quote: "| Major Realm | Cultivation Realms | CC-Class Stratum | Governance Notes |" then "| **Mortal Tier 1** |" and "| **Mortal Tier 2** |" as separate rows.
- Wrong: the Area 2.1 table gives five "Major Realm" rows, splitting Mortal into two. Part 3 (`cultivation-power-and-lifespan-law`:75 and :266) says the ladder has four Major Realms and that Mortal is one (Tier 1 and Tier 2); Part 3:2156 says "Mortal Tier 1 to Tier 2 is not a Major Realm boundary for this Law (Mortal is one Major Realm)". Part 16's own Rule 16.16.2.4 (line 677) agrees with Part 3, so the table header contradicts its own Area 16. Why Minor, not Major: Rule 16.16.2.4 and Part 3 state it correctly, and the table's column is a label; an agent reading Part 44's "Barred across a Major Realm" from this table could still misjudge a Tier 1 against Tier 2 pairing.

**SK11-F02 | Minor | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:9 | STRUCTURAL: yes** (final list: also at Part 19:9; Parts 17, 18 and 43 are clean)
- Quote: "**Authority Tier:** 1 (Domain Authority — Character; Parts 2–27, 30–33, 35, 37–38;"
- Wrong: `guardrails/authority/guardrail-authority-tier-system.md`:41 lists the Tier 1 Parts as "Parts 2–27, 30–33, 35, 37–38 and 40 to 45". The header omits Parts 40 to 45. Stale list; it steers nothing because the Part's own tier (1) is correct.

**SK11-F03 | Minor | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:101 | STRUCTURAL: yes**
- Quote: "near-immunity to technology weapons WS-I through WS-III" (Core Realm row, Governance Notes).
- Wrong: Part 33 (`technology-weapon-law`:342) says defenders above the weapon's force group "shrug off WS-I and WS-II hits" (not WS-III), and :344 says "Above Tier 8, technology weapons exceed all known cultivation defensive capability entirely, including Divine Sea Realm defenses"; Table 4.1 (:333-339) shows "Cultivation defense fails at WS-III+" from Tier 7 and "fails entirely" from Tier 9. The Part 16 note has no weapon-tier qualifier. Part 16's own Rule 16.10.1.3 (line 462) names Part 33 Rule 33.4.1 as authoritative, so the two can be reconciled; Minor for that reason.

**SK11-F04 | Info | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:657 | STRUCTURAL: yes**
- Quote: "Rule 16.16.1.1 (the age-band definition) governs; any summary table or cross-reference disagreeing with it is defective"
- Observation: the three age bands are in the unnumbered table above the note (lines 649-653); Rule 16.16.1.1 (line 659) is titled "Age Classification Is by Local World Calendar" and defines how age is measured (Saha year), not the bands. The pointer names a rule that does not hold the band definition. Steers nothing (the table sits directly above), so Info.

Verified clean in this file: young-character bands YC-1 (under 12), YC-2 (12 to 16), YC-3 (17 to 25) agree between Area 16.1, Rules 16.16.2.x to 16.16.4.x, the Area 16.5 table, Part 39 Rule 39.21.1.2 (L17 opens at 17) and Part 30 (Varya and Aegon 8 to 17; First Awakening at the Section 1 to 2 boundary at about age 9; Second Awakening in Section 6). Monster line: Area 1.1 and Area 12.2 agree with Part 40 Area 1.1 (a non-sentient beast is a monster, not a character; the sentient monster is the Cultivated Beast (Awakened), floor Void God Level 1 Low, Part 40 Rule 40.3.2.2).

READ IN FULL: E:\Code\saga-repo\.claude\skills\character-what-is-a-character-law\SKILL.md (1028 lines)

### File 2 of 5: `skills/character-hero-law/SKILL.md` (Part 17, 758 lines)

Checks run: CCIA (all five dimensions), AL-1, AL-2, AL-3, AL-6 (per-file Grep by direct path, 0 hits), AL-9, frontmatter name and description.
- Coverage: 15 Areas, numbered 1 to 15, no gap or duplicate; Appendix A and B present; N17-1 to N17-8 present (Area 13); Rules 17.1.1.1 to 17.8.6.8 numbered consistently; the frontmatter description matches the Areas.
- Relationship accuracy: about 45 distinct numbered citations extracted, all verified: Part 3 (Areas 4 Realm Transition, 7.2, 15 Qi Deviation, 17.3), Part 20 (Areas 1.1, 1.3 five moral orientations, 2, 2.3 polarity names, 3.3 IE-1 to IE-10, 8 IS-1 to IS-5; Rule 20.1.2.1), Part 26 (Areas 1.3, 2.1 to 2.4 in the order Part 17 uses, 9.2 five pathways, 10.2), Part 27 (Area 9.1 N27-6, Area 1, Area 11 four pathways by name), Part 28 (Areas 4, 5, 7, 19), Part 29 (Areas 7, 9, 10), Part 30 (Section 1.5 Arc Vector, P30-L2, P30-L3, P30-7), Part 16 (Area 4, Area 9, Area 3), Part 37 Area 2.3, Part 38 Rule 3.7.2, Part 2 section 1.6.2.1, Part 39 Rule 39.21.1.2 (age gate 17 agrees with Rule 17.8.6.8), Commands C-10, C-14, C-15, C-19. One citation points at a number that is not a Rule (F07).
- Hero set: the eight heroes in Rule 17.1.6.6 agree with Part 30 §1.3.1a (Varys 35, Valia 33, Varya 8, Aeries 34, Aalia 33, Aegon 8, Hercules 28, Bison 27).
- AL-9 manifest rows (skill-index.json 2895 to 3071): skill_id, part 17, title "Main Character/Hero Law" (matches the H1), output_path, area_count 15, all 15 Area numbers, titles and anchors agree; Area line_counts agree with the heading spans; the 10 `related` edges (Area 1 to Part 16 Areas 1 to 10) agree with Appendix A. dependency-graph.json edges from 17 (to 1, 16, 20, 26, 27, 31, 42) and to 17 (from 16, 20, 23, 27, 37, 39, 42, 43, 45) and domain-map.json "Hero Law" tier 1 are consistent with the Part's text.
- Line between hero and the other roles: Rule 17.1.6.6 (line 134) says every other first-series character is Part 19 (`ledger-character-side`) or Part 18 (`ledger-character-villain`), and beasts dangerous in their own right and later sentient monsters are Part 40 (`ledger-character-monster`). This agrees with Part 16 Area 12.2 and Part 40 Area 1. Part 17 carries no depth tiers A to D of its own (the hero has a full file and all 36 Layers, Part 39 Area 4.1).

Findings for this file:

**SK11-F05 | Minor | cat 1 | `skills/character-hero-law/SKILL.md`:311 | STRUCTURAL: yes**
- Quote: "An experience that permanently fixes a specific belief domain at Polarity-5" (IE-8 Ideology Crystallization Event row).
- Wrong: Part 20 (`character-ideology-law`:379), which owns the IE taxonomy, says IE-8 fixes the domain "at Polarity-4", and :306 defines "Polarity-4 (Crystallized)" as absolute "within specific domains", while Polarity-5 (Absolutist) is the whole ideology. A number given two ways; the Part 17 table is a restatement and yields to Part 20. Minor, not Major: Part 20 is the registered owner so the conflict resolves, and no gate check reads this figure.

**SK11-F06 | Minor | cat 1 | `skills/character-hero-law/SKILL.md`:390 | STRUCTURAL: yes** (final list: also at Part 18:3, :10, :21, :299, :605 and Part 19:456; Part 43 carries Section 14 correctly; Part 16 does not state a ledger section count)
- Quote: "The thirteen sections are: 1 Identity Baseline; 2 Classification; ... 13 Current Condition."
- Wrong: the Hero Ledger template now has 14 sections. Part 37 (`ledger-schema-law`:438) says "Section 14 (Evolution Entries): present and required (Part 43, 2026-10-06; appended, no renumbering)" and :370 defines it for hero, villain, side-character and monster ledgers. Part 17 states "thirteen" at :3 (description), :10 (Domain), :21 (Overview), :390 and :718 ("the 13-section character ledger template"). Minor, not Major: Part 17 sends the reader to Part 37 Area 2.3 for the template, where the right answer stands. (Part 37:414 itself still says "identical thirteen-section structure", see FOR ANOTHER INSTANCE.)

**SK11-F07 | Info | cat 1 | `skills/character-hero-law/SKILL.md`:122 | STRUCTURAL: yes**
- Quote: "if explicitly added per Rule 17.14.2"
- Observation: Area 14 has no numbered rules; 14.2 is a section ("### 14.2 — Hero Addition for Future Series", line 693). The pointer lands on the right text under the wrong label (Rule instead of Area). Nothing else cites it (Grep across skills: one hit).

READ IN FULL: E:\Code\saga-repo\.claude\skills\character-hero-law\SKILL.md (758 lines)

### File 3 of 5: `skills/character-villain-law/SKILL.md` (Part 18, 647 lines)

Checks run: CCIA (all five dimensions), AL-1, AL-2, AL-3, AL-6 (per-file Grep by direct path, 0 hits), AL-9, frontmatter name and description.
- Coverage: 15 Areas, numbered 1 to 15; Appendix A and B present; N18-1 to N18-8 present (Area 14); rule numbering consecutive except Area 5.3 (Info, F11); the frontmatter description matches the Areas.
- Relationship accuracy: about 40 distinct numbered citations extracted; 38 resolve, 2 do not say what is claimed (F09 and F10). Verified: Part 2 Tier 1 (naming note), Part 3 (Categorical Impossibility Law, see F08), Part 14 Area 5.3 weapon range table, Part 17 (Rules 17.1.3.1, 17.2.5.7; Area 2.4, 6.2, 7, 12; hero Arc Type III link), Part 19 Area 1.2 and Rule 19.1.2.4, Part 20 (Areas 1.1, 1.3, 2.2, 2.3, 3.3, 8, 8.2; 12 categories SDI JCI LBI FSI TSI OMI ADI VAI TRI PCI HLI SCI), Part 22 (SCL, FPT tiers), Part 26 (PIS-1 to PIS-10 labels match Area 1.2; Areas 1.2, 1.3, 2.2, 2.4, 2.6, 9, 10.2, 16), Part 27 (Area 9.1 N27-6; CSS-1 to CSS-10; IC-1 to IC-6), Part 33 Rule 33.11.1, Part 37 (Area 2.2, Threshold C-2), Part 39 (Rules 39.4.1.1; Area 4.1; Area 41, 41.3; Section 3.5), Part 40 (Rules 40.12.1.1, 40.12.3.1; Area 12), Part 30 Section 7 villain, Commands C-10, C-14, C-15, C-19.
- AL-9 manifest rows (skill-index.json 3072 to 3248): skill_id, part 18, title "Villain Law", output_path, area_count 15, all 15 Area numbers, titles and anchors agree; the 10 `related` edges (Area 1 to Part 16 Areas 1 to 10) agree with Appendix A. dependency-graph.json: edges from 18 (to 1, 16, 20, 26, 31, 40, 42) and to 18 (from 16, 37, 39, 40, 43) and the domain-map.json "Villain Law" row ("Tier A to D, side villains at Tier C and D, Tier A and B reserved until the author maps them (Area 6.3)") agree with the Part.
- AL-6 note: a repo-wide Grep for the old rule numbers "18.5.3.1" and "18.5.3.3" listed three hits inside a root-level folder `archive/` (outside `.claude/`, not named `_archive`). I did not open any file there; only the matched path and line numbers appeared. See FOR ANOTHER INSTANCE.

Findings for this file:

**SK11-F08 | Minor | cat 1 | `skills/character-villain-law/SKILL.md`:187 | STRUCTURAL: yes**
- Quote: "defeat a Core Formation cultivator in fair combat except through tactical superiority, terrain advantage, or a Part 28-authorized variance event" (Rule 18.4.1.2, Xiantian villain).
- Wrong: Xiantian against Core is a Major Realm crossing. Part 3 Rule 17.3.3 (`cultivation-power-and-lifespan-law`:2162-2163) lists the only four ways a lower Major Realm can harm a higher one (dantian or Core targeting, a Part 12 relic made to cross realms, an extraordinary affinity advantage, a Part 28 exception) and :1334 says the difference "cannot be overcome by skill, technique, environment" short of those. Part 44 reads that pairing as Barred. Part 18's "tactical superiority, terrain advantage" is not on the list. Part 17 Rule 17.2.2.1 (:164) already carries the corrected wording (within a realm the 3-Level Rule; across a Major Realm the Categorical Impossibility Law); Part 18 kept the older example. Minor, not Major: Gate 1 Check #23 and the Part 44 Barred band stop the plan, so the sentence can mislead a planner but cannot pass a draft.

**SK11-F09 | Minor | cat 1 | `skills/character-villain-law/SKILL.md`:43 | STRUCTURAL: yes**
- Quote: "Evil as an ideology (OMI-5 Totalitarian Order, ADI-5 Absolute Dominion, VAI-5 Total Vengeance, etc.) is valid"
- Wrong: Part 18 says its seven orientations are "mapped to Part 20 codes (OMI-5, ADI-5, VAI-5)" (:3, :43, :128-131, :137 "SCI-2"). Part 20 (`character-ideology-law`) defines the categories OMI, ADI, VAI and so on with named variations (:171-212) and a separate Polarity-1 to Polarity-5 scale (:301-307); no code "OMI-5" or "ADI-4", and none of the names "Totalitarian Order", "Absolute Dominion" or "Total Vengeance", exists there (Grep: 0 hits). The suffix is used only at Part 20:973 (its row for Part 18) and is never defined. An agent cannot apply "ADI-5" or "SCI-2" without guessing that the number is a Polarity level. Ambiguity plus a citation that does not say what is claimed.

**SK11-F10 | Minor | cat 1 | `skills/character-villain-law/SKILL.md`:465 | STRUCTURAL: yes**
- Quote: "The Institutional Villain's ideology is expressed as faction doctrine (Part 22 Area 17)."
- Wrong: Part 22 Area 17 is "Noble Houses and Aristocratic Factions" (`society-faction-law`:865); it holds no faction-doctrine rule. Doctrine appears in Area 16 "Religious, Ideological, and Cultural Factions" (:822, rows at :839-846) and in the Area 24 conflict table (:1188). Wrong target for the citation. Minor, not Major: the right text is one Area away and nothing else depends on the pointer.

**SK11-F06 also at (Part 18):** `character-villain-law/SKILL.md`:3 (description "thirteen-section Villain Ledger"), :10, :21, :299 ("comprises thirteen canonical sections"), :605 ("the 13-section character ledger template"). Part 37 `ledger-schema-law`:370 and :402 make Section 14 (Evolution Entries) present and required in every villain ledger; Part 18 never mentions Section 14.

**SK11-F11 | Info | cat 1 | `skills/character-villain-law/SKILL.md`:264 | STRUCTURAL: yes**
- Observation: Area 5.3 numbers its rules 18.5.3.2, .4, .5, .6, .7 and the section opens with an unnumbered paragraph; Rules 18.5.3.1 and 18.5.3.3 do not exist. No live citation in skills, guardrails, commands or manifest points at either number (Grep), so nothing dangles. A gap in rule numbering only.

READ IN FULL: E:\Code\saga-repo\.claude\skills\character-villain-law\SKILL.md (647 lines)

### File 4 of 5: `skills/character-side-character-law/SKILL.md` (Part 19, 499 lines)

Checks run: CCIA (all five dimensions), AL-1, AL-2, AL-3, AL-6 (per-file Grep by direct path, 0 hits), AL-9, frontmatter name and description.
- Coverage: 15 Areas, numbered 1 to 15; Appendix A and B present; N19-1 to N19-8 present (Area 14); Rules 19.1.1.1 to 19.13.1.3 consecutive in every section (19.1.2.1 to 19.1.2.7 are the single statement of the Tier D rules and agree with their pointers in Parts 16, 18, 37 and 39); the frontmatter description matches the Areas (four foundational rules, four tiers, eight functions, eight-section Profile, N19-1..8).
- Relationship accuracy: about 38 distinct numbered citations extracted, all resolve: Part 17 (Rule 17.1.3.1; Area 6.2 and 7), Part 18 Area 6.3, Part 20 (Areas 2.1, 3.3), Part 26 (Area 1.3, 2.2), Part 28 (Areas 2, 4, 7, 12, 20), Part 29 Area 16, Part 37 (Threshold C-1, Area 2.1, 2.11), Part 38 Rule 3.7.2, Part 39 (Rules 39.3.5.5, 39.3.5.6, 39.3.5.7, 39.4.2.1, 39.4.3.1a, 39.4.3.2a, 39.23.1.1; Area 4.1, 41.3; Section 3.5), Part 40 (Area 6, Rule 40.12.4.3), Part 14 Area 5.3, Part 33 Rule 33.11.1, Commands C-10, C-14, C-15, C-18, `guardrail-threshold-consultation.md`, `guardrail-locked-vs-negotiable-canon.md` (both exist).
- AL-9 manifest rows (skill-index.json 3249 to 3425): skill_id, part 19, title "Side Character Law", output_path, area_count 15, all 15 Area numbers, titles and anchors agree; the 10 `related` edges (Area 1 to Part 16 Areas 1 to 10) agree with Appendix A. dependency-graph.json edges from 19 (to 1, 16, 31, 42) and to 19 (from 16, 37, 39, 40, 42, 43) are consistent with the text. domain-map.json "Side Character Law" is stale (F12 below).
- Tier D: the 100-row split to `ledger-character-side/_tier-d.md`, the code in the "Code (Baseline)" cell, the "never Tier D if the Chapter Spec names the person" note and the Gate 2 write timing all agree with Part 39 Rules 39.3.5.6 and 39.4.3.1a and Part 37 Threshold C-1.

Findings for this file:

**SK11-F12 | Minor | cat 3 (found while confirming what the manifest says of my Part; charged to the owner of the stale text) | `canon-manifest/domain-map.json`:120 | STRUCTURAL: yes**
- Quote: "Side character tiers A/B/C, Mentor Death Law, ledger-character-side"
- Wrong: Part 19 (`character-side-character-law`:3, :19, :57) has a four-tier Depth Spectrum, Tier A to Tier D (Tier D Named Conversational). The domain map's Part 19 row lists three tiers; the Villain Law row beside it (:114) already says "Tier A to D". The Part 16 row (:102) lists "character tiers" as Part 16 territory, while Part 16 Area 15 (:637) routes the depth tiers to Parts 17, 18 and 19 (Part 19 Area 1.2). A routing aid that omits a tier the Part owns.

**SK11-F06 also at (Part 19):** `character-side-character-law/SKILL.md`:456 ("maps onto the thirteen-section ledger template of Part 37 Area 2.1 ... ledger Sections 10, 11, 12 and 13 (Current Condition) have no profile counterpart"). Part 37:438 and :402 make Section 14 (Evolution Entries) present and required in the full file of Tier A and Tier B side characters; the mapping row does not mention it.

**SK11-F02 also at (Part 19):** `character-side-character-law/SKILL.md`:9: "Parts 2–27, 30–33, 35, 37–38" with no "and 40 to 45". Part 17 (:9) and Part 18 (:9) carry the bare "Authority Tier: 1 (Domain Authority — Character)" with no list, so they are clean.

**SK11-F13 | Info | cat 1 | `skills/character-hero-law/SKILL.md`:11 | STRUCTURAL: yes**
- Quote: "Governing Canon Parts Cross-Reference: Parts 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15, 16, 18, 19, 20"
- Observation: the header lists of Parts 17 (:11), 18 (:11) and 19 (:11) omit Parts that each body cites: Part 17 cites 37, 38, 39 and 42 (Area 6.2, Rule 17.1.6.3, Area 10.2); Part 18 cites 37, 39, 40 and 42; Part 19 cites 37, 38, 39, 40 and 42 (Grep of the body: Parts 37, 38, 39, 40 and 42 are named, Parts 30 and 32 are not). Part 16's list was kept to 41. A metadata header that steers nothing.

READ IN FULL: E:\Code\saga-repo\.claude\skills\character-side-character-law\SKILL.md (499 lines)

### File 5 of 5: `skills/character-evolution-law/SKILL.md` (Part 43, 210 lines)

Checks run: CCIA (all five dimensions), AL-1, AL-2, AL-3, AL-6 (per-file Grep by direct path, 0 hits), AL-9, frontmatter name and description.
- Coverage: 8 Areas, numbered 1 to 8; Appendix A and B present; Rules 43.1.1.1 to 43.6.2.2 numbered consecutively; the frontmatter description and Overview match the Areas. Header is clean (no stale Part list in the Authority Tier line).
- Relationship accuracy: about 30 distinct numbered citations extracted; 29 resolve, 1 points at the wrong Area (F16). Verified: Part 39 (Areas 4, 35 Rule 39.35.1.3 Drift Count, 41, 42, 44; 44.3 four classes, 44.4 five options; Rules 39.44.4.1, 39.44.4.2; L31-IMMUTABLE 15 hits), Part 37 Area 2.1 Section 14 (present at :370, :402, :438, :2048), Part 40 Area 6 "Monster Depth Tiers", Part 18 Area 6.3, Part 19 Area 1.2 (see F16 for the Area number), Part 17, Parts 20, 26, 27, 29, Part 5 and Part 6 (Rule 43.3.1.2), Part 3 power barrier, `guardrail-audit-gate-law.md`, `/revise-area` (exists in commands).
- AL-9 manifest rows (skill-index.json 13853 to 13999): skill_id, part 43, title "Character Evolution Law", output_path, area_count 8, all 8 Area numbers, titles and anchors agree; `canon_version` "10.0" present on this row. All `related` edges name a skill and Area that exist; one names the wrong Area for its stated purpose (F16). dependency-graph.json edges from 43 (to 16, 17, 18, 19, 20, 26, 27, 29, 37, 39, 40) and to 43 (from 39) and the domain-map.json "Character Evolution Law" row agree with the Part.
- Tier ruling table (Rule 43.2.1.1) compared with Parts 17, 18, 19, 39 and 40: hero = author always (agrees with Part 17); Tier A to D of Part 19 and Part 40 agree by name; the villain row and the Tier C and D rows do not fit Parts 18, 37 and 39 (F14, F15).

Findings for this file:

**SK11-F14 | Major | cat 1 | `skills/character-evolution-law/SKILL.md`:63 | STRUCTURAL: yes**
- Quote (Part 43): "an evolution of a Tier D code is a one-line replacement of the picked code, ruled by the checker, and the entry is still written." (Rule 43.2.1.5; repeated at Part 39:6164 "any evolution of a Tier D code is ruled by the checker under Part 43 Rule 43.2.1.5".)
- Contradicting quotes: Part 39 (`character-behavioral-synthesis-law`:235, Rule 39.3.5.6 item 5): "Only the author alters a token, in writing" and "Check #21 does not fire for a Tier D person" (also :6158); Part 37 (`ledger-schema-law`:1146): the Code cell is "altered only on the author's word by Canon Amendment"; Part 19 (`character-side-character-law`:140, Rule 19.1.2.7 item 3): of the power, class and inner-life tokens, "Only the author changes them."
- Wrong: two rules that cannot both be followed. Part 43 lets the Gate 1 checker replace a Tier D code (and write the Section 14 entry) and has Check #21 detect evolution for every character, Tier D included (Rules 43.5.1.1, 43.5.1.3); Parts 19, 37 and 39 make a Tier D code Baseline, changed only by the author, and keep Check #21 off Tier D. Part 39:6164 (the widening paragraph) sides with Part 43 while Part 39:235 sides with Part 19, so Part 39 disagrees with itself. Second half of the same root cause: Rules 43.2.1.4 and 43.2.1.5 and Rule 43.4.1.1 say the checker writes "an Evolution Entry" in "Section 14 ... of the character's ledger" for Tier B, C and D persons, but Part 37 Area 2.11 (:1124, :1128, :1146) makes a Tier C entry and a Tier D row the person's "whole ledger record" with "no note column", and Section 14 exists only in full files (:372 "Present in every hero, villain, side-character and monster ledger"). A Tier C or Tier D evolution has no place to be written. Severity Major, not Critical: the clash is narrow (Tier C and D persons only) and Gate 2 presents every checker-ruled evolution to the author (Rule 43.2.1.3), who can send it back or ask a reset.

**SK11-F15 | Minor | cat 1 | `skills/character-evolution-law/SKILL.md`:53-54 | STRUCTURAL: yes**
- Quote: "Tier A side character (Part 19), Tier A villain (Part 18), Tier A monster (Part 40)" (author rules) against "Tier B, Tier C and Tier D side character, villain or monster" (checker rules).
- Wrong: the table has no row for a villain whose tier is UNMAPPED. Part 18 Rule 18.6.3.3 (:403) reads every villain as UNMAPPED until the author maps a tier, files it as a full file "registered in full (Part 39 Rule 39.4.1.1)", and says "The villain Part 30 plans for Phase 1 (Section 7) stays unmapped until the author maps it"; Part 18 Rule 18.6.3.1 and Part 39 Area 4.1 (:263) also treat a Tier B villain as a primary villain with a full file and all 36 Layers, the same as Tier A. Part 43 (and its echo at Part 39:6164 and the frontmatter :3) sends Tier B villains to the checker and says nothing of UNMAPPED. An agent cannot tell who rules the evolution of a villain that exists today. Minor, not Major: Rule 43.2.1.3 shows every checker ruling to the author at Gate 2 and Rule 43.2.1.5 sends any immutable or doubtful Signature to the author.

**SK11-F16 | Minor | cat 1 | `skills/character-evolution-law/SKILL.md`:203 | STRUCTURAL: yes** (also at `canon-manifest/skill-index.json`:13889-13893)
- Quote: "`character-side-character-law` §Area 2 | HARD | Part 19: the Depth Spectrum, Tier A to D"
- Wrong: the Depth Spectrum is Part 19 Area 1.2 (`character-side-character-law`:53); Part 19 Area 2 is "Side Character Narrative Functions" (:152). The manifest `related` edge for Part 43 Area 2 repeats it (area 2, "Part 19 Depth Spectrum Tier A to D decides who rules"). The skill names Area 1.2 correctly in other Parts (Part 18:389, Part 40 rows). Wrong target, small effect.

**SK11-F17 | Minor | cat 1 | `skills/character-evolution-law/SKILL.md`:166 | STRUCTURAL: yes**
- Quote: "At Area 1.1.1.001.04, the first Area in which he gives a finding aloud, his one speech ran in medium-length sentences"
- Wrong: the worked example (Area 7, also :3, :170, :172) narrates a written Area as history. The story was reset on 2026-12-11 and 12; Area 1.1.1.001.04 is unwritten, and the hero ledger now says so: `ledger-character-hero/varys.md`:1154 (Section 14, Entry 1) reads "Area Ref: not yet shown". The skill also says (:170) "when `varys.md` is next touched at Gate 2, Section 14 points to that text as Evolution Entry 1", but Entry 1 is already written there. Stale illustration; the ruling itself (2026-10-06 `[EVOLVE]`, medium sentences added) still stands in the ledger at :28 and :38. Minor: harmless to output, but it cites an Area that does not exist and an instruction already carried out.

READ IN FULL: E:\Code\saga-repo\.claude\skills\character-evolution-law\SKILL.md (210 lines)

## Cross-Part tier-table comparison (requested focus: Parts 16, 17, 18, 19, 43)

Compared line by line, with Part 37 Threshold C-1, C-2 and Area 2.11, Part 39 Area 4.1 and Rule 39.4.3.1a, and Part 40 Area 6 and Area 12 as the owners of the record and registration rules:

| Point | Part 16 | Part 17 | Part 18 | Part 19 | Part 43 | Result |
|---|---|---|---|---|---|---|
| Depth tiers A to D | routing row names Part 19 Area 1.2 and Part 18 Area 6.3 (:637) | none; hero has no tier | Area 6.3 reuses Part 19's four tiers as depth of record, never power | owner (Area 1.2, Rules 19.1.2.1 to 19.1.2.7) | reads Parts 18, 19, 40 | agree |
| Tier A and B | full file; all 36 Layers (:633, :635) | n/a | primary villain, full file, mapped by the author; unmapped villain is a full file registered in full | full Profile file (Rule 19.6.1.1) | A: author; B: checker | agree with Part 39 Area 4.1 and Threshold C-1; Part 43 splits A from B where Parts 18 and 39 do not (F15) |
| Tier C | abbreviated registry entry; core six Layers (:633, :635) | n/a | side villain: short entry with the behavioral line (core six plus one Signature) | named incidental; no formal profile (Rule 19.6.1.1) | checker rules; writes an entry | agree on registration; Part 43 has no place to write an entry (F14) |
| Tier D | one row, picked code, no Layer register (:50, :633, :635) | n/a | side villain: one row with a Section 3.5 code, no Layer register | single statement of the Tier D rules (Rules 19.1.2.3 to 19.1.2.7) | checker replaces the code | Parts 16, 18, 19, 37, 39 agree; Part 43 conflicts (F14) |
| What each tier must register | Part 37 and Part 39 rows | hero: full file, 36 Layers, 12 Signatures (Part 39 Area 4.1) | Rule 18.6.3.4 matches Part 39 Area 4.1 exactly | Rule 19.6.1.1 matches Threshold C-1 | n/a | agree. Part 16:633 and :635 say "a villain" has a full file and all 36 Layers with no Tier C or D side-villain qualifier (they point to Part 18 Area 6.3 at :637): information only, see SK11-F18 |
| Hero and villain line | n/a | Rule 17.1.6.6: every other character is Part 18, 19 or 40 | Rules 18.1.1.1 to 18.1.1.3, 18.6.3.2 (side villain = minor antagonist or Sub-Villain); Threshold C-2 asks the author | Rule 19.7.2.1: a soldier in a villain's army is Tier B or C; the general who opposes the hero across the arc is a Part 18 villain, pointer to Part 18 Area 6.3 for side villains | n/a | agree; the soldier-or-side-villain boundary is a judgment the author rules through Threshold C-2 (Part 37 :43) |
| Monster line | Area 1.1 and 12.2; sentient monster = Cultivated Beast (Awakened), floor Void God Level 1 Low, never Tier D | Rule 17.1.6.6: beasts dangerous in their own right are Part 40 | Rule 18.6.3.6 and Area 15: a non-sentient monster is never a villain; a sentient monster classified Villain has one file here and a `migrated` pointer | Rule 19.7.2.1 and Area 15: a monster is not a side character; a monster serving a villain is not a villain (Part 40 Rule 40.12.4.3) | reads Part 40 depth tiers | agree with Part 40 Rules 40.1.1.3, 40.12.1.1, 40.12.3.1, 40.12.4.3 and Part 37 Thresholds C-2, M-3 |

**SK11-F18 | Info | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:633 and :635 | STRUCTURAL: yes**
- Quote: "a hero, a villain, a Tier A character and a Tier B character address all thirty-six Layers" (the Part 39 row; the Part 37 row at :633 says the same of a full file).
- Observation: an unqualified "a villain". Part 18 Rule 18.6.3.4 and Part 39 Area 4.1 (:263-265) give a Tier C side villain the core six Layers and a Tier D side villain a row with no Layers; only a Tier A or B villain, or one not yet mapped, is registered in full. The same row of Part 16 says a Tier C character addresses the core six, and :637 routes side villains to Part 18 Area 6.3, so the rows can be reconciled; they are loose, not wrong. Info.

## Late findings (found in the cross-Part review after all five files were read; each cited line re-opened)

**SK11-F20 | Major | cat 1 | `skills/character-side-character-law/SKILL.md`:352 | STRUCTURAL: yes**
- Quote (Part 19, Rule 19.9.1.3): "An incidental speaker stays a role (the ferryman, the gate guard), type-governed under Part 16 Rule 16.1.1.2, until the story must call them again."
- Contradicting quote (Part 28, `narration-novel-creative-flexibility-law`:1527, Area 20.2 prong 1): "There is no role-only speaker: a gate guard's one challenge and a herald's call each carry a name." The guardrail `quality/guardrail-entity-naming-law.md`:9-12 says an entity "MUST be named in that same Area" if "it speaks", and Check #17(a) fails an unnamed entity that passes the test (Part 28 :1533). Part 28 :1527 also gives the route: a newcomer who only speaks is a Tier D person (Part 19 Area 1.2), named and coded by the Area Maker with no question to the author.
- Wrong: two rules that cannot both be followed, on the very point where the Tier D tier exists. Part 19 Rule 19.9.1.3 keeps a speaking incidental person unnamed and "type-governed"; Part 28 (Tier 0) and the guardrail make a speaker named at once and entered as a Tier D row. The Part 19 rule predates Tier D and was not amended with it (Rules 19.1.2.3 to 19.1.2.7 and the Part 19 header describe Tier D as the route for exactly this person). An Area Maker that follows Part 19 writes a role-only speaker and meets a blocking Gate 1 FAIL. Severity Major, not Critical: Part 28 is Tier 0 and prevails by `guardrail-authority-tier-system.md`, and the gate catches the draft.

**SK11-F19 | Info | cat 1 | `skills/character-side-character-law/SKILL.md`:64 | STRUCTURAL: yes**
- Quote: "Written at Gate 2 (`guardrails/audit/guardrail-audit-gate-law.md`), never before." (Tier D row, Area 1.2 table); :80 repeats "written once, at the Gate 2 of their first appearance".
- Observation: :70 says "Tier D rows already in the side index before any Area was written are pre-registered plan baseline, confirmed or amended at Gate 2 when the person is first shown", and the side index holds such rows (104 table rows classified "Side Character — Tier D" in `ledger-character-side/_index.md`). The statements agree only if :70 is read as the exception to :64 and :80; "never before" reads absolute. Info.

**SK11-F21 | Info | cat 1 | `skills/character-what-is-a-character-law/SKILL.md`:585 | STRUCTURAL: yes**
- Quote (N16-2): "A character's cultivation realm or technology tier is never stated baldly in prose narrative"
- Observation: Part 29 Rule 29.12.1.3 (Canon Amendment 2026-10-16, Level-Once 2026-10-31; `narration-dialogue-and-social-interaction-law`:511) lists as lawful ways to make a level known "(c) a short identification on first appearance (a rank badge, a courtesy title, a herald's cry, a roll call, a clause of narration)". A clause of narration that names a realm and N16-2's "never stated baldly" overlap, and N16-3 ("A General is not introduced as 'General X'") sits close to the same lawful "courtesy title". The later Tier 0 rule governs, N16-2 was not amended with it, and both can be followed only by reading "baldly" as "without scene around it". Info.

## FOR ANOTHER INSTANCE (outside my group; each one line, nothing audited beyond the cited line)

- `skills/ledger-schema-law/SKILL.md`:120, :393, :414, :1221, :1857 and :2265 say "thirteen-section" (Area 2.1 "carries thirteen sections"; the Villain and Hero schemas "identical thirteen-section structure"; Area 3 intro :1221 "a thirteen-section skeleton like Area 2.1"; Area 3.10 skeleton :1857 "the thirteen sections of Area 2.1"; Area 4 :2265 "are thirteen-section") while the same templates carry Section 14 (Evolution Entries) as "present and required" (:370, :402, :438). Root of SK11-F06; the Part 37 instance should decide whether the count or the template moves.
- `skills/ledger-schema-law/SKILL.md`:419: "Military Rank (Part 16 Area 4/5 ...) and Sect Position (Part 16 Area 6 ...)". Part 16 Area 5 is Academic and Scholarly Role; the sect rank table is Part 16 Area 4.5 (and Area 6.2 for sect governance roles).
- `skills/character-ideology-law/SKILL.md`:973: "villain radicalization (Part 18 Area 2.3.3)": the target is Rule 18.2.3.3 (Villain Radicalization Law), not an Area; the same row uses "ADI-4/5, OMI-4/5, VAI-4/5, TSI-4/5" codes Part 20 never defines (root of SK11-F09).
- `skills/character-behavioral-synthesis-law/SKILL.md`:235 and :6158 against :6164: Part 39 says "Only the author alters a token" and "Check #21 does not run for a Tier D person" and, in the widening paragraph, "any evolution of a Tier D code is ruled by the checker". Part 39 contradicts itself on the same point as SK11-F14.
- `guardrails/authority/guardrail-consolidated-skill-reading.md`:65-67 ("There is no layer beneath the 39 ... The canon skill layer is 39 files") against :12 ("There are 43 of them"); `guardrails/_index.md`:95 says "42 in total" against :86 "43 skills in all". Stale counts for the guardrail instance. Also `guardrails/_index.md`:87 ends the command range at C-43 while the run facts name `/clean-slate` as C-44.
- `archive/` at the repository root (outside `.claude/`; not opened by me): a Grep for the old rule numbers listed `archive/.claude/skills/ssc-character-p18-villain-arc-categories/SKILL.md` (lines 3, 48, 52). `guardrail-consolidated-skill-reading.md`:67 says no per-Area file exists anywhere in the repository. The command decides whether that folder is in scope.
- `story-memory/ledger-character-side/_index.md`: 104 rows read "Side Character — Tier D" and no `_tier-d.md` exists (Glob of `ledger-character-side/_*.md` returns only `_index.md`); Part 19 Rule 19.1.2.7 item 7 (:148) says the registry moves to `_tier-d.md` when it "passes about 100 rows" and calls the figure a signal only. For the ledger instance to judge.
- `canon-manifest/skill-index.json`:13860-13998: only the Part 43 row carries a `canon_version` field ("10.0"); the other rows of my group (Parts 16 to 19) have none. Schema uniformity is for the manifest instance.

## Summary (SK11)

- Files read in full: 5 of 5 (Part 16: 1,028 lines; Part 17: 758; Part 18: 647; Part 19: 499; Part 43: 210; 3,142 lines in all). NOT READ: none.
- Manifest rows read in full: skill-index.json 2690 to 2894, 2895 to 3071, 3072 to 3248, 3249 to 3425, 13853 to 13999. dependency-graph.json and domain-map.json read for every row naming Parts 16, 17, 18, 19 and 43 (they key by Part number, not skill id; a Grep for the skill ids returns nothing).
- Cross-Part citations: about 225 citation checks across the five files (about 72, 45, 40, 38 and 30 per file; a target cited by two files is checked again for each). Every numbered Rule and Law was verified by Grep or targeted read, plus a spread of the Area citations (all of them for Parts 18, 19 and 43, and for the Rule and Area numbers of Parts 3, 20, 26, 27, 28, 29, 30, 37, 39 and 40 that Parts 16 and 17 cite). Four citations exist but name the wrong target or label (F10, F16, F07, F04); one rule contradicts a Tier 0 rule (F20); the rest resolve.
- AL-6 forbidden realm vocabulary: 0 hits in all five files (per-file Grep, ten terms plus "Nascent").
- Findings: Critical 0; Major 2 (F14, F20); Minor 12 (F01, F02, F03, F05, F06, F08, F09, F10, F12, F15, F16, F17); Info 7 (F04, F07, F11, F13, F18, F19, F21). F12 is charged to category 3 (domain-map.json), the rest to category 1.
- The tier tables of Parts 16, 17, 18 and 19 agree with one another and with Part 37 (Thresholds C-1, C-2; Areas 2.1, 2.2, 2.11) and Part 39 (Area 4.1, Rule 39.4.3.1a) on the four depth tiers, on what each tier registers, and on the hero, villain, side-character and monster line; the disagreements are in Part 43 (F14, F15, F16) and in Part 19 Rule 19.9.1.3 against Part 28 (F20).
- Not run in this lane: no file outside my group was audited; no file was edited; no agent-memory note was written.

