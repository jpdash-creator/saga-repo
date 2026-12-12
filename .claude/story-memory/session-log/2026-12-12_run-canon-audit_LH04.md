# /run-canon-audit 2026-12-12: instance LH04 log

- **Instance:** LH04
- **Lane:** ALCA Mode B, ledger-facing (read-only)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-12
- **File group (read in full):** `E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\hercules.md` (262 KB, 1,188 lines)
- **Templates:** Part 37 Area 2.3 Hero (ledger-schema-law SKILL lines 406-441) with Area 2.1 Side Character (114-383); Area 5 Field Classification (2272-2299); Part 39 Area 41 (character-behavioral-synthesis-law SKILL lines 5801-6028) for Sections 11 and 12.
- **Cross-checks made:** `ledger-character-hero/_index.md` (owned by LH01; Hercules row and the summary rows only), `ledger-worlds-calendar/_index.md` Birth Years table, `ledger-named-moves/_index.md`, `ledger-manuals/personal/hrc-manuals.csv`, `hrc-moves.csv`, `character-kits.csv`, `characters.csv`, the location, faction and hero files the ledger points at, Parts 3, 4, 16, 29, 30, 39, 42 by targeted Grep, and the retained Chapter Specs 002, 006 and 008 by targeted Grep.

## Reads done before the file

`.claude/temp/run-canon-audit-protocol.md`, `.claude/guardrails/_index.md`, `guardrails/audit/guardrail-canon-scorecard.md`, `guardrails/audit/guardrail-alca.md`, `guardrails/ledger/guardrail-ledger-schema-law.md`, `guardrails/ledger/guardrail-ledger-update-law.md`, `guardrails/authority/guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`, the schema templates named above.

## COUNTS: Critical 0 · Major 1 · Minor 6 · Info 3

## Findings

### LH04-F01 | MAJOR | category 7 | AL-2 Cross-Part Consistency, AL-1 | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:189` (Section 1, Registration notes, the bullet "Rules 29.2.1.1b and 29.2.1.1c")
- **Quote:** "contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended) and stay barred in narration"
- **What is wrong:** the bracketed note restates the Canon Amendment of 2026-10-08 and ends "a later agent's example line obeys the em-dash ban and may use contractions". That allowance was reversed on 2026-10-16. Part 29 Rule 29.2.1.1c (`skills/narration-dialogue-and-social-interaction-law/SKILL.md:75`) reads "Contractions: Barred in Narration AND in Dialogue, Mandatory (Canon Amendment 2026-10-16, reversing the Canon Amendment of 2026-10-08)". The same bullet's first sentence says "contractions are categorically prohibited", and Evolution Entry 7 (`hercules.md:1178`) says "no contraction (Rules 29.2.1.1c and 29.2.1.7a)". The file is read "before drafting a line of his speech" (line 27), so the note steers a drafting agent toward a Gate 1 Check #4 FAIL. It is a stale rule that steers, hence Major.
- **Fix for the author's decision:** replace the bracket with the current rule (barred in narration and in dialogue, Canon Amendment 2026-10-16).
- **Also at (Grep count 1 each, not audited by me):** hero `aalia.md`, `aegon.md`, `aeries.md`, `bison.md`, `valia.md`, `varys.md`; side `corin-vale.md`, `doran-fell.md`, `edran-voss.md`, `isolde-farrow.md`, `kellan-rothe.md`, `maren-cole.md`, `ossian-kade.md`, `tamsin-holt.md`, `vaneth.md`, `yun-ashvale.md`. `varya.md` and `ledger-character-villain/` have no hit.

