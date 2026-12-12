# /run-canon-audit LF02 log (2026-12-12)

- **Instance:** LF02
- **Run:** /run-canon-audit of 2026-12-12 (read-only audit instance; this log is the only file written)
- **Lane:** ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-12
- **File group** (under `E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\`):
  - `gale-kingdom-military.md` (227 KB, 934 lines)
  - `gale-kingdom-state.md` (166 KB, 697 lines)
- **Template:** 2.6 Faction (`skills/ledger-schema-law/SKILL.md` lines 669-762); Area 1 (32-111) and Area 5 (2272-2299) also read.
- **Other checks:** LF01 owns the folder `_index.md` (Grep for my two rows and compare); ranks and unit structure against `skills/reference-military-organization-and-rank/SKILL.md` by Grep; Collective Behavior Code block against Part 39 Area 41.4; every named member against the character ledgers' index files.

## Status: COMPLETE

Both files read in full. NOT READ: none.
Counts: Critical 0, Major 0, Minor 8, Info 4.

## Reads done

- Protocol `temp/run-canon-audit-protocol.md`; `guardrails/_index.md`; `guardrail-canon-scorecard.md`; `guardrail-alca.md`; `guardrail-ledger-schema-law.md`; `guardrail-ledger-update-law.md`; `guardrail-prohibited-creative-acts.md`; `commands/clean-slate.md`.
- Schema template 2.6, Area 1 and Area 5 of `skills/ledger-schema-law/SKILL.md`; Part 37 Area 2.5 (Kingdom-State template, to see which template the state file follows); Part 39 Area 41.4 (`character-behavioral-synthesis-law/SKILL.md:5977-6006`); Part 22 Area 5.1 to 5.4 (`society-faction-law/SKILL.md:307-367`); the reference skill's heading list and R3.1, R10 (`reference-military-organization-and-rank/SKILL.md`).
- Targeted cross-reference reads (Grep or short read): the folder `_index.md` (lines 1-93), `ledger-character-side/_index.md`, `ledger-character-hero/_index.md`, side files `gunnar-stavik.md`, `magnus-dalsen.md`, `brannic-ost.md`, `vaneth.md`, hero files `aeries.md`, `aalia.md`, `aegon.md`, `northern-accord-expeditionary-wing.md`, `azure-sky-kingdom-state.md`, location ledgers, `ledger-worlds-kingdom-state/gale-kingdom.md`, `ledger-worlds-calendar/_index.md`, `ledger-worlds-distance/_index.md`, `ledger-people-society-affiliation/northern-accord.md`, and the specs `chapter-005-spec.md`, `chapter-006-spec.md`, `chapter-009-spec.md`, `part-2/chapter-001-spec.md`.
- Protocol note: one Grep in count mode ("Hourline|Kite Line") over `story-memory/` listed three session-log file names with counts. No session-log content was read or used.

## Findings (consolidated; one root cause is one finding)

**LF02-F01 | Minor | Cat 7 | AL-1 and AL-2 (Part 22 Area 5.4 copy applied in part) | `gale-kingdom-military.md:345`, also at 141, 147-149, 153, 156, 233, 238**
- Quote (345): "TACTICAL COMMAND — Major (battalion; the Flightcraft arm) · Captain (company; cutter squadron; Flightcraft squadron; battalion second)"
- What is wrong, in three parts of one root cause (the file's copy of the Part 22 Area 5.4 table was brought in line with Part 22's amended table in some places and not in others):
  (a) Internal contradiction. The §6.7 chain diagram files Captain under Tactical Command. The file's own tables put Captain at Unit Command: line 149 (§6.1 tier table), 177 (rung 9, "Captain | Unit Command | a company"), 208 (§6.2 Company row), 238 (§6.3 Squadron row), 262 (§6.4 Squadron row). The reference skill makes Unit Command the rule: `reference-military-organization-and-rank/SKILL.md:606`, "the company Captain and the Captain of an air squadron sit at Unit Command, and a ledger that labels either at another tier is corrected to Part 22 Area 5.4".
  (b) Stale copy. Line 141 says "Part 22 Area 5.4 as it stood when this file was written". Floor column at 147-149 reads "Senior minor realm", "Mid minor realm", "Lower realm competence", and line 156 says the floors are "exactly as canon expresses them". Part 22 now reads "Upper band, below Strategic Command", "Middle band", "Lower band" (`society-faction-law/SKILL.md:360-363`, column marked "(indicative)"). The words "minor realm" are in no skill (Grep of `skills/`, no hit), so they are not a Part 3 term either.
  (c) Count and naval tier. Line 233: "Canon supplies the naval titles at five of the seven tiers — Grand Admiral, Admiral, Commodore, Captain, Lieutenant, Petty Officer". The list names six, and Part 22's Naval column now carries a title at all seven tiers (Seaman too, `SKILL.md:357-365`). Part 22 puts the naval Captain at Tactical Command (`SKILL.md:362`) while §6.3 line 238 and §6.1 line 177 put the cutter-squadron Captain at Unit Command, and the copy note at line 153 says that placement is made "to match".
- Severity reason: Minor, not Major. Four tables and the reference agree on Unit Command, the file dates its copy, flags the placement `[DERIVED]` for Check #21, and no realm is assigned to any post. If the author wants the naval Captain at Unit Command, the alternative is a Part 22 amendment (then STRUCTURAL would be yes).
- STRUCTURAL: no

**LF02-F02 | Minor | Cat 7 | scrub damage or pointer with no target named | `gale-kingdom-military.md:887`, also at 27, 571, 847, 885, 888 (twice), 909 (twice), 910, 930; `gale-kingdom-state.md:216`, 598**
- Quote (887): "the Whistledeep mine escort of Chapter Spec, a Captain of the Windward Host and five warriors"
- What is wrong: these passages say "Chapter Spec" with no chapter named ("because Chapter Spec puts a mine escort", "a Windward Host patrol that Chapter Spec plans", "(Chapter Spec, section 5.0b R5)", "of the confirmed Chapter Spec, the author's ruling of 2026-10-18"). A reader cannot tell which spec. By Grep the targets are: Whistledeep, THE RECITAL and the Ridgewatch patrol, `phase-1/section-1/part-1/chapter-005-spec.md`; the Settled note "Whole spec, address of Gale people (supersedes ledger text)", `chapter-005-spec.md:757`; section 5.0b R5 of 2026-10-31, `phase-1/section-1/part-2/chapter-001-spec.md:154` (Ref 1.1.2.001). Lines 70, 88, 531 and 540 name "Chapter 009" and resolve. A number may have been cut by the scrub, since the same bare form shows at `aster-house.md:89`, `redhaft-vanguard.md:9` and `azure-sky-military.md:170`; but `ledger-character-side/_index.md:66` still reads "Chapter Spec 1.1.1.009", so some numbers survived.
- Severity reason: Minor, not Major. The targets exist and can be found by Grep; nothing steers wrongly.
- STRUCTURAL: no

**LF02-F03 | Minor | Cat 7 | run-together or doubled sentences (edit artifacts or scrub cuts) | `gale-kingdom-state.md:433`, also at the places below**
- Quote (state 433): "the name inside those title-forms ** the name inside those title-forms may be the wind-name for anyone over fourteen". The clause "for a student under fourteen the birth name is used because nothing else exists" appears twice in the same paragraph.
- Also at, state file: 241 "the hearers named aloud This is a **term** fact"; 243 "will be read as one;  the first half stands: a wind-name used where the matter carries no sworn weight is a claim that it does, an escalation"; 315 "**This enters them.**  in an official court ruling"; 330 "Nothing in the rule lets a child enter hearing **What a pre-rite child does"; 334 "must be wind-named**,  because"; 516 "under §G16.1**  the birth name; the wind-name only if"; 582 "2.  is the matter an official court ruling"; 609 and 616 "(kept by the author,)".
- Also at, military file: 364 "rather than internal ones.3. **A FIELD COMMANDER'S AUTHORITY"; 503 "orders move.** so **the Gale side of the Wing performs"; 545 "item 20 is untouched** the author ruled that HOLDING a wind-name stays required"; 612 "**Yes → SWORN REGISTER. ** the act carries the weight"; 634 "2.  a soldier who uses birth names at a commission"; 727 "the rest of this bullet stands §G16.2.5 condition 1 is the requirement".
- What is wrong: a list item glued to the line before it, sentences that start in lower case after a full stop, a missing full stop or connector, and one doubled clause. The meaning is recoverable. They look like the product of the 2026-10-18 and 2026-10-31 edit rounds (the wind-name ruling); the scrub cannot be excluded as the cause.
- STRUCTURAL: no

**LF02-F04 | Minor | Cat 7 | AL-1 (rung word used for a body the file says has none) | `gale-kingdom-military.md:893`**
- Quote: "that this captain's death costs her company its standing orders"
- What is wrong: the same block says at line 887 that for the Whistledeep escort "no rung or unit name is coined for it", and the escort is a captain and five warriors (lines 885, 888). §6.2 fixes a company at 110-130 and the file's rule is "Scale is never ambiguous" (line 12). "Her company" gives a six-person detail a rung word. (Contrast the Aerie to Azorion escort company, which `part-2/chapter-001-spec.md:157` sizes at 110 to 130 under a Captain at Unit Command: correct use.)
- Severity reason: Minor, one phrase in a block that otherwise keeps the rule.
- STRUCTURAL: no

**LF02-F05 | Minor | Cat 7 | AL-5 (count stated two ways) | `gale-kingdom-military.md:871`**
- Quote: "Its sixteen open items are untouched, its four closed items (1, 7, 14 and 15) stay closed"
- Other side, `gale-kingdom-state.md:632`: "23 items are listed and 14 remain open; items 1, 2, 7, 13, 14, 15, 21, 22 and 23 are closed."
- What is wrong: the military file quotes the §G16.9 tally as it stood at 20 items. I counted the table rows at state lines 636-658: 23 rows, nine closed (1, 2, 7, 13, 14, 15, 21, 22, 23), 14 open (3, 4, 5, 6, 8, 9, 10, 11, 12, 16, 17, 18, 19, 20). The state file's own statements at 226, 632 and 688 agree with each other.
- Severity reason: Minor, because the count steers no action.
- STRUCTURAL: no

**LF02-F06 | Minor | Cat 7 | AL-5 (same fact in two ledgers) | `gale-kingdom-state.md:120`**
- Quote: "Gale's contribution to it is drawn from the Windward Host and rotates on postings of about a month"
- Other side: `northern-accord-expeditionary-wing.md:201` "The length of a posting is OPEN-AREA"; `gale-kingdom-military.md:482` "the length of a posting and how often a relief happens are not established here" (also 462 and 503); `brannic-ost.md:199` and `vaneth.md:292` "(length OPEN-AREA; gale-kingdom-state.md §7.4; windward-pass.md §3)", citing this very section as the source of an open length.
- What is wrong: only this line gives a length. A Grep for "about a month" over `story-memory/` finds this one hit; no ledger or spec holds the figure. The Wing file is the Wing's ledger of record (military §6.9 says so), and Part 37 Area 5 ("One owner for a fact held in two places") makes the owner's value the one to follow.
- Severity reason: Minor, because the figure is soft ("about") and OPEN-AREA lets the page set it, so no value is contradicted.
- Fix for the author: rule the length at the Wing file, or return this phrase to OPEN-AREA.
- STRUCTURAL: no

**LF02-F07 | Minor | Cat 7 | AL-4 (layout) | `gale-kingdom-state.md:13`**
- Quote: "## Section 1 — Identity and Classification (B)" (and 23, 45, 54, 64, 70, 77: Power and Structure, Resources, Affiliations and Relationships, Arc Status, Events Log, Lore)
- What is wrong: the file uses a seven-section layout that Part 37 Area 2.6 (`skills/ledger-schema-law/SKILL.md:669-753`) does not hold. The template has six sections (Identity, Classification, Key Members, Relationships, Events Log, Lore). "Resources" and "Arc Status" have no home there; Succession Mechanism, Charter Principles, Territory or Base of Operations, Peak FPT, Special Status and Economy are not fields of the file; and there is no "[L — ...]" update-trigger line under Sections 2 to 4 (Grep of `\[L — `: only lines 208 and 695). The folder index declares the layout (`_index.md:22`: "The two state files move to the Area 2.6 layout when next edited").
- Severity reason: Minor, not Major (ledger schema drift): the index declares it, the migration is tied to the next edit, and the content is complete under its own headings.
- STRUCTURAL: no (a file migration, not a schema change)

**LF02-F08 | Minor | Cat 7 | text damage ("?" for an em-dash) | `gale-kingdom-state.md:52`, also at 68**
- Quote (52): "Information Networks (Part 24):** Not yet established ? to be defined in prose."
- Quote (68): "CSS Events affecting Faction (Part 27):** None yet ? to be triggered by events written in Areas."
- What is wrong: a lost character. Every other "not yet established" cell in the folder uses the dash. Grep for " ? " finds only these two lines in both files.
- STRUCTURAL: no

## Info (not scored)

- **LF02-I01 | Info | Cat 7 | AL-4**: the military file's Section 1 has no Succession Mechanism, Territory or Base of Operations or Charter Principles; Section 2 has no Current FPT, Peak FPT, Special Status or Economy (Fiscal Constraint covers part of Economy); Section 3 is titled "Named Posts and Named Members" where the template says "Key Members". Part 37 Area 5 ("A field the template gains") makes this lawful until the file is next touched. Category, FPT and scale are carried in the header.
- **LF02-I02 | Info | Cat 7 | AL-1**: `gale-kingdom-military.md:531` (also 375) says open item 11a "is settled in practice" for the escort company, after saying earlier in the same item "this ledger records no answer to 11a ... the item stands as written until a page and the author settle it". The 2026-10-31 ruling is a plan ruling (`part-2/chapter-001-spec.md:157`, "recorded as answered in practice by the authorisation that names the defence"). Read as plan, not as a written event; the tense could mislead a later reader.
- **LF02-I03 | Info | Cat 7 | AL-8 and Part 30 P30-L8**: `gale-kingdom-state.md` names the "Three Moon Sects" at lines 224, 437, 608 and 691 only inside prohibition notes (Rule P29-13.9.2 "NOT ACTIVATED"; error row "Any Three Moon Sect address vocabulary, in any form"). These are terms named inside a prohibition, not hits. The military file names none (Grep).

- **LF02-I04 | Info | Cat 7 | AL-1**: `gale-kingdom-military.md:830` says "the acknowledgment rows and every holding rule are unchanged", while the head note at 569-577 sets the acknowledgment aside for the page (it names §6.11.12) and says "The ruling supersedes the ledger text where they differ" (571). The supersession sentence resolves it, and the matrix is kept as the record before the ruling, so nothing is scored. An agent reading the matrix alone could still reach for the acknowledgment. The state file's matrix keeps its acknowledgment rows (`gale-kingdom-state.md:553-557`) under a reading note (573) and the same kind of head note (214-222).

## FOR ANOTHER INSTANCE

1. `azure-sky-military.md:144, 219-221, 436`: the same stale floor wording "minor realm" as F01(b).
2. `azure-sky-kingdom-state.md`, `dark-moon-sect.md`, `fallen-moon-sect.md`, `full-moon-sect.md`: the older seven-section layout (F07; declared at `_index.md:22`).
3. Bare "Chapter Spec" with no chapter named (F02): `aster-house.md:89` and `:100`, `azure-sky-military.md:170`, `redhaft-vanguard.md:9`, `:83`, `:90`.
4. `skills/reference-military-organization-and-rank/SKILL.md:614` ("Division, corps and above | ... `gale-kingdom-military.md` §6.2") points at a file that names no corps; the Gale ladder ends at division (Part 22 has a Strategic Command (corps) row). Skill instance.
5. `ledger-people-society-faction/_index.md:41`: the status cell for the military file mentions THE RECITAL and the Ridgewatch exception but not the 2026-10-31 no-code ruling for the escort company and its two halts (`gale-kingdom-military.md:910`). LF01.

## Clean checks, with evidence

**File 1 — gale-kingdom-military.md**
- Forbidden realm vocabulary: Grep of the whole `ledger-people-society-faction/` folder for all ten terms (case-insensitive): no hit.
- Clean-slate residue: Grep `Gate 2|Gate 1|as-built|rollback|rolled back|(Ref: 1.|WRITTEN|DRAFTED|COMPLETED|Last Sync`: six `WRITTEN` hits are inside "UNWRITTEN" (361, 415, 433, 501, 509, 588); one `Gate 2` at 910 is a rule reference ("until the Gate 2 of the Area that first writes them (Part 38 Rule 1.3.2)"). Grep `on page|the page|established in|Area block`: all hits are plan references (Chapter 009 Area blocks 04 and 08; Chapter Spec Areas 01 and 02) or "not used on the page" rules. Section 5 Events Log is empty to its header. Lines 70 and 88: "he is not on any page".
- Plan references resolve: "Chapter 009 — The Pass Holds" = `chapter-009-spec.md:1`; Magnus Dalsen Area 08 = `chapter-009-spec.md:870`; "third round, formerly O11" = `chapter-009-spec.md:1027, 1066`; Whistledeep and THE RECITAL = `chapter-005-spec.md`; 5.0b R5 = `part-2/chapter-001-spec.md:154`; 2026-10-31 ruling = `part-2/chapter-001-spec.md:157, 162`.
- Named members vs `ledger-character-side/_index.md`: Sigrun Korth (249), Torvek Gant (250), Yrsa Wold (251), Jorund Ulm (252), Ingrith Mott (253), Egil Hurn (254), Ivar Lund (258), Sverre Vik (261), Dagmar Sund (262), Gudrun Nyland (263), Leif Bakke (264), Bjarne Strand (292): Tier D rows with the roles the file gives; Gunnar Stavik (66), Magnus Dalsen (67), Corin Vale (61), Brannic Ost and Vaneth (9, 73) present, with own files `gunnar-stavik.md`, `magnus-dalsen.md`, `corin-vale.md`, `brannic-ost.md`, `vaneth.md`; hero index rows for Aeries (34), Aalia (35), Aegon (36). `gunnar-stavik.md:18` "Captain of the Windward Host, his commission spoken for the duty"; `brannic-ost.md` and `vaneth.md` "rank not established"; `brannic-ost.md` "Host pay".
- Collective Behavior Code block (883-914) vs Part 39 Area 41.4: all fields present (Code Status, Members currently bound, Shared conduct, Greeting and deference ritual, In-group markers, Conduct toward outsiders, Conduct when the group is criticized, Induction conduct, Enforcement, For locations only, Registered deviations by member, closing "[L — ...]" line); open fields marked OPEN-AREA.
- Other pointers resolve: `ledger-worlds-location/{gale-kingdom,greater-eastern-ocean,long-coast,aerie-palace,highgale,bellway}.md`, `ledger-worlds-kingdom-state/gale-kingdom.md`, `ledger-worlds-travel/_index.md` (relay post), `northern-accord-expeditionary-wing.md` §6.3, §6.4 and Section 3, `azure-sky-kingdom-state.md` §7.9 ("seven squads doing the work of nine", line 188). Highgale and Bellway carry Code Status. Distance 320 km is `DIST-010` and `DIST-012`. Mule Stair and Seam Road have location entries (`seam-road.md`, `stirrup-ford.md`).
- Part 22 Area 5.2 (Kingdom Army row, Village Militia SCL-1 to SCL-2, System Fleet) and Area 5.3 (Royal Guard) quotes match `society-faction-law/SKILL.md:322-345`. Part 29 P29-13.7.3, P29-13.9.2, P29-13.10.1, 13.11, 13.13, 13.14 and Part 39 Rule 39.2.3.1, 39.23.1.5, 39.3.5.4 exist. Part 3 realm order Warrior, Champion, Ruler holds ("at most Champion" one realm below Ruler).
- Ladder vs `reference-military-organization-and-rank`: R10 rules 1 to 6 agree (same rung words; no Brigadier; no warrant class; "Wing" reserved to the proper name; Colonel commands the brigade; strength divergence from Azure Sky is author-ruled). Flotilla under a Commodore and squadron under a Captain match R6.1. Strength bands add up from their compositions (platoon 3 squads plus HQ = 32-40; company 3 platoons plus HQ = 110-130; battalion 4 companies plus HQ = 480-560; regiment 3 battalions plus troops = 1,600-1,900; brigade 3 regiments plus troops = 5,200-6,000; flotilla 12 cutters at 30-40 = 400-480 with HQ).
- Index rows (`_index.md:41`, `:90`) agree with the file on name, type, FPT "Not separately rated", CS% and TS% "Not separately established", ledger version 10.0, last updated 2026-12-11.
- Tables whole: Grep for table rows not ending in a pipe returns none.

**File 2 — gale-kingdom-state.md**
- Forbidden realm vocabulary: none (folder-wide Grep above).
- Clean-slate residue: Grep `Gate 2|Gate 1|as-built|rollback|rolled back|(Ref: 1.|WRITTEN|DRAFTED|COMPLETED|Last Sync`: four `WRITTEN` hits are heading words ("WRITTEN UNSOFTENED" 352, "NOT WRITTEN HERE" 485 and 522, "THE MILITARY REGISTER IS WRITTEN" 649). Grep `on page|the page|established in|Area block|Chapter 0`: plan references (line 142 "Chapter 009 — The Pass Holds, Area block 08 ... not on any page yet"), "established in prose" slot wording, "set aside for the page" rule wording. Section 5 Arc Status reads "Not yet established" and "None established at story start". Section 6 Events Log is empty to its header.
- Owner pointers: header and Section 2 point to `ledger-worlds-kingdom-state/gale-kingdom.md` for FPT, Technology Tier, Cultivation Ceiling, CS% and TS% (single owner, as the Area 2.6 addendum requires); that file holds them (`:32-35, :63-64`: CS% 75, TS% 45, Tier 2 active upper end, Firmament Lock Tier 6, Absolute God Level 8 High, FPT-4 to FPT-5). Index row `_index.md:40` (FPT-4 or FPT-5, 75%, 45%, v10.0, 2026-12-11) and `:90` agree.
- Named people: Aeries Ruler Level 2 Mid and Aalia Ruler Level 1 Mid (hero files hold both strings); Aegon age 8 and Mortal Tier 1 Unawakened (`aegon.md:27`; calendar `:155` born 1238, birthday Sorvelle Day 10); Ranulf Skeld (`ledger-character-side/_index.md:255`); Stavik and Dalsen bound to the code by their own registrations (`_index.md:66-67`).
- Collective Behavior Code block (149-208) vs Part 39 Area 41.4: all fields present. Open items 7 to 11 read "Withdrawn ... MOOT" (placeholder rows keep numbers stable; lawful).
- Cross-references into this file from the military file all land: §G16.1.1 to §G16.1.8, §G16.2.1 to §G16.2.8, §G16.3 CAT-1, §G16.4.1, §G16.4.2, §G16.4.4, §G16.4.5, §G16.5, §G16.8, §G16.9 items 8, 9, 12, the code's open item 1, and §7.1 to §7.8 as cited.
- Other pointers: Part 22 Area 5.4 "seven command tiers" as the pointer at line 110 says; Part 29 Rules P29-13.2.1 to P29-13.12.3 exist (`narration-dialogue-and-social-interaction-law/SKILL.md:663-991`); Part 11 Area 12.3 "Intra-State Currency" and the Gem state exist (`energy-substance-law/SKILL.md:1072`); `northern-accord.md` holds Amendment Protocol, Session Format and Windward Protocol; `minotaur.md`, `gullrock.md`, `aerie-palace.md` ("Stone Ring" 7 hits) and `gale-kingdom.md` exist; Hourline and Kite Line have entries; Sorvelle is a calendar month; `aalia.md` §3A (d) and `aegon.md` §7 row 12 exist.
- Tables whole: Grep for table rows not ending in a pipe returns none.

## Read records

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\gale-kingdom-military.md (934 lines)
READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\gale-kingdom-state.md (697 lines)
NOT READ: none
