# /run-canon-audit 2026-12-12: instance SK14 log

- **Instance:** SK14
- **Lane:** CCIA and ALCA rule-facing
- **Category:** 1 (Skills); two findings are charged to category 3 (manifest) because the manifest owns the wrong value
- **Date:** 2026-12-12
- **File group:**
  - `skills/society-affiliation-law/SKILL.md` (Part 23); `canon-manifest/skill-index.json` lines 4097 to 4364
  - `skills/society-information-and-secrecy-law/SKILL.md` (Part 24); `canon-manifest/skill-index.json` lines 4365 to 4618
- **Mode:** read-only; this is the only file written.
- **Guardrails read for this run:** `_index.md`, `audit/guardrail-canon-scorecard.md`, `audit/guardrail-ccia.md`, `audit/guardrail-alca.md`, `authority/guardrail-consolidated-skill-reading.md`, `authority/guardrail-domain-ownership.md`, `authority/guardrail-prohibited-creative-acts.md`

## Status log

- READ IN FULL: E:\Code\saga-repo\.claude\skills\society-affiliation-law\SKILL.md (1526 lines)
- READ IN FULL: E:\Code\saga-repo\.claude\skills\society-information-and-secrecy-law\SKILL.md (1052 lines)
- READ IN FULL: E:\Code\saga-repo\.claude\canon-manifest\skill-index.json lines 4097 to 4618 (my two Part rows)
- Also read in full (guardrail read set): the seven guardrail files listed above.
- Targeted passages read to verify cross-references (outside my group, not audited): society-faction-law (Areas 5, 10.4, 11.3, 13.3, 19, 21.2, 22.3, 24, 25), character-consequence-law (1.2, 4.4, 8.4), narration-dialogue-and-social-interaction-law (6.2, 16), cultivation-power-and-lifespan-law (2.2, 7.1, 7.2), cultivation-affinity-heart-and-soul-law (1.2, 2.2, 2.9), society-culture-and-social-law (14, 15.1), synergy-cultivation-technology-law (8, 18, 21.14), ledger-schema-law (2.2, 2.3, 3.3, 2.11 Registry B and C), worlds-location-law (9, 22.4), worlds-distance-law (4.1), worlds-travel-law (13), technology-growth-law (9.3), technology-science-law (2.3, 5.4, cross-Part table), narration-novel-thematic-law (22.2.3, 25.2.4, 27.3), guardrail-fcia.md, guardrail-command-law.md (C-10, C-18, C-20), reference-military-organization-and-rank (head), plus the Grep checks named in the findings.

## Checks that came out clean (so nothing is lost)

