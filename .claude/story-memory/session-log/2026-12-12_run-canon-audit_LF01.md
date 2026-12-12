# /run-canon-audit 2026-12-12 : instance LF01 log

- INSTANCE: LF01
- LANE: ALCA Mode B, ledger-facing (section D of the protocol)
- CATEGORY: 7 (Ledgers and specs)
- DATE: 2026-12-12
- FILE GROUP (under `E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\`):
  1. `_index.md` (the faction index; LF01 owns the both-way check against the 12 entity files)
  2. `azure-sky-kingdom-state.md`
  3. `azure-sky-military.md`
  4. `aster-house.md`
  5. `azure-crafters-concord.md`
  6. `redhaft-vanguard.md`
- Templates: 2.6 Faction, 2.11 Registry entry (`skills/ledger-schema-law/SKILL.md`)
- Read-only run: no audited file is edited; this log is the only file written.

## Status

(log opened; per-file notes are added below as each file is finished; the numbered findings are consolidated at the end)

## Pre-reads done (this run)

`guardrails/_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-ledger-schema-law.md`,
`guardrail-ledger-update-law.md`, `guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md` (Scrub rules and
Verify list), `skills/ledger-schema-law/SKILL.md` lines 32-111 (Area 1), 669-762 (2.6 Faction), 1120-1201 (2.11 Registry
entry), 2220-2299 (Areas 4 and 5), `skills/character-behavioral-synthesis-law/SKILL.md` lines 3196-3217 (Area 23.1) and
5801-6028 (Area 41, 41.4 Collective Behavior Code block), `skills/society-faction-law/SKILL.md` lines 63-122 (Area 2.1 to 2.3)
and 660-700 (Area 12).

Folder facts (Glob `*.md` and Grep count of `^`): 13 files = `_index.md` (99 lines) + 12 entity files; no extra or missing file.
Index rows: 12. Entity files: aster-house 150, azure-crafters-concord 101, azure-sky-kingdom-state 727, azure-sky-military 854,
dark-moon-sect 73, fallen-moon-sect 73, full-moon-sect 73, gale-kingdom-military 934, gale-kingdom-state 697, nine-halls 309,
northern-accord-expeditionary-wing 359, redhaft-vanguard 108.

AL-6 sweep (all ten forbidden realm terms, case-insensitive, whole folder of 13 files): no hit.

## File 1 of 6 read: `azure-crafters-concord.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\azure-crafters-concord.md (101 lines)

Candidate findings (consolidated at the end):
- C-A (AL-4, Minor): no Collective Behavior Code block and no `Code Status` line. The file ends with `## Section 6 — Lore`
  (line 73); Grep for `Collective Behavior Code` over the folder returns no line in this file. Template 2.6 addendum and
  Part 37 Area 4 "Part 39 additions" say the faction template carries the block. Rule 39.23.1.1 requires the code only where
  members appear together; the Concord has no named member, so nothing steers wrongly yet.
- C-B (AL-4, Minor, schema backlog): the file uses the older header and field labels. Line 4 `**Faction Type:** Guild`
  (template header is `Faction Category (Part 22 Area 2.1)` with a short code; Part 22 Area 12 places a guild under ACF).
  Section 1 lacks Category Code, Scale Code, Succession Mechanism and Charter Principles; Section 2 reads `Faction Tier
  (Part 22)` (line 30) and lacks Current FPT, Peak FPT, Special Status and Economy. Area 5 ("A field the template gains")
  makes this a backlog added when the entity is next touched; flagged, not normalised.
- C-C (AL-5, Minor): the index row says Last Updated `2026-09-29`; the file header (line 6) says `2026-12-11`.
- Cross-references checked and good: `azorion.md` §5.6 Technology Profile and §5.8 Notable Landmarks (forge quarter,
  Concord hits), `azure-sky-kingdom.md` §5.6, `sapphire-basin.md` §2 Spatial Data all exist. `azure-sky-kingdom-state.md`
  §7.6, §7.9, §7.11 and the "Tier 3 active rating" are checked after that file is read.
- Clean-slate residue Grep (Gate 2, Gate 1, as-built, rollback, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, Last Sync, on page,
  the page, established in, Area block, written): two hits (lines 78, 82), both lawful ("can be written", "established
  institutional function"). No residue. Events Log (Section 5) is empty to its header: lawful.
- Named members: `Named Members: None.` The beam-keeper is unnamed. Nothing to cross-check against the character indexes.

## File 2 of 6 read: `aster-house.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\aster-house.md (150 lines)

Candidate findings (consolidated at the end):
- Template 2.6 conformance (AL-4): header, Sections 1 to 6 and every template field (all eleven Section 1 fields, all eight
  Section 2 fields, Section 3 and 4 fields, Section 5 table with header and delimiter row, empty) are present and in order.
  The Collective Behavior Code block (heading line 108) carries every field of the Part 39 Area 41.4 block (Code Status,
  Members currently bound, Shared conduct, Greeting and deference ritual, In-group markers, Conduct toward outsiders,
  Conduct when the group is criticized, Induction conduct, Enforcement, locations-only line, Registered deviations,
  footnote). No finding.
- Index agreement (AL-5): row 4 of `_index.md` agrees on file name, status text, `Last Updated` 2026-12-11, `v1.0`, FPT/CS%/TS%
  "Not yet established", category `OPEN-AUTHOR`. No finding.
- Cross-references verified by Grep or Read: `ledger-character-side/_index.md` rows for Berta Thaxter (line 233, Qi
  `Champion Level 8 Mid`, matches this file's line 48) and Ida Norcott (line 234, "a Warrior less than a year"), Hobb Marlow
  (220), Emmet Wicker (221), Perrin Lisle (222), Ansel Roke (Tier C annotation, line 485); `ledger-character-hero/valia.md`
  lines 274, 293, 1094 (the second binding line is present); `ledger-worlds-location/azure-sky-kingdom.md` §5.16 (line 215;
  the pointer block and eight beds are present); the Manual Ledger moves Aster Fist, Aster Ward, Aster Step
  (`cultivation/moves/basic/CEL.csv` lines 28 to 30, CMV-BAS-CEL-005-01 to -03); `chapter-004-spec.md` path exists. Part
  citations verified: Part 39 Rule 39.2.3.2, Rule 39.3.5.4 (its barred-layer table row L19 carries the "conformance, not
  membership" wording), Rule 39.23.1.1 to 39.23.1.5; Part 31 Rule 21.14.1; Part 22 Rule 19.3.1 and P22-5; Part 28 Rule 20.4.
  `Champion` has Levels 1 to 9 in Part 3 (so `Champion Level 8 Mid` is lawful) and the bold-italic level string form agrees
  with Part 3 line 596. `azure-sky-kingdom-state.md` A16.4, A16.8 item 17 are checked after that file is read.
- Clean-slate residue Grep: ten hits, all lawful (rule references to "the Gate 2" of a future Area at lines 24, 47, 95; the
  word "written" as a verb; "drafted" about the Chapter Spec; ledger writes of `valia.md` §11.5 at lines 114, 129, 137). The
  descriptive facts at lines 24 to 25 (the hill, four corners, solder smell, glass pipe) are world facts kept by the scrub
  rule "Keep every descriptive fact ... including facts first set down in written prose". The Events Log is empty to its header:
  lawful. The Creation and Threshold Note is about the author's rulings and the plan: lawful.
- Info (spec versus ledger, for another instance): line 49 lists Perrin Lisle among the patients "known to the ledgers";
  `chapter-004-spec.md` line 776 settles "the empty bed of Perrin Lisle" for Area 01, and `azure-sky-kingdom.md` §5.16 (line
  219) says Perrin Lisle lies badly hurt there. Ledger and spec differ on whether his bed is filled; the owner is the spec
  or location instance, not this file.

## File 3 of 6 read: `redhaft-vanguard.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\redhaft-vanguard.md (108 lines)

Candidate findings (consolidated at the end):
- Template 2.6 conformance (AL-4): header fields, all eleven Section 1 fields, all eight Section 2 fields, Sections 3 to 6,
  empty Events Log with header, and the full Part 39 Area 41.4 Collective Behavior Code block (Code Status, Members bound,
  Shared conduct, Greeting and deference, In-group markers, Toward outsiders, When criticized, Induction, Enforcement,
  Registered deviations, footnote; the locations-only line is omitted, which is lawful for a non-location). No finding.
  Cosmetic only: line 9 (blockquote) runs straight into the `---` of line 10 with no blank line; it renders as a rule.
- Index agreement (AL-5): row 9 of `_index.md` agrees on classification (MSF, Brackenhold, parent organ OPEN-AUTHOR), status,
  `Last Updated` 2026-12-11, `10.0`. The row writes "Not yet established" where the file writes `OPEN-AREA`/`OPEN-AUTHOR`
  (legacy wording that Area 5 maps to the tokens): not a finding.
- R-A (AL-5/AL-1, Minor): line 33 says "the squad leaders at Warrior Level 6 to 7", but the same line gives Leofwin Pellam
  ***Warrior Level 4 Mid***, whom line 46 and the villain index (line 83) call the leader of the rear squad; and
  `chapter-003-spec.md` line 825 (Settled, 2026-10-17) reads "with no squad leader at Level 6 to 7 beside it ... Stoll is the
  only Level 6 on the field". The range is stale against the settled plan and against the file's own named member. Minor:
  the named members' levels, which are correct, sit in the same line and the Chapter Spec's Engagement Ledger governs the fight.
- R-B (AL-5, Minor): line 46 says Hadric Stoll's "entry is made by its own registration pass; find it by Grep of his name in
  `ledger-character-side/_index.md` or `ledger-character-villain/_index.md`". The entry already exists: Tier C table of
  `ledger-character-villain/_index.md` (line 63) with a pointer row at `ledger-character-side/_index.md` line 149. Stale hedge.
- Cross-references verified: villain index rows (Wulfric Rask Tier B line 41; Osgar Brack, tier unmapped, line 53; Hadric
  Stoll Tier C line 63; Tier D rows for Brenn Stannard, Venn Orrick, Alwin Lorne, Dunstan Calder, Leofwin Pellam lines 75 to
  79) and the levels at line 33 for Rask, Stoll, Pellam (4 Mid), Stannard (5 High), Orrick (3 Low); `wulfric-rask.md` §11.2
  (THE SIGN AND THE COUNT), §11.5 (`B39-L19-CONFORM-01`, `B39-L19-SEAM-02`, lines 451 to 452); `osgar-brack.md` ("crowned three
  years ago", Nine Suns Continent); `ledger-worlds-kingdom-state/brackenhold.md` exists; `ledger-manuals/kingdoms/
  brackenhold.csv` exists and holds both "OPEN-AUTHOR army" (13 lines with "army" or "vanguard") and "OPEN-AUTHOR vanguard" (9).
  Part 22 Area 5.2 (Military Faction Classifications) and 5.4 (Command Chain) exist; Part 42 Rule 42.7.2.2 exists (its table
  lists no Brackenhold or Redhaft row; it is called a convenience copy, so not a finding).
- Clean-slate residue Grep: fifteen hits, all lawful (plan statements such as "the plan shows", "on the page together" about a
  Chapter Spec, rule text, the verb "written", future "the Gate 2 that first writes them"). The superseded NO MARK text
  (line 91) and the removed NO SOLDIER'S BLOOD note (line 95) record author rulings on a code provision, not written prose:
  kept. The Events Log is empty to its header: lawful.
- FOR ANOTHER INSTANCE: `ledger-character-villain/osgar-brack.md` line 22 says of Brackenhold "It has no ledger file yet;
  its kingdom-state and location entries are made at the Gate 2 that first writes the name", but
  `ledger-worlds-kingdom-state/brackenhold.md` exists (and this file's line 54 points at it).

## File 4 of 6 read: `azure-sky-kingdom-state.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\azure-sky-kingdom-state.md (727 lines; read in six chunks, lines 1-170, 171-300, 301-420, 421-540, 541-640, 641-727)

Candidate findings (consolidated at the end):
- Layout: the older layout (Sections 1 to 7 plus the Collective Behavior Code block and the Relational Address System block),
  which `_index.md` states is lawful "until next edited". Header uses `Faction Type (Part 22 Area 4)` (Part 22 Area 4 is Government
  Bodies, GOV) and has no `Faction Category` code line; Section 1 has no Category Code, Succession Mechanism or Charter Principles
  line; Section 2 has no Current FPT, Peak FPT, Special Status or Economy field. Same backlog class as C-B (concord); folded into C-B.
- KS-A (AL-4, Minor): Code Status has no registration date. Line 242 `**Code Status:** **Registered. Includes a fifth provision
  by author ruling**`; Part 39 Area 41.4 schema is `Registered YYYY-MM-DD | Not yet registered`. Also at
  `gale-kingdom-state.md:153` and `northern-accord-expeditionary-wing.md:233` (other lanes; both read "Registered." with no date).
- KS-B (text damage, Minor): line 81 `None yet ? to be triggered by events written in Areas.` has a stray "?" where a dash was (an
  encoding loss). Also at `gale-kingdom-state.md:52` and `:68` (other lane).
- KS-C (text damage, Minor): line 116 `guardian and disciplinarian of the training halls training halls where structured instruction
  is given` repeats a phrase (an edit residue inside the Yun Ashvale clause of §7.3).
- KS-D (AL-5, dangling pointer, Minor): A16.8 item 1 (line 691, "see A16.3.4") and item 9 (line 699, "flags the assumption
  (A16.3.4)") point at A16.3.4 for content it does not hold; A16.3.4 (lines 537-539) is one sentence recording the 2026-10-06
  direction ("the sovereign's full style is for royal ceremonies and is not spoken at a petition"). The "speaker's own mouth"
  assumption sits in A16.3.1 (line 498-499), and the composition flag in A16.3 (line 472). Item 16 (line 706) and A16.3.4 are
  consistent with each other.
- KS-E (Info): §7.9 (lines 173 to 190) is written as the account of a scene: "Both institutions delivered their capacity reports
  jointly to King Varys, Chancellor Cole, Grand Marshal Kade, and clerk Doran Fell at the Sword Court", with Kade pressing Cog,
  Cog's rejoinder quoted, and "Varys's response was not a resource decision but a coordination order". No spec plans the scene
  (Grep of the spec folder for "kit sets", "joint calendar", "inscriber", "capacity report": the only hit is chapter-009-spec.md:30
  "seven squads, 112 soldiers, doing the work of nine", which uses the figure as a story-start fact), no written Area exists, and
  the section carries no date or "before the story opens" label. The figures (forty kit sets, three inscriber pairs, six Champions,
  eleven at Warrior Level 9 Peak, seven squads of 16 = 112 against nine = 144) are internally consistent and the arithmetic note at
  line 190 checks out. Question for the author: is the delivery pre-story canon (then it wants a date) or a scene the story has
  still to write (then the order and quotes belong in a spec)? Info only.
- Included in the open items and not findings: A16.8 item 16 records the unresolved conflict between ruling 5 (style at "formal
  court openings and petitions") and the 2026-10-06 direction ("not at a petition"); it is flagged OPEN-AUTHOR, so it is lawful.
- Block conformance: the Collective Behavior Code block (heading line 238) carries every Part 39 Area 41.4 field in order, 12
  bound members listed at line 244 and 12 per-member deviation entries at lines 288 to 299 (they agree, Varys, Valia, Varya,
  Kade, Cole, Cog, Marrow, Fell, Farrow, Crowe, Holt, Vale); the footnote is at line 322. Section 6 Events Log is empty to its
  header; Section 5 reads "None established at story start": lawful. Open item 8 (line 315) is marked CLOSED as line 242 says.
- Cross-references verified: `ledger-worlds-kingdom-state/azure-sky-kingdom.md` is the owner of FPT, CS%, TS% and Tier (FPT-5
  approx, 70%, 70%, Tier 3 active) and agrees with the index row; hero levels (Varys Ruler Level 3 Mid, Valia Ruler Level 1 Mid,
  Varya 8 years old, Aeries king of Gale) agree with `varys.md`, `valia.md`, `varya.md`; every character file named at lines 34-37,
  125-127, 244-245 exists (`ossian-kade`, `maren-cole`, `bramwell-cog`, `yun-ashvale`, `edran-voss`, `selene-marrow`,
  `doran-fell`, `isolde-farrow`, `bastion-crowe`, `tamsin-holt`, `corin-vale`, `kellan-rothe`; hero `varys`, `valia`, `varya`);
  `ledger-people-society-civilization/minotaur.md` exists; `azorion.md` §5.1, §5.3, §5.4, §5.8, §5.13 all exist (headings at lines 95, 107, 112, 126, 164); aster-house.md
  line 100's pointers resolve: A16.4 row for the Healer Prime exists (line 557) and A16.8 item 17 (line 707) says "Row placed,
  2026-10-18 (author ruling) ... forms ... stay open", consistent with `aster-house.md` open item 6.
- Concord cross-references resolved: §7.6 is the economic base (line 156-158) naming the blue-steel export levy and
  `azure-crafters-concord.md`; §7.9 is the Iron Dawn and Nine Halls capacity record (line 173); §7.11 is Weights, Measures and the
  Levy Weighing (line 212). The Concord's "kingdom's Tier 3 active rating" matches the owner file.
- Clean-slate residue Grep (Gate 2, Gate 1, as-built, rollback, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, Last Sync, on page, the page,
  established in, Area block, written prose, Chapter NNN, Section 12): only lawful uses (the verb "written", "not yet established in
  prose", a Part 29 quotation at line 340, one `Gate 1 Check #21` future-touch note at line 328). No `(Ref: 1.`, no Chapter number,
  no Gate record. The changelog at line 727 records an author ruling's three dated notes: kept (a ruling, not a write).

## File 5 of 6 read: `azure-sky-military.md`

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\azure-sky-military.md (854 lines; read in eight chunks, lines 1-120, 121-230, 231-340, 341-440, 441-540, 541-640, 641-740, 741-854)

Candidate findings (consolidated at the end):
- M-A (AL-2 / relationship accuracy, Minor; STRUCTURAL no unless the author prefers Part 22's old wording back): the file quotes
  Part 22 Area 5.4 text that the skill no longer carries. Current `skills/society-faction-law/SKILL.md` lines 355-365: header
  `| Tier | Land Title | Naval Title | Air Title | Sect Title | Scale | Cultivation/Tech Floor (indicative) |`; Supreme Commander
  scale `The faction's whole armed force`; a row `Strategic Command (corps) ... Corps scale (a command above divisions)`; floors
  `Upper band, below Strategic Command`, `Middle band`, `Lower band`; a note (line 367) that the Floor column is indicative and "the
  faction's own ledger sets the realms and levels". The ledger still says: line 63 `FPT-equivalent of containing civilization`
  (also lines 287, 291); line 236 `Part 22's second column is headed "Universal Title"` (also 65, 438, 537); line 144 `senior
  minor realm, mid minor realm, lower realm competence` (also 219-223, 436); line 215 column title `Cultivation / Tech Floor (Part 22,
  as written)`; line 291 and open item 7 (line 427) `Neither the author nor Part 22 has fixed one` for the corps rung, though Part
  22 now has a corps row. The author-ruled bands, the tier placements (Colonel brigade, Lieutenant-Colonel regiment, Major battalion,
  Captain and Lieutenant at Unit Command, Sergeant squad) and the regiment row still match. Same stale wording in
  `gale-kingdom-military.md` (13 hits of the same phrases; other lane). Minor, not Major: no placement, band or strength is wrong; the
  stale parts are quotations and one open item that asks the author a question Part 22 now answers.
- M-B (AL-4 text damage, Minor): line 791 two bullets run together: `this file supplies nothing to it.**- **This file registers
  structure` (the second bullet lost its line break).
- M-C (AL-5 internal pointers, Minor): line 598 `a coined sir-class form is a MAJOR FCIA failure (MA.12)` but the FCIA error list is MA.11
  (line 717; MA.12 at line 738 is the Establishment Threshold). Line 425 (§6.9 item 27) `See the Fleet note at §6.7 below` but the
  Fleet note is §6.7b at line 371, above the register.
- M-D (AL-5 rank inconsistency, Minor): line 804 (patrol code, shared conduct) `the patrol is a number of pairs under the Lieutenant
  who leads it`; the same file says the body is led by a Captain (lines 71, 170, 800, 819) and Chapter Spec 003 (v1.2) has Captain
  Elowen Tregear. The 2026-10-17 amendment note at line 819 says "the provisions above are unchanged", which leaves the Lieutenant
  wording standing.
- M-E (AL-4 schema backlog): same class as C-B. Header line 4 `**Faction Type:**`; Section 1 has no Category Code, Succession
  Mechanism, Membership Size, Territory or Charter Principles lines (Scale Code is in the header, line 5); Section 2 reads `Faction
  Tier (Part 22)` and has no Current FPT, Peak FPT, Special Status or Economy; Section 4 has no Allied or Hostile Factions line.
  Folded into C-B.
- Collective Behavior Code: two blocks. The first (line 783) states the orders and the Twin Host carry no code of their own and is
  consistent with the kingdom-state block. The second (line 795, "a Skysworn patrol") has Code Status dated 2026-10-08, Members,
  Shared conduct (one provision), Greeting, In-group markers, Outsiders, Criticized, Induction, Enforcement, Deviations, footnote
  (no locations-only line; lawful for a faction). Members named: Elowen Tregear (Tier C, side index line 150).
- Cross-references verified: side index rows Corin Vale and Gunnar Stavik (Tier B, lines 61, 66), Brannic Ost and Vaneth (Tier C Named
  Incidental, lines 146-147), Elowen Tregear (Tier C, line 150, "Captain of the Skysworn commanding a picked border-post picket", line
  486), the seven Tier D soldiers Denn Harrow, Tobin Orrel, Wick Culver, Harl Dunmore, Marek Penn, Odo Weft, Gell Hask (lines 194-200),
  Hasler and Ferris (lines 227-228); `northern-accord-expeditionary-wing.md` lines 18, 32, 59, 67, 73, 134 agree with the 2026-10-22
  ruling quoted at military lines 69 and 313 (Vale Commander post, commissioned Captain for the duty; Stavik for Gale); location
  files `farrowharbor`, `saltmarsh`, `windward-pass`, `twinpost` exist; Part 16 Area 4 (line 196, "Character Classification by
  Military Role") and Part 3 Area 1.2.2 (Mortal Tier 2, Senior to Monarch) exist; `chapter-003-spec.md` is v1.2 as line 170 says;
  the 2026-10-17 Settled note (spec line 825) on the rear squad agrees with `redhaft-vanguard.md` (see R-A).
- Rank and unit structure against `reference-military-organization-and-rank/SKILL.md` (R3.1, R9, R10): the skill is a reference with
  no authority (Appendix A) and says "the ledgers govern" (R10). The ledger's unit ladder arithmetic is exact (pair 2; squad 8 x 2 = 16;
  platoon 3 x 16 + 2 = 50; company 4 x 50 + 16 = 216; battalion 4 x 216 + 50 = 914; regiment 3 x 914 + 216 = 2,958; brigade 3 x
  2,958 + 216 = 9,090) and agrees with `azure-sky-kingdom-state.md` line 145 (squad 16, platoon 50, company 216, battalion about 900,
  regiment about 3,000, brigade about 9,000; Wing at company 112 to 144, Ninth at squad, Watch at regiment, orders at division,
  Twin Host at corps). The strengths sit above or below the real-world ranges (R3.1) by design: R10 rule 4 and the file's ruling
  (6) say the same words at different numbers is deliberate. No Brigadier and no warrant-officer class agrees with R10 line 622. The
  "Wing" proper-name rule agrees with R10 rule 6; the Captain-at-Unit-Command rule agrees with R10 rule 5. No finding.
  (FOR ANOTHER INSTANCE: `reference-military-organization-and-rank/SKILL.md` Appendix B line 633 still says "one of the forty
  consolidated canon skills" and "the canon skill count of thirty-nine"; the disk has 44 skill folders and the guardrail index says
  43 canon skills.)
- Clean-slate residue Grep: only lawful hits (plan references such as "Chapter 003 picket", "plan values of Chapter Spec (v1.2)";
  the verb "written"; the future "rows are made at the Gate 2 that first writes them" at line 800). No `(Ref: 1.`, no gate record,
  no Last Sync. Events Log (Section 5) is empty to its header: lawful. The 2026-10-22 and 2026-10-17 notes record author rulings:
  kept.
- AL-6: no forbidden realm term anywhere in the file (folder-wide Grep, no hit).
- `pairfile` check of §6.9 item 8 (no ledger carries the word): Grep across story-memory (session-log and calibration excluded
  by glob) finds the word only in the three files that forbid it: `azure-sky-military.md` (6), `azure-sky-kingdom-state.md` (2),
  `northern-accord-expeditionary-wing.md` (5). No ledger uses it as a rung: item 8's claim holds.

## File 6 of 6 read: `_index.md` (the faction index, with the both-way check against the 12 entity files)

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-people-society-faction\_index.md (99 lines by Grep count; the Read listing shows a blank line 100)

Both-way check (the other seven entity files: header and identity lines only, plus Grep of FPT, CS%, TS%, `Last Updated`,
`Ledger Version` and the `## Section` headings):
- Rows to files: 12 rows (Azure Sky Kingdom, Concord, Nine Halls, Aster House, Azure Sky Military, Gale Kingdom, Gale Military,
  Northern Accord Wing, Redhaft Vanguard, Fallen Moon, Full Moon, Dark Moon); each Entity File cell names a file that exists. Header
  `Total Entries: 12` equals the 12 rows and the 12 files. Files to rows: Glob `*.md` of the folder gives 12 entity files plus
  `_index.md`; every file has exactly one row. No orphan either way.
- Row values against file headers: Entity Name, Classification, Status text, `Ledger Ver.` (10.0, and `v1.0` for Aster House) agree for
  all twelve. FPT, CS%, TS% agree for the Moon Sects (not yet computed, 95%, 10%), Gale (FPT-4 or FPT-5, 75%, 45%; owner
  `ledger-worlds-kingdom-state/gale-kingdom.md`) and Azure Sky (FPT-5 approx, 70%, 70%; owner `azure-sky-kingdom.md`). Moon Sect
  files carry `Last Updated` 2026-12-11, the Concord file 2026-12-11; the index rows for those four read 2026-09-29 (finding F02).
- Section Layouts note (line 22): seven files on the Area 2.6 layout (concord, nine-halls, aster-house, azure-sky-military,
  gale-kingdom-military, northern-accord, redhaft) are confirmed by their `## Section 1 ... Section 6` headings; the five older-layout
  files (azure-sky-kingdom-state with Lore as Section 7, gale-kingdom-state Section 7, three Moon Sect files) are confirmed.
- Lore Section Compliance Registry (lines 82-95): the "section 6" and "section 7" pointers match the files.
- Command pointers verified in `guardrail-command-law.md` lines 142-148: C-10 /run-canon-audit, C-13 /status, C-18 /consequence-audit.
  `Part 31 Area 21.8` ("CS%/TS% for Factions", line 1653), `Part 22 Area 9.3` (SII, line 536), `Part 22 Area 21.1` (FPT definition,
  line 993), `Part 28 Area 17.2` Faction axes (lines 1094-1105: the eleven axes the index lists) all exist and say what is claimed.
  Character ledger Section 7 is "Relationships and Faction Positions" (schema line 237).
- Template 2.11: the six mandatory columns are present in order; one extra column (`First needed (Part 30 Section) (B)`) sits between
  `First Area Appearance` and `Entity File`, and four extra columns (FPT, CS%, TS%, Ledger Ver.) end the row with no B/L mark in the
  header; the template allows further columns, so this is Info only.
- Clean-slate residue Grep on the index: no hit. AL-6: none.

Index notes (Info, consolidated below as I03): (1) lines 97 and 99 keep dated count notes ("7 of 10 factions populated at 2026-09-29",
"so 8 of 11 factions are populated") although the registry now has 12 rows with 9 populated and 3 PENDING; they are dated history and
steer nothing. (2) Line 48 says "the eight bodies marked Section 1 (Aster House included) sit in those places": nine rows read
Section 1, the ninth (Redhaft Vanguard) is stated to sit in Brackenhold, so the count is right only for the capitals. (3) The "When to
Create a New Faction File" paragraph (line 12) does not mention the Tier F-B registry-row route of Threshold F-1 (Part 37 Area 1.4;
Area 2.11 "Tier F-B registry row"); no Tier F-B row exists today because every named group already has a file.

## CONSOLIDATED FINDINGS (LF01) - category 7, ALCA Mode B, ledger-facing

Files read in full: 6 of 6 (`_index.md` 99, `azure-sky-kingdom-state.md` 727, `azure-sky-military.md` 854, `aster-house.md` 150,
`azure-crafters-concord.md` 101, `redhaft-vanguard.md` 108). NOT READ: none. The other seven files of the folder were not read in full
(LF02 and LF03 own them); for the both-way index check only their header and identity lines, FPT/CS%/TS% lines and `## Section`
headings were taken by Read of the first lines and Grep.

COUNTS: Critical 0 · Major 0 · Minor 8 · Info 5.

### Minor

LF01-F01 | Minor | cat 7 | `ledger-people-society-faction/azure-sky-military.md:63` | AL-2 relationship accuracy | STRUCTURAL: no
- Evidence: `whose scale is the *"FPT-equivalent of containing civilization."*` Also at lines 144, 219-223, 236, 287, 291, 427,
  436 and 537, and line 215 (the column title `Cultivation / Tech Floor (Part 22, as written)`) (the phrases `"senior minor realm," "mid minor realm," "lower realm competence"`, `Part 22's second column is headed
  "Universal Title"`, `Neither the author nor Part 22 has fixed one`).
- What is wrong: the file quotes Part 22 Area 5.4 text that the skill no longer carries. `skills/society-faction-law/SKILL.md` lines
  355-367 now read: columns `Land Title | Naval Title | Air Title | Sect Title | Scale | Cultivation/Tech Floor (indicative)`;
  Supreme Commander scale `The faction's whole armed force`; a row `Strategic Command (corps) ... Corps scale (a command above
  divisions)`; floors `Upper band, below Strategic Command`, `Middle band`, `Lower band`; and a note that "the faction's own ledger
  sets the realms and levels". So the corps question (open item 7, "Routed to the author") is answered by Part 22, and the quoted
  floor words and column name are gone. The author-ruled bands, the tier placements (Colonel brigade, Lieutenant-Colonel regiment,
  Major battalion, Captain and Lieutenant Unit Command, Sergeant squad) and the regiment row still match, so Minor and not Major.
  Also at `gale-kingdom-military.md` (13 hits of the same phrases; other lane).
- Fix for the author: refresh the quotations and close open item 7 against Part 22's corps row (or restore the old table in Part 22).

LF01-F02 | Minor | cat 7 | `ledger-people-society-faction/_index.md:36` | AL-5 index row against file | STRUCTURAL: no
- Evidence: Concord row `... see azure-crafters-concord.md §6.2 | 2026-09-29 |`; file `azure-crafters-concord.md:6`
  `**Last Updated:** 2026-12-11`. Also the Fallen, Full and Dark Moon Sect rows (lines 44, 45, 46) read `2026-09-29` while each file
  (`fallen-moon-sect.md:9`, `full-moon-sect.md:9`, `dark-moon-sect.md:9`) reads `2026-12-11`.
- What is wrong: four `Last Updated (L)` cells are stale; Area 5 says the file stands over its row. The other eight rows agree.

LF01-F03 | Minor | cat 7 | `ledger-people-society-faction/redhaft-vanguard.md:33` | AL-5 rank and realm agree wherever stated | STRUCTURAL: no
- Evidence: `the squad leaders at Warrior Level 6 to 7` against, on the same line, `Leofwin Pellam ***Warrior Level 4 Mid***` whom line
  46 calls `a dry-voiced man who leads a rear squad`; `chapter-003-spec.md:825` (Settled, 2026-10-17): `with no squad leader at Level
  6 to 7 beside it ... Stoll is the only Level 6 on the field`; `ledger-character-villain/_index.md:83` agrees Pellam leads the rear
  squad at Warrior Level 4 Mid.
- What is wrong: the range was the 2026-10-08 plan and was not brought to the 2026-10-17 ruling. Minor: the named members' levels
  are right and the Chapter Spec's Engagement Ledger governs the fight.

LF01-F04 | Minor | cat 7 | `ledger-people-society-faction/azure-sky-military.md:804` | AL-5 rank agrees wherever stated | STRUCTURAL: no
- Evidence: `the patrol is a number of pairs under the Lieutenant who leads it` (patrol code, shared conduct) against lines 71, 170,
  800 and 819: the body is led by a Captain (Elowen Tregear; `led by a Captain; the provisions above are unchanged`).
- What is wrong: the 2026-10-17 amendment moved the leader to a Captain but left the Lieutenant wording inside a registered code
  provision, and the amendment note says nothing above changed.

LF01-F05 | Minor | cat 7 | `ledger-people-society-faction/azure-sky-kingdom-state.md:242` | AL-4 Collective Behavior Code block | STRUCTURAL: no
- Evidence: `**Code Status:** **Registered. Includes a fifth provision by author ruling**`; Part 39 Area 41.4 schema is
  `[Registered YYYY-MM-DD | Not yet registered]`.
- What is wrong: no registration date. Also at `gale-kingdom-state.md:153` and `northern-accord-expeditionary-wing.md:233` (both
  `Registered.`), and `nine-halls.md:240` (`Registered; amended 2026-10-17`, no original date). Aster House (line 112) and the
  Redhaft Vanguard (line 85) are dated.

LF01-F06 | Minor | cat 7 | `ledger-people-society-faction/azure-sky-kingdom-state.md:81` | scrub or edit damage | STRUCTURAL: no
- Evidence: `None yet ? to be triggered by events written in Areas.` Also `azure-sky-kingdom-state.md:116` `guardian and
  disciplinarian of the training halls training halls where structured instruction is given` (a doubled phrase), and
  `azure-sky-military.md:791` `this file supplies nothing to it.**- **This file registers structure` (two bullets run together).
- What is wrong: a dash lost to a "?", a repeated phrase and a lost line break. Same stray "?" at `gale-kingdom-state.md:52` and
  `:68` (other lane).

LF01-F07 | Minor | cat 7 | `ledger-people-society-faction/azure-sky-kingdom-state.md:699` | AL-5 internal pointer | STRUCTURAL: no
- Evidence: A16.8 item 9 `This block assumes the speaker's own mouth and flags the assumption (A16.3.4)` and item 1 (line 691) `see
  A16.3.4`. A16.3.4 (lines 537-539) is one sentence about the 2026-10-06 direction and holds neither the assumption nor the
  composition note (they sit at A16.3.1 line 498-499 and A16.3 line 472). Also in `azure-sky-military.md`: line 598 `a MAJOR FCIA
  failure (MA.12)` (the FCIA list is MA.11, line 717; MA.12 is the Establishment Threshold) and line 425 `See the Fleet note at §6.7
  below` (it is §6.7b, line 371, above the register).
- What is wrong: pointers land on the wrong or a different section.

LF01-F08 | Minor | cat 7 | `ledger-people-society-faction/azure-crafters-concord.md:73` | AL-10 lore completeness | STRUCTURAL: no
- Evidence: Section 6 (lines 73-98) gives standing, legal standing, conduct record and open questions; Grep of the file for `ideolog`,
  `public face`, `private reality`, `signature method`, `resource class` and `recruit` finds none. Part 28 Area 17.3 (line 1256):
  "Absence of an axis is a completeness failure ... an axis that a stub record reads as `open` is present."
- What is wrong: four of the eleven faction axes (ideological orientation, public face, private reality, signature methods) are
  neither filled nor marked `open` anywhere in the file, and resource class is only implicit (territory in Section 1, the sealed
  proof-beam in Section 2). The stub-record exception makes the fix one line per axis. `aster-house.md:104`, `redhaft-vanguard.md:77`, `azure-sky-military.md:449`, and the
  `nine-halls.md` and Wing files carry an axis-by-axis line; the Concord does not.

### Info

LF01-I01 | Info | `azure-sky-kingdom-state.md:175` (section §7.9, lines 173-190): written as the account of a scene (reports "delivered ... at the
  Sword Court", Kade "pressed", Cog's rejoinder quoted, "Varys's response was ... a coordination order"), with no date and no
  "before the story opens" label; no spec plans it (Grep of the spec folder for "kit sets", "joint calendar", "inscriber", "capacity
  report": nothing; `chapter-009-spec.md:30` uses only the figure "seven squads, 112 soldiers"). The figures and the arithmetic (line
  190) are consistent. Author to confirm it is pre-story canon (then date it) or a scene still to be written.
LF01-I02 | Info | Template field backlog, lawful under Part 37 Area 5 ("A field the template gains"): `azure-crafters-concord.md` and
  `azure-sky-military.md` use the older `Faction Type` label and lack Category Code, Scale Code (Concord), Succession Mechanism,
  Charter Principles, Current FPT, Peak FPT, Special Status and Economy; the Concord has no Collective Behavior Code block (no spec
  plans any Concord member: Grep of the spec folder for "Concord" finds nothing, so Rule 39.23.1.5 is not triggered); the kingdom
  state file is on the older layout, which `_index.md:22` says moves to the 2.6 layout when next edited.
LF01-I03 | Info | `_index.md`: (a) lines 97 and 99 keep dated count notes ("7 of 10", "8 of 11") though the registry now has 12 rows,
  9 populated; (b) line 48 "the eight bodies marked Section 1" while nine rows read Section 1 (the ninth is stated to sit in
  Brackenhold); (c) line 12 omits the Tier F-B registry-row route of Threshold F-1; (d) the four extra columns (FPT, CS%, TS%, Ledger
  Ver.) carry no B/L mark in the header row (the index's own line 20 calls CS%/TS% Living).
LF01-I04 | Info | `redhaft-vanguard.md:46`: `his entry is made by its own registration pass; find it by Grep of his name in
  ledger-character-side/_index.md or ledger-character-villain/_index.md`; Hadric Stoll's entry exists (villain index Tier C row, line
  63; pointer row in the side index, line 149). Stale hedge, no wrong value.
LF01-I05 | Info | `aster-house.md:49` lists Perrin Lisle among the patients "known to the ledgers", and `azure-sky-kingdom.md:219` says he lies
  hurt there, while `chapter-004-spec.md:776` settles "the empty bed of Perrin Lisle". Plan and ledgers differ (the ledger stands);
  owner is the spec or location instance.

### Other checks run, no finding

AL-6: ten forbidden realm terms, whole folder, no hit. Clean-slate residue Grep on all six files: only lawful hits (rule references to
a future Gate 2, plan references to a Chapter Spec, the verb "written", author-ruling notes); Events Logs empty to their header in
all five entity files; no `(Ref: 1.`, no Last Sync, no gate record. Template 2.6 conformance: Aster House and the Redhaft Vanguard
carry every template field; both carry the full Part 39 Area 41.4 block; the kingdom state block lists 12 bound members and 12
deviation entries that agree. Named members against the character indexes: every person named in the five files has a row or file
(Tier D rows for Berta Thaxter, Ida Norcott, Hobb Marlow, Emmet Wicker, Perrin Lisle, Brenn Stannard, Venn Orrick, Alwin Lorne,
Dunstan Calder, Leofwin Pellam, Denn Harrow, Tobin Orrel, Wick Culver, Harl Dunmore, Marek Penn, Odo Weft, Gell Hask, Hasler, Ferris,
Garth Maddock; Tier C Ansel Roke, Elowen Tregear, Hadric Stoll, Brannic Ost, Vaneth; Tier B Corin Vale, Gunnar Stavik; side files for
Kade, Cole, Ashvale, Cog, Voss, Marrow, Fell, Farrow, Crowe, Holt, Rothe; hero files Varys, Valia, Varya; villain files Wulfric Rask,
Osgar Brack). Levels agree (Berta Thaxter `Champion Level 8 Mid`; Pellam 4 Mid, Stannard 5 High, Orrick 3 Low; Varys Ruler Level 3
Mid; Valia Ruler Level 1 Mid; Varya 8 years). Ranks and unit structure against
`reference-military-organization-and-rank/SKILL.md` and Part 22 Area 5.4: the ladder arithmetic is exact and agrees with
`azure-sky-kingdom-state.md:145`; the divergence from real-world strengths is deliberate (R10 rule 4, file ruling 6); no Brigadier and
no warrant officer agrees with R10 line 622.

### FOR ANOTHER INSTANCE

- `ledger-character-villain/osgar-brack.md:22`: `It has no ledger file yet; its kingdom-state and location entries are made at the Gate
  2 that first writes the name`; `ledger-worlds-kingdom-state/brackenhold.md` and a row in `ledger-worlds-location/_index.md:95` exist.
- `skills/reference-military-organization-and-rank/SKILL.md:633` (Appendix B): `one of the forty consolidated canon skills` and
  `the canon skill count of thirty-nine`; disk has 44 skill folders and `guardrails/_index.md` says 43 canon skills.
- `gale-kingdom-military.md` (13 hits), `gale-kingdom-state.md:52,68,153`, `northern-accord-expeditionary-wing.md:233`,
  `nine-halls.md:240`: the same root causes as F01, F05 and F06 (counted once above).
- `chapter-004-spec.md:776` against `azure-sky-kingdom.md:219` (see I05).

LOG: E:\Code\saga-repo\.claude\story-memory\session-log\2026-12-12_run-canon-audit_LF01.md