### LH04-F02 | MINOR | category 7 | AL-4 Format | STRUCTURAL: no (yes only if the author chooses to amend Part 37 to match the files instead)
- **File and line:** `ledger-character-hero/hercules.md:1-1188` (whole file); examples at Section 5 `:320-337`, Section 6 `:349-352`, Section 7 `:369-370`, Section 9 `:491`, Section 14 `:1166-1170`
- **Quote (the schema, `skills/ledger-schema-law/SKILL.md:424`):** "A field the hero file lacks is added when the hero is next touched at Gate 2"
- **What is wrong:** fields that the Part 37 Area 2.3 hero-only list and the Area 2.1 template define are absent. A Grep of hercules.md (and of the whole hero folder) for Lifespan Stage, Presence, Realm History, WU Class, Combat Power Estimate, Primary Combat Style, Fusion Moves, Notable Techniques, Combat Weaknesses, Peak Performance Conditions, Psychological Baseline Health, Resolved Wounds, Heart Status, PIS Event History, Current Psychological State, Psychological Combat Modifier, Consequence History, Outstanding Debts, Relational Consequence Map, Faction Rank or Position, Significant Others, Relationship History, Treasury and Wealth, Surviving Catalyst Events, Current Stakes, Narrative Function, Arc Trajectory and "Reset note" returns no match (the same Grep finds them in the skill at lines 425-433). Also: Section 7 relationship lines carry no Trust Capital word (no match in any hero file); Section 9 is headed "Arc Status (B/L)" where the template reads "Narrative Role and Arc Status (B/L)"; Section 14 has no "Reset note" line; Section 6 Pending Consequence Cascades give the event only, with no earliest and no latest point. Area 5 (`SKILL.md:2290`) says the eight heroes "are backfilled now".
- **Severity reasoning:** between Major (the scorecard names ledger schema drift) and Minor. Taken as Minor because the guardrail's own repair rule (add the field, `OPEN-AREA`, when the hero is next touched at Gate 2), together with the hero-ledger freeze that needs the author's permission for an edit, means no value is wrong and no agent is steered wrongly.
- **Also at:** the other seven hero files (Grep found none of the field names in `ledger-character-hero/`).

### LH04-F03 | MINOR | category 7 | AL-4 Format | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:995` (Section 11.3a Owed Beats)
- **Quote:** "| Rule | Code | Not yet established in prose |"
- **What is wrong:** Part 39 Area 41.1 (`skills/character-behavioral-synthesis-law/SKILL.md:5882`) gives the table as "Rule | Code | Shown in Area", and Rule 39.41.5.2 gives each cell as "Shown in Area P.S.N.CCC.AA or OPEN". The third column header and all four cells (lines 997-1000) read "Not yet established in prose". The footer (line 1002) says "Each line stays OPEN until an Area shows it", but neither header nor cells use OPEN or "Shown in Area". The table is whole (header, separator, four rows); only the label and the token differ, so it steers nothing but the Post-Write Ledger Update will write an Area reference under a header that does not say so.
- **Also at:** `aalia.md:943`, `aegon.md:1037`, `aeries.md:914`, `bison.md:1079`, `valia.md:1033`, `varya.md:954`, `varys.md:1001` (same header).

### LH04-F04 | MINOR | category 7 | AL-1, scrub damage (a pointer to rows that no longer exist) | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:1140` (Section 12 footer)
- **Quote:** "PLANNED rows P1–P6 execute per the 11.6 map; execution appends a new row and never edits these."
- **What is wrong:** the Section 12 log (`:1127-1128`) is empty to its header, as `/clean-slate` and Part 39 Rule 39.41.6.2 require, so rows P1 to P6 do not exist. The schema footer (Part 37 Area 2.1; Part 39 Area 41.2) has no such clause, and Part 39 Area 41.2 says the clean rewrite folded earlier log rows into the body and "no row is restored". The clause points at rows that are not there. It steers nothing, since the drift map (11.6) holds the plan.
- **Also at:** hero `aalia.md:1058`, `aeries.md:1021`, `bison.md:1230`, `valia.md:1153`, `varys.md:1122`; side `bastion-crowe.md:941`, `bramwell-cog.md:971`, `brannic-ost.md:923`, `corin-vale.md:945`, `doran-fell.md:895`, `edran-voss.md:917`, `isolde-farrow.md:907`, `kellan-rothe.md:1104`, `maren-cole.md:950`, `ossian-kade.md:917`, `selene-marrow.md:915`, `tamsin-holt.md:920`, `vaneth.md:1019`, `yun-ashvale.md:956` (Grep hits, not audited by me).