- **Frontmatter.** `name` equals the folder name for both skills; each description matches what the Part governs and its internal counts (Part 23: 28 Areas, AFF-1 to AFF-14, eight faction types in Area 15; Part 24: ten principles, ITC-1 to ITC-8, ISS-1 to ISS-10, Alpha to Epsilon, SD-1 to SD-6, N24-1 to N24-9, 26 Areas implied by the Overview) agree with the body.
- **Header cross-reference lists** equal the Part rows of the Area 28 / Area 26 tables exactly (Part 23: 29 Parts; Part 24: 31 Parts).
- **Coverage and numbering.** Every Area the Overview names exists (Part 23: 28, Part 24: 26); Area numbers run 1 to N with no gap or duplicate; subsection and Rule numbers run in sequence; every internal Area and rule reference (for example 4.7.1, 12.7, 15.6 to 15.8, 18.2, 27.3, P24-SS-3, P24-ITC1-1, Area 24.1) lands on text that exists.
- **AL-9, Part rows.** skill_id, part, domain, title, output_path and area_count match for both Parts; all 28 + 26 Area titles and anchors match the `## Area N` headings; every `line_count` equals next-heading minus this-heading (Area 28 and Area 26 run to end of file, appendices included). Every `related` edge in my rows names a skill and Areas that exist (character-hero-law area_count 15; society-faction-law area_count 30).
- **AL-3.** Neither Part carries a version, date or closing audit note; no stale count of Parts, skills, checks, ledgers or commands in either skill (C-10, C-18, C-20 and the `ledger-*` folder names are right; `ledger-people-society-affiliation`, `ledger-people-society-faction`, `ledger-society-information` all exist and `ledger-architecture-map.json` lines 24 to 50 describe them as the two skills do).
- **AL-6.** Grep of both files for the ten forbidden realm terms: no hit. The single hit for "nascent" (Part 24 line 321, "nascent intelligence agencies") is the plain adjective the guardrail allows.
- **Citation verification.** Part 23: about 60 cross-Part items checked against the cited text (every numbered Rule or Law named, plus a spread of Areas, codes, ledger folders, command numbers and Part 39 layers); about 55 say what is claimed, 5 do not (F01, F07, F11). Part 24: about 58 checked; 56 say what is claimed, 2 do not (F02, F03). Checked and sound, among others: Part 22 Rules 5.5.1, 11.3.1, 22.3.2, 21.3.1 and Areas 10.4, 13.3, 19.1, 19.2, 24, 25; Part 27 Areas 1.2 (CSS-3 "Broken minor alliance"), 4.4 (CSS-4 to CSS-7), 8.4 (CSS-6 to CSS-8), 11.4; Part 29 Areas 6.2 and 16; Part 25 Areas 6.5, 14.1, 14.2 (AFF ranges agree), 15.1 (CPT mapping agrees), 16, 18; Part 39 L09, L12, L13, L14, L18, T-10; Part 8 Rule 15.2.4; Part 10 Areas 5 and 5.4; Part 36 Rules 22.2.3, 25.2.4, 27.3.1, 27.3.3; Part 31 SEDT and ICR model gates (Part 31 line 1309 agrees with Part 24 Area 3.6); Part 3 lifespans (Core Formation 10,000; Divine Transformation 100,000); Part 4 Area 1.2 (Harmony 6, Sovereignty 8).

## Findings

**SK14-F01 | Minor | category 1 | `skills/society-affiliation-law/SKILL.md`:1508** (Area 28 row "Canon-Part 24")
- Quote: "Phase 1 Access Establishment, Phase 2 Value Demonstration, Phase 3 Critical Moment Exploitation" and "most hidden alliances default to ITC-3 Dead Drop or ITC-2 Formation Seal Archive".
- What is wrong: the row describes Part 24 in four ways that Part 24 does not hold. (a) Part 24 Area 19.2 (`society-information-and-secrecy-law/SKILL.md`:835, 837, 839) names the double-agent phases "Establishment", "Operation", "Revelation"; Phase 3 is detection and a Part 27 event, not "Critical Moment Exploitation", and 19.2 holds no compartmentalization rule. (b) Part 24 Area 19.1 (:828) says a covert AFF-2 or AFF-3 alliance "must communicate through concealed channels (ITC-1, ITC-2 sealed, ITC-5 SEDT)"; Part 23 calls ITC-1 "a security liability" and names ITC-3 Dead Drop as a default, which Part 24 19.1 does not list. (c) Part 23 says Part 24 Area 19 governs intelligence offered "to prospective allies" in "new affiliation formation"; Part 24 19.1 (:827) speaks of Tier III to IV intelligence as "the ongoing currency of active alliance" and of cooling, not formation. (d) Part 23 labels the pair "Bidirectional Active"; Part 24 Area 26 (:1032) labels it "Part 24 depends on Part 23". Part 24 owns channels and the double-agent arc (domain-ownership), so the Part 23 row is the one that needs to follow.
- Severity reason: the cited Areas exist and Part 24 governs the content, so between Minor and Major the lower is taken.
- STRUCTURAL: yes.

