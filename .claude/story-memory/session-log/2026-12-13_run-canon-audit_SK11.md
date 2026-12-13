# /run-canon-audit (second run) 2026-12-13: instance SK11 log

- **Instance:** SK11
- **Lane:** CCIA and ALCA rule-facing (skill instances)
- **Category:** 1 (Skills)
- **Date:** 2026-12-13
- **Mode:** read-only; the only file written is this log
- **File group** (`.claude\skills\<name>\SKILL.md`): `character-what-is-a-character-law` (Part 16), `character-hero-law` (Part 17), `character-villain-law` (Part 18), `character-side-character-law` (Part 19), `character-evolution-law` (Part 43)
- **Special care:** the four character Parts agree on tier tables (A to D), tier registration, and the hero / villain / side / monster lines.

## Findings log

Written in one pass after all five files had been read and the cross-references checked.

### Files

- READ IN FULL: .claude\skills\character-what-is-a-character-law\SKILL.md (1028 lines)
- READ IN FULL: .claude\skills\character-hero-law\SKILL.md (758 lines)
- READ IN FULL: .claude\skills\character-villain-law\SKILL.md (649 lines)
- READ IN FULL: .claude\skills\character-side-character-law\SKILL.md (499 lines)
- READ IN FULL: .claude\skills\character-evolution-law\SKILL.md (212 lines)

Skills are under E:\Code\saga-repo\.claude\skills\.

### Findings

**SK11-F01 · Major · category 1 · STRUCTURAL: yes**
`character-villain-law\SKILL.md:309` (Area 6.2; also 315-316, 338-364, 541, 611, 636) vs `ledger-schema-law\SKILL.md:394` (Part 37 Area 2.2).
Evidence: Part 37: "follows the identical fourteen-section structure as the Side Character schema (Area 2.1) with the following modifications".
Wrong: Part 18 requires villain-ledger fields that the Part 37 villain template does not carry: soul rung, Heart level, integration model, military rank, WU class (Section 2; the side Section 2 at Part 37 lines 159-171 has none, and Part 19 6.2 says "the side ledger carries none of them"); PIS coping, pre-combat modifier (Section 5); IC class and consequence self-awareness (Section 6; Rule in Area 9.2); subordinate loyalty type (Rule 18.11.2.1). The Part 37 2.2 modification list adds none of them. `new-character.md:41` builds the file on Part 37 Area 2.2, so the Part 18 data has no home.

**SK11-F02 · Major · category 1 · STRUCTURAL: yes**
`character-what-is-a-character-law\SKILL.md:689` (Rule 16.16.3.3) vs `character-hero-law\SKILL.md:185`.
Evidence: Part 16: "the Second Awakening (Part 30 §1.3.2a, Section 6...) is simultaneously a YC-2 cultivation milestone and an Arc Phase 2 Crucible Event". Part 17: "Which Section each hero reaches which Arc Phase in is not mapped and stays open (OPEN-AUTHOR)."
Wrong: Part 16 fixes Varya's and Aegon's Arc Phase 2 at the Section 6 awakening; Part 17 (the owner of arc phases) holds this open for the author. Grep of Part 30 for "Arc Phase" and "Crucible" finds nothing that would settle it.

**SK11-F03 · Minor · category 1 · STRUCTURAL: yes**
`character-what-is-a-character-law\SKILL.md:633` (also 635).
Evidence: "a hero, a villain, a Tier A character and a Tier B character address all thirty-six Layers".
Wrong: "a villain" is unqualified. Part 18 Rule 18.6.3.4 and Part 39 Rule 39.4.1.1 give a Tier C side villain the core six Layers and an entry, and a Tier D side villain a row with no Layers. Minor because the owning Parts are explicit.

**SK11-F04 · Minor · category 1 · STRUCTURAL: yes**
`character-what-is-a-character-law\SKILL.md:740` (also 821).
Evidence: "Integration is typically at Part 31 Tier 4+ (structural integration depth)."
Wrong: Part 31 defines no integration-depth tier scale (Grep: no "integration depth", "CI Tier" or "structural integration"; its only "Tier 4+" at line 312 is industrial technology). Broken reference; Minor because the sentence says "typically" and the operative test is that the technology is built into the body.

**SK11-F05 · Minor · category 1 · STRUCTURAL: yes**
`character-hero-law\SKILL.md:588` (also `character-villain-law\SKILL.md:504, 609`).
Evidence: "The Named Moves that define the hero's combat expression — bolded per Part 2 formatting mandate".
Wrong: Part 2 (`narration-novel-book-structure-law\SKILL.md:428`) requires bold-italic for Named Moves, not bold.

**SK11-F06 · Minor · category 1 · STRUCTURAL: yes**
`character-villain-law\SKILL.md:3` (frontmatter description).
Evidence: "(OMI, ADI and VAI at Polarity-5)".
Wrong: the Area 2.2 table (lines 128-130) now gives "Polarity-4 or Polarity-5" for all three (ADI by the 2026-12-12 amendment).