### LH04-F05 | MINOR | category 7 | AL-5 (same fact stated two ways), AL-8 | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:229` (Section 2, Primary Weapon Classification)
- **Quote:** "Additional weapon forms (Spear, Scythe, Halberd) reserved for later Phases per formal Canon amendment"
- **What is wrong:** the same file names the other forms "Spear (SPR), Saber (SAB) and Halberd (HAL)" at `:282`, "available but sealed (author ruling 2026-10-05)". The Manual Ledger agrees with line 282: `ledger-manuals/characters.csv:6` lists weapon types `HTH;SPR;SAB;HAL`, and `character-kits.csv:21` (PER-HRC-03) is a saber text. No skill contains the word Scythe (Grep of `skills/`: 0 matches), and it appears in no other hero file. Line 229 also says "reserved for later Phases" where line 282 says available but sealed. An agent reading Section 2 could coin a scythe.

### LH04-F06 | MINOR | category 7 | AL-1 / AL-5 (dangling reference); possibly scrub damage, cannot tell from disk | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:548` (Section 11 header note)
- **Quote:** "the E-numbers cited in this ledger are its own numbered evidence points"
- **What is wrong:** 78 lines of the file cite an E-number as the evidence behind a registered value (Grep count of lines matching `\(E[0-9]+[,)]` = 78; e.g. `:585` "(E4)", `:597` "E11 threat condition, E22 Part 30 S4 canon"). The note says the numbers are this ledger's own points, but no list of E1 to E27 exists anywhere in the file (Grep for a line that defines E1, E4 or E11: no match; the hero folder has no `_log` file). Part 39 Rule 39.45.1.2 accepts as evidence only a named ledger section, an established prose line, a registered prosodic signature or a named canon Part rule, so an E-number that cannot be looked up cites nothing. It steers nothing, since each registered value is written out in full.
- **Also at:** `valia.md:574` carries the same note (4 citations); no other hero file cites E-numbers.

### LH04-F07 | MINOR | category 7 | AL-5 / AL-2 (ledger against Part 30) | STRUCTURAL: no
- **File and line:** `ledger-character-hero/hercules.md:526-529` (Section 9, the "PHASE 1 SETUPS CARRIED" block)
- **Quote:** "PHASE 1 SETUPS CARRIED (Part 30 Phase 1 Setups and Payoffs Table; open obligation until paid)"
- **What is wrong:** the block lists rows 2, 3 and 10. Part 30's table (`skills/narration-novel-macro-story-law/SKILL.md:844-845`) names Hercules as carrier of row 11, "Carried by: The four rulers; Hercules and Bison; the villagers", and of row 12, "Hercules and Bison; the four rulers" (row 13 says the edge Hercules carries is "not revealed"). The block describes itself as an "index of Part 30 text", so two rows that name him are missing. No rule requires the block, and it adds no canon fact, so it is incomplete rather than wrong.
- **Also at:** `bison.md:631-633` lists the same three rows (rows 11 and 12 name Bison too); the four rulers' files carry rows 4 and 10 (`varys.md:553` alone adds row 13).

### LH04-F08 | INFO | category 7 | AL-1
- **File and line:** `hercules.md:1175` (Section 14, Evolution Entry 4)
- **Quote:** "a correction of Entry 3's quoted example lines only"
- **Observation:** Entry 3 (`:1174`) holds no example lines of speech now, so the correction points at text that is gone. Entry 4 is append-only and harmless; nothing steers from it.

### LH04-F09 | INFO | category 7 | AL-5 (dates)
- **File and line:** `hercules.md:1180` (Evolution Entry 9) against `:950` (11.2 row 6), `:658` and `:1062`
- **Quote:** "the origin cell of Signature 6 reads, as amended on 2026-10-22, that the two spoke against the charge and were not believed"
- **Observation:** the other three places date the amendment of that origin cell "Author ruling, 2026-10-21". The two dates may both be true (ruled on the 21st, recorded on the 22nd); the ledger does not say so.