**SK14-F02 | Minor | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:397** (P24-SS-2, Area 8.3)
- Quote: "Part 3 Three-Level Rule contextually applies to soul force relative strength ... An unwilling target of equal or greater soul cultivation cannot be deeply scanned."
- What is wrong: Part 4 owns soul contests. `cultivation-affinity-heart-and-soul-law/SKILL.md`:750 to 756 (Area 2.9): "Soul combat is compared on the soul ladder, not on the Heavenly Scale"; a gap of two rungs or more decides for the higher rung; "A Gap of Zero or One Rung. The rung alone does not decide." P24-SS-2 uses a different method (the Part 3 3-Level Rule counts minor steps on the Heavenly Scale) and a flat result at equal rungs that Part 4 leaves open (it turns on Soul Type, Heart, skill and preparation). The two cannot both be followed for an unwilling target at the same rung. By the domain-ownership rule Part 4 governs, so P24-SS-2 is the line to change, but the author should rule.
- Severity reason: the conflict is narrow (the contest only arises for an unwilling target at Profile Scan depth or deeper, which need Divine Realm soul cultivation or higher, and the domain-ownership rule gives the tie-break to Part 4), so Minor rather than Major.
- STRUCTURAL: yes.

**SK14-F03 | Minor | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:1033** (Area 26 row "Canon-Part 25")
- Quote: "Part 25 cultural information ecology IEC-1 through IEC-5 is the civilizational-level starting condition".
- What is wrong: IEC-1 to IEC-5 are defined in Part 24 Area 12.1 (:579 to :592). Grep of `society-culture-and-social-law/SKILL.md` for `IEC` and "information ecolog" returns no hit; Part 25 holds the five Secrecy Culture Types (Area 15.1) and CPT codes only. The same row's first sentences correctly say the mapping "is held once in Area 12.1 of this Part".
- STRUCTURAL: yes.

**SK14-F04 | Minor | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:455 and :458** (Area 9.1)
- Quote: "Communication Tier 3 (Advanced Technology, CCT-4 to CCT-6)" then "Communication Tier 4 (FTL Communication, CCT-8 to CCT-10)".
- What is wrong: CCT-7 belongs to no Communication Tier. Where FTL communication starts is given three ways: "CCT-7 to CCT-9 ... FTL communication governance" (:322), Tier 4 at CCT-8 to CCT-10 (:458), and "CCT-9+ requires FTL communication architecture" (:1030); Part 21's only mention of FTL communication is a CMS-units note (`society-civilization-law/SKILL.md`:1264), so no other Part fixes the threshold. An agent asked what a CCT-7 civilization's communication tier is, or at which CCT FTL communication exists, must guess.
- STRUCTURAL: yes.

**SK14-F05 | Minor | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:248** (Area 5.1)
- Quote: "Substrates are ordered from most durable to most volatile".
- What is wrong: the table does not run in that order. ISS-6 "Decades to centuries (fragile)" (:257) sits above ISS-7 "Centuries to millennia" (:258) and ISS-8 "Near-permanent" (:259). The codes ISS-1 to ISS-10 are the fixed labels, so nothing downstream breaks; the sentence is simply false of the table.
- STRUCTURAL: yes (wording).

**SK14-F06 | Minor | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:55 to :56** (P24-9)
- Quote: "assassination preparation (intelligence collection preceding targeted killing) ... Each form has distinct mechanics and consequences governed in Area 17."
- What is wrong: P24-9 names five forms (disinformation, selective disclosure, leverage, assassination preparation, propaganda) and says Area 17 governs them all. Area 17 has three headings (17.1 Disinformation, which lists Selective Disclosure as one of its three types; 17.2 Leverage; 17.3 Propaganda), and the Overview (:21) lists Area 17 as "disinformation, leverage, and propaganda". Assassination preparation is governed in Area 14.2.
- STRUCTURAL: yes (wording).