**SK11-F07 · Minor · category 1 · STRUCTURAL: yes**
`character-side-character-law\SKILL.md:106` (Rule 19.1.2.5) vs line 31.
Evidence: line 106: "the three-scene threshold is a test for entry into the governed tiers"; line 31: "a guide... never a gate... the count never gates the tier".
Wrong: the same count is called an entry test and not a gate.

**SK11-F08 · Minor · category 1 · STRUCTURAL: yes**
`character-side-character-law\SKILL.md:392` (Area 11.1).
Evidence: "Every named side character's social position... is tracked in their Side Character Profile".
Wrong: only Tier A and Tier B have a profile (Rule 19.6.1.1); Tier C is not required to and Tier D has none.

**SK11-F09 · Minor · category 1 · STRUCTURAL: yes**
`character-side-character-law\SKILL.md:456` (also 467, 468, 486) vs 267-271.
Evidence: "the profile carries relics, CPM holdings and weapons in Profile Section 3".
Wrong: the Profile Section 3 field list (lines 267-271) has none of the three, while the ledger template has Section 8 for them (Part 37 lines 248-254). A writer cannot tell which section takes a relic.

**SK11-F10 · Minor · category 1 · STRUCTURAL: yes**
`character-side-character-law\SKILL.md:352` (Rule 19.9.1.3; also 55, 64).
Evidence: "a newcomer who only speaks, and whose words carry no consequence, is a Tier D person".
Wrong: Part 19 calls itself the single statement of the Tier D rules but omits the exception held by Part 16 line 50 and Part 39 Rule 39.3.5.6 item 2: a non-human, hybrid or other sentient speaker is never Tier D and goes to the author.

**SK11-F11 · Minor · category 1 · STRUCTURAL: yes**
`character-hero-law\SKILL.md:526` (Rule 17.8.6.5) vs `character-side-character-law\SKILL.md:160`.
Evidence: romantic partner loss "about CSS-7 to CSS-8... surpassing even mentor death"; Part 19 grades mentor death "about CSS-7 to CSS-8".
Wrong: the two guidance bands are the same, so one cannot surpass the other.

**SK11-F12 · Info** `character-villain-law\SKILL.md:264`: Area 5.3 rules run 18.5.3.2, .4, .5, .6, .7; .1 and .3 are absent with no note. No citation of either number found in skills, guardrails, commands or agents.

**SK11-F13 · Info** `character-what-is-a-character-law\SKILL.md:466`: the Equalizer example (a Mortal T2 with Model B reaching Core Formation output) cites Part 31 Area 15.1, which defines the effect as non-cultivators contesting cultivators and gives no such figure; Part 31 Area 5.2 makes no such claim.

**SK11-F14 · Info** `character-what-is-a-character-law\SKILL.md:716` (also 689): places the Second Awakening "in Section 6"; Part 30 line 109 also allows the Section 6 to 7 transition.

### Checks with no finding

- AL-6: Grep of the ten forbidden realm terms, all five skills: no hit.
- Tier tables A to D: Parts 18, 19, 37 (C-1, C-2, Area 2.2) and 39 Area 4.1 agree on depth of record, who names a tier, full file vs entry vs row; hero / villain / side / monster lines agree across Parts 16, 18, 19, 43 (except F03, F10).
- Part 43 against its sources: Area headings in Parts 39, 37, 29 exist; the Varys worked example agrees with `varys.md` Section 14 Entry 1 and Section 11.6.
- Frontmatter names equal folder names. Area numbering is whole in all five skills (19, 15, 15, 15, 8).
- Cross-Part citations: about 80 distinct targets checked by Grep or targeted read across Parts 2, 3, 6, 8, 14, 16-20, 22, 25-31, 33, 37-40. Not every citation in the five skills was checked (the dependency master tables were sampled).

### AL-9 manifest

- `skill-index.json`: skill_id, part, title, output_path, area_count, and every Area number, title, anchor and line_count checked for Parts 16, 17, 18, 19 and 43: all match the skills (the last Area's line_count includes the appendices). `related` edges sampled (Part 43 record read whole; Parts 16-18 samples): the targets exist. Edges were not read in full for Parts 16-19, as protocol change 3 allows; not an unread-file finding.
- `dependency-graph.json` and `domain-map.json`: targeted Grep and reads; the Part 16-19 and 43 entries agree with the skills.

### For another instance

- CM01: the Part 43 record in `skill-index.json` (line 85310) has no `canon_version` field; the four other records of this group carry "10.0".
- SK for Part 6: `cultivation-move-taxonomy-law\SKILL.md:1172` cites "integration depth (Part 31)", a scale Part 31 does not define (see F04).

## Counts

Critical 0 · Major 2 · Minor 9 · Info 3. Files read in full 5 of 5; not read: none.