### LH04-F10 | INFO | category 7 | AL-4 (labels)
- **File and line:** `hercules.md:1006-1017` (11.4) and `:227` (Combat Level Advantage)
- **Observation:** the 11.4 table holds ten custom contexts; Part 39 Area 41.1 (`SKILL.md:5890-5899`) lists eight (Alone, With a superior, With a subordinate, With a child, In ceremony, In danger, On another faction's ground, Under observation), so ceremony, subordinate, foreign ground and observed have no row (some are covered by codes elsewhere, e.g. `B39-L20-HANDS-99`, `B39-L19-GUEST-99`). The Combat Level Advantage line cites "(Part 3/5)" where Part 37 Area 2.1 cites Part 16 Rule 16.16.4.2; its value, +3 minor steps, is inside that rule's "2 or 3 minor steps" and equals Part 30 row 13.

## Checked and clean (evidence)

- **AL-6 forbidden realm vocabulary:** Grep of the ten forbidden terms (and "Nascent") over hercules.md: every hit is on line 261, inside the "Always-Forbidden Terms" prohibition list. Lawful; no Critical.
- **Clean-slate residue:** Grep for `Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block` returned 49 line hits, each judged. All are rule text (prose rails, schema footers), open-state wording ("not yet established in prose", "Paid on the page at: not yet"), or plan references; none records written prose. No `as-built`, `rollback`, `(Ref: 1.`, `COMPLETED`, `DRAFTED`, `Last Sync` or `Area block` hit at all. The "Chapter 8 hour", "Chapter 002" and "Chapter 006" lines are plan references: the retained specs carry them (`chapter-008-spec.md` is titled "The Hour Nobody Watches" and holds the 2026-10-21 and 2026-10-22 rulings; `chapter-006-spec.md:88,385,490,842` names Double Heave, Overbearing Force and Shoulder Ram; `chapter-002-spec.md:134,200,210` the bare first name and `:700-701` the waiver of Rule 29.12.1.3).
- **Story-start state:** Section 13 reads "none recorded at story start" in every field and in the wounds row; First Area Appearance, First On-Page Appearance and Also On-Page read "Not yet established"; Section 10 and Section 12 (log, Deferred, Superseded) are empty to their headers; Drift Count 0; 11.3 "Used this Section: no" and "paid on the page at: not yet"; Section 14 Area Ref cells read "not yet shown".
- **Tables whole (AL-4 scrub damage):** 107 table lines, every row with its header's cell count (44 three-column, 6 four-column, 28 five-column, 3 six-column, 10 seven-column, 14 nine-column, 2 eleven-column; Grep by pipe count, total equals `^\|` count 107).
- **Section 11 tallies:** 291 register lines (`^- \`B39-L`), `[ASKED]` 45, `[DERIVED]` 215, `[N-A]` 31 (sum 291), `[SIGNATURE]` 13; layer ranges L01-L09 78, L10-L19 84, L20-L29 94 (L25 16), L30-L36 35, all equal the stated layer sums; the 11.2 table's 13 rows span 10 Layers (L08 2, L23 2, L24 2) with 2 immutables (THE PLANTING, THE WATCHING); 11.6 has six rows with rows 1 and 5 `[N-A]`; 11.4a holds the five relational entries the L14 lines name (Bison, Zeus, Nandi, young protagonists, village); Evolution Entries numbered 1 to 12 without gap and every "Entry n" pointer lands.
- **`_index.md` row (LH01 owns the file):** `ledger-character-hero/_index.md:37` agrees cell by cell (name, Hero — Co-Equal Protagonist, First Area "Not yet established", file, "Active — alive but lost and suppressed", 2026-12-11, CS 70%, TS 50%, current and end-state levels, v1.0 P39 REGISTERED, Scene-Ready Yes, Motive Seed 2026-10-06); the summary rows at `_index.md:67-71`, `:103` (36/36, 291/291, 13/12, 6/6), `:128` and `:189` agree with the file.
- **Birth year and age (calendar ledger, "Birth Years of the Eight Heroes", `ledger-worlds-calendar/_index.md:156`):** Hercules age 28 on Phase Day 1, birth year 1218, birthday OPEN-AREA. hercules.md holds the age only (28 at start, 37 at end, 28 + 9), as the calendar note says the hero ledgers do (birth year 1246 minus the age). No conflict. Part 30 agrees (28, 37; Champion Level 8 High to Ruler Level 7 Low; arc vector "The Fallen God Finds His Ground"; setups rows 2, 3 and 10 as stated).
- **Manual Ledger:** `character-kits.csv:19-22` PER-HRC-01 to 04 match `hercules.md:278`; `:38-43` the six CMAN rows (BAS-BDY-001, BAS-STR-001, BAS-STR-003, BAS-STR-004, INT-STR-007, ADV-STR-001, mastery Expert) match `:280` and `:842`; `characters.csv:6` (Demigod L1 Mid, Champion L8 High, `SIG;CAT` blocked, date 2026-10-05 = the author ruling cited at `:282`) matches; `hrc-manuals.csv` has four manuals with 15 + 12 + 11 + 10 = 48 moves and `hrc-moves.csv` has 48 data rows (49 lines with header); `first_area` reads "Not yet established". The Seal rule at `:272` and `:282` matches Part 42 Rule 42.3.4.2 (Signature and Catastrophic blocked, Elite Latent).
- **Named Moves registry:** `ledger-named-moves/_index.md:88,136,138,140,144,145` name hercules.md as user through "the Cultivation Manual Kit line of §3", First Area "Not yet established"; hercules.md §3 (`:280`) holds that line and "no move block", so the two sides point at each other. CMAN-BAS-STR-003 is in the kit and has no register row; rows exist only for named moves, so that is lawful.
- **Pointers that land:** `bison.md` (and its exception blocks and `B39-L18-WEIGHT-05`), `aegon.md` (`B39-L02-PEOPLE-07`), `varys.md` and `valia.md` (palette), `ledger-worlds-location/greenhollow-cross.md` (Azure Sky ground, `:24`), `sol-star-system.md` §2 (Layered Suppression Model, `:49`; Lock at Core Assimilation Level 3 Mid), `azure-sky-kingdom.md`, `nine-suns-continent.md`, `saha.md`, and the Azure Sky Relational Address System block (`ledger-people-society-faction/azure-sky-kingdom-state.md:326`, open item 13 at `:332`).
- **Part 3, 4, 16, 42 terms and figures:** Mortal Tier 2 ladder Senior, Warrior, Champion, Ruler, Monarch; Xiantian ladder Demigod, Void God, True God, Absolute God; Core and Divine Realm names; "Demigod Level 1 Low is 100 times an Unawakened human" (Part 3 Area 1.6); Soul Sensitivity 4 Profound on a 0 to 5 scale; Part 14 Area 4.1 Soul Sense range; Part 16 Rule 16.16.4.2 Combat Level Advantage 2 or 3 minor steps; Rules 42.7.5.2 and 42.12.4.3 exist.

## READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\hercules.md (1188 lines)

NOT READ: none.

## FOR ANOTHER INSTANCE

- The owners of `ledger-character-hero/` (other seven files) and `ledger-character-side/` (14 files): the shared residue of F01 (stale contraction note), F03 (11.3a header), F04 (PLANNED rows P1–P6 footer), F02 (hero-only fields and Trust Capital absent from all eight hero files) and F07 (setups block lags Part 30 rows 11 to 14), with the file lists above.
- Skill instance for Parts 37 and 39: `skills/character-behavioral-synthesis-law/SKILL.md:5862` says "Part 37 Area 2.1 carries the same columns" for the four L34 columns, but `skills/ledger-schema-law/SKILL.md:293` gives the Signature Set table five columns (the L34 codes sit inside the Origin cell). The hero ledger follows Part 37.
- Skill instance for Part 30: `skills/narration-novel-macro-story-law/SKILL.md:441` ("which kingdom's territory it lies in stays open for the first Area") and `:845` ("Whose territory the village is stays OPEN-AREA (the ledgers keep it AUTHOR-PENDING)") lag the ledgers, which record the author's answer (Azure Sky ground, 2026-10-06 and 2026-10-07: `greenhollow-cross.md:24`, `hercules.md:393` and `:464`). The general trade-as-title question stays AUTHOR-PENDING in the ledgers.

## Protocol note (rule 8)

One verification Grep, run with path `.claude\story-memory` and a glob that did not exclude `session-log/`, listed matches in two other instances' logs (`..._LH03.md`, `..._LS07.md`). Only the matched phrase "PLANNED rows P1" was returned; nothing else of those logs was read, nothing was used, and later Greps were confined to ledger folders.