**SK14-F07 | Minor | category 1 | `skills/society-affiliation-law/SKILL.md`:1486** (Area 28 row "Canon authority and ledgers")
- Quote: "bond class classifications" and "bond class reclassified" ... "routing to both the character's ledger Section 7 and the relevant faction ledger".
- What is wrong: (a) "bond class" is defined nowhere in canon (Grep of `.claude/skills` and `.claude/guardrails`: this line only), yet "bond class reclassified" is named as a trigger of the mandatory Post-Write Ledger Update, so an agent cannot tell what event it means. (b) The routing names only the character ledger Section 7 and `ledger-people-society-faction`; Part 23's own Areas 9.3 and 27.3 and `ledger-schema-law` Area 2.11 (:1180 to :1188) make the pair row (Registry B) of `ledger-people-society-affiliation` the home of a pair's position and say a change updates it at Gate 2, which this row omits. The wording looks left over from an earlier, character-bond scope (compare F08).
- STRUCTURAL: yes.

**SK14-F08 | Minor | category 3 | `canon-manifest/domain-map.json`:141 to :145** (Part 23 entry)
- Quote: `"sub_domains": "Character-to-faction/civilization bonds, affiliation mechanics"`.
- What is wrong: the skill's own header (`society-affiliation-law/SKILL.md`:10) is "Inter-Faction Affiliation and Relationship Governance", and `ledger-architecture-map.json`:38 to :40 describes the folder as "Affiliation agreements, faction-pair rows and combined-force files". The domain map names character bonds and civilization bonds (the latter belongs to Part 21; Part 23 Area 20 only says how a civilization's CCT constrains faction affiliation) and omits the Part's main subject, faction-to-faction affiliation. `guardrail-domain-ownership.md` tells agents to route by this map.
- STRUCTURAL: yes.

**SK14-F09 | Minor | category 3 | `canon-manifest/skill-index.json`:4097 to :4618 and `dependency-graph.json`:395, :409** (dependency records for Parts 23 and 24)
- Quote: Appendix A of both skills (Part 23 :1522, Part 24 :1048): "The Part-to-Part dependency edges (with HARD and SOFT strength) are held once in `canon-manifest/dependency-graph.json`".
- What is wrong, one root cause (the dependency records are not kept level with the skills): (i) the graph records two HARD edges that my Parts' `related` arrays do not carry: 23 depends on 22 ("Faction-character affiliation governed by Part 22 faction structure", graph :395 to :400) and 24 depends on 31 ("Integration-model knowledge is synergy-sensitive (Part 31 Area 21.14)", graph :409 to :414); Part 23's `related` holds only the SOFT 17 edge and Part 24's only the SOFT 22 edge (the index expands HARD edges elsewhere: 1,221 HARD entries). (ii) The 24 to 31 edge cites Part 31 Area 21.14, "CS%/TS% Governance: Update Protocol, Commands, and Audit" (Part 31 :1895), which has no information-secrecy content; the matching text is Part 31 Area 18 line 1309 (its "Canon-Part 24" row) and Part 24 Area 4.1. (iii) The graph holds 5 edges touching Part 23 (23 to 17 SOFT, 23 to 22 HARD, 23 to 1 HARD, 37 to 23 SOFT, 42 to 23 SOFT) and 8 touching Part 24, while Part 23 Area 28 has 29 Part rows and Part 24 Area 26 has 31; most dependencies the tables describe, including the stated "Bidirectional Active" pairs with Parts 24, 25 and 39, have no edge, so Appendix A's sentence is not borne out (likely the same boilerplate in every skill).
- STRUCTURAL: yes.

**SK14-F10 | Info | category 1 | `skills/society-information-and-secrecy-law/SKILL.md`:280 and :423** (Areas 6.1 and 8.6)
- Quote: "Cultivation Compartmentalization ... Soul Form rung or above" and "Soul Compartment Lock ... standard security practice for all cultivators carrying Tier I intelligence".
- What is wrong: one technique (locking memories behind qi barriers that need the holder's deliberate activation) is stated twice under two names. 6.1 gates it at the Soul Form rung (True God, per Part 4 Area 2.2); 8.6 gives no gate and says every cultivator carrying Tier I intelligence uses it. A reader can resolve it by taking the 6.1 gate, so Info.
- STRUCTURAL: yes.

**SK14-F11 | Info | category 1 | `skills/society-affiliation-law/SKILL.md`:984 and :1515** (Areas 15.7 and 28)
- Quote: "a bank or trading house working across civilization boundaries needs treaty recognition of its charter (Part 22 Rule 11.3.4)" and "the faction-scale synergy access gating (Part 31 Area 8)".
- What is wrong: two cites say more than their target. Part 22 Rule 11.3.4 (`society-faction-law/SKILL.md`:655 to :656) covers "Banking factions" only; Part 22 Area 10 has no matching rule for trading houses. Part 31 Area 8 is the "Civilization Tier Synergy Access Table" (:652), a per-CCT table, not faction-scale gating (Part 31's faction-level material is in Areas 12 and 18). Neither misleads on outcome.
- STRUCTURAL: yes (wording).

**SK14-F12 | Info | category 1 | `skills/society-affiliation-law/SKILL.md`:306** (Rule 4.7.2)
- Quote: "Unit sizes and ranks follow `reference-military-organization-and-rank`".
- What is wrong: the cited skill says (its :9 and :21) "no canon authority whatsoever" and "must never be cited as canon", and `guardrail-consolidated-skill-reading.md`:47 to :49 says the same. A canon Rule that tells agents to follow it is in tension with all three. Part 37 Registry C (`ledger-schema-law/SKILL.md`:1195, "named from the shared ladder of `reference-military-organization-and-rank`") does the same, so the copies agree; the author may want the reference skill's header to say it is the standard Rule 4.7.2 points to. Reported once.
- STRUCTURAL: yes.

## FOR ANOTHER INSTANCE

- `guardrails/authority/guardrail-consolidated-skill-reading.md` gives the canon skill count as 43 (:12), "the 42" (:48) and "the 39" (:65 and :67); `guardrails/_index.md`:95 says "42 in total"; `skills/reference-military-organization-and-rank/SKILL.md`:21 says "forty consolidated canon skills". (CG01, and the SK instance that owns the reference skill.)
- `guardrails/audit/guardrail-fcia.md`:9 to :17 lists sixteen dimensions "FC-1-FC-16" in order but numbers only FC-15 and FC-16; skills cite FC-7, FC-9 and FC-13 (Part 23 :1487), which can be resolved only by counting positions (I did: Affiliation/Social, Consequence, Cross-Event Continuity). (CG01.)
- `canon-manifest/skill-index.json` and `dependency-graph.json` disagree on edges into my Parts: the index has a Part 44 to Part 24 SOFT edge (index :14080, "an ambush needs information") that the graph lacks; the graph has 37 to 23, 37 to 24, 39 to 24, 36 to 24 and 28 to 24 edges that the index lacks. (CM01.)
- `skills/character-consequence-law/SKILL.md`:193 gives "Fundamental betrayal (of sect, master, sworn bond)" as CSS-6 to CSS-7 while Area 8.4 (:478) gives sect and faction betrayal as CSS-6 to CSS-8. (The SK instance that owns Part 27.)
- `.claude/temp/starward-codex-canon-paths.patch` (lines 1414 and 1416) carries a copy of Part 23 text; a stray file in `temp/`. (HA instance for temp.)

## NOT READ

None. Both skill files and both manifest row ranges were read from first line to last.

## Counts

Critical 0 · Major 0 · Minor 9 (F01 to F09) · Info 3 (F10 to F12). Category 1: 7 Minor + 3 Info; category 3: 2 Minor (F08, F09).
