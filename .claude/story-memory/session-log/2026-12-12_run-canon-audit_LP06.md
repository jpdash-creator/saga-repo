# /run-canon-audit LP06 log, 2026-12-12

- Instance: LP06
- Run: /run-canon-audit of 2026-12-12 (read-only audit instance, protocol section E, spec instances)
- Lane: ALCA Mode B
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- File group (read in full): `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` (ref 1.1.1.004; registry: CONFIRMED, v1.0, 0/6 Areas; 922 lines)
- Parent (targeted Grep and read of lines 74-104): `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md`
- Only file written by this instance: this log.
- Read set done: guardrails/_index.md, guardrail-canon-scorecard.md, guardrail-alca.md, guardrail-story-spec-law.md (in full), guardrail-prohibited-creative-acts.md, commands/clean-slate.md, the spec file (lines 1 to 922), the registry `_index.md` (in full), Part 38 (Grep and targeted reads), plus targeted reads of Parts 3, 5, 19, 41, 42, 44 and the ledgers named under "Checked, no finding".

## Result in one line

Critical 0, Major 0, Minor 8, Info 2. Nothing unread in the file group.

## Findings

### LP06-F01 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:49` (header, "New named things met by the reader this Chapter")
- Evidence: "Ned Bolitho, Tamar Hendra and Mabyn Tippett (Petroc is named without a surname)" and "No manual title and no new named item is written"
- What is wrong: the header line is filled with completion-time content, which Part 38 (`spec-story-specification-law/SKILL.md:173`) says reads "—" while the Chapter is open, and which reports what a written Chapter put before the reader (a clean-slate Remove item: completion records). It lists 13 Tier D working names (Brea Lawry, Silas Uren, Ned Bolitho, Tamar Hendra, Mabyn Tippett, Petroc, Colan Rundle, Loveday Rowse, Dewi Moyle, Wynne Opie, Jenkin Lanyon, Eira Sleeman, Arthen Carne) that the author's answer of 2026-12-11, recorded at line 921, withdrew: "So this spec holds no working name of a Tier D person and no pointer to a file of names". Lines 8, 704 and 830 say the same ("This spec holds no Tier D person's name"). Chapter Spec 006 handled the same field by marking the names "available, not planned" (`chapter-006-spec.md:979`); this spec did not, and the third light amendment (line 922) did not list the header line.
- Why Minor and not Major: the line says "Information only; nothing is counted", and the ledger still holds Tier D rows for all 13 names (`ledger-character-side/_index.md:233-248`), which Part 19 Rule 19.1.2.1's note calls pre-registered plan baseline, so a writer following the line would not break a ledger fact. It becomes Major if the author reads the 2026-12-11 answer as binding on the header.
- Also at (seen by Grep only, other groups): `chapter-001-spec.md:36`, `chapter-002-spec.md:36`, `chapter-003-spec.md:48`, `chapter-005-spec.md:46`.

### LP06-F02 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:329`, `:420`, `:514` (the Fight lines of Areas 03, 04 and 05); disclosed at `:917`
- Evidence: "Areas 03 to 05 hold fights and carry Engagement Ledgers but no Situation line" (line 917); Grep of the file for "Situation" returns line 917 only.
- What is wrong: Part 38 (`SKILL.md:415`) and `guardrail-situational-combat-selection.md:4` give every fight Area a Situation line (Part 45); all three fight Areas have an Engagement Ledger (Part 44) and no Situation line. The author's answer of 2026-12-11 puts Checks #23 and #24 on the rewritten Chapters (`chapter-006-spec.md:980`), and Check #24 reads each fight against that line, so the rewrite has no planned frame to read.
- Why Minor: Part 38 makes the gap report-only ("The light audit lists, report-only, a fight Area with no Situation line"), the spec and Chapter Spec 006 (`:981`) both record it as "a planning pass for the author", and nothing blocks. Major if Gate 1 Check #24 is run on these Areas before the lines are added.
- Also at: Chapter Specs 003 and 005 (per `chapter-006-spec.md:981`; not read by me).

### LP06-F03 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:125-153` (section 5.0a); disclosed at `:917`
- Evidence: "section 5.0a still has no Mention column, since no Mention is asked for any person"
- What is wrong: Part 38 Rule 2.4.13 and the template (`SKILL.md:184-188`) give the Chapter Spec a Level Table with a "Level last shown in" column and a "Mention" column, one row for each named person, with the ask recorded per person; `guardrail-story-spec-law.md:64` says the same. Section 5.0a has the older Cultivation Visibility columns (Area, Person, Level, How the reader learns it, Cross-level moment). The "last shown in" reference sits inside the "How the reader learns it" cells and there is no Mention column. The content follows the Level-Once defaults and the author's blanket answer of 2026-12-11 (line 915), so only the form differs.
- Also at: Grep of the whole specs folder finds a table with a Mention column only in `part-2/chapter-001-spec.md` (built after the 2026-10-31 amendment); no Chapter Spec of Novel-Part 1 has one (other groups, not read by me).

### LP06-F04 | Minor | category 7 | STRUCTURAL: no
- File and line: `phase-section-part-chapter-area-specs/_index.md:106` against `chapter-004-spec.md:6`
- Evidence: registry row "chapter-004-spec.md | 1.1.1.004 | CONFIRMED | v1.0 | 2026-12-11 | 0/6 Areas"; spec header "**Last Updated:** 2026-12-12".
- What is wrong: the row's Last Updated trails the spec header by one day. Status, version and Coverage agree (CONFIRMED, v1.0, 0/6 Areas, six Area blocks). Line 922 says "the registry row stand as confirmed" although the same amendment moved the header date, and the guardrail (`guardrail-story-spec-law.md`, Lifecycle item 6) says every spec write also sets the row's Last Updated, while also saying "a row that reads older than the header is corrected at the next write", so the lag is tolerated until then (the reason this is Minor).

### LP06-F05 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:698`, `:699`, `:890`
- Evidence: "The author has not yet been asked for [CONFIRM SPEC] on this spec (2026-10-17)." (698); "From: Chapter Spec 1.1.1.003 (v1.2) and the ledger state as read on 2026-10-17" (699, the note headed "Header, Built-against stamp"); "this file is a new Chapter Spec, DRAFT v1.0" (890).
- What is wrong: three notes state the build-time draft status and stamp as present facts. The header says CONFIRMED v1.0 (confirmed 2026-10-17), line 897 records the confirm, and the header stamp reads `story start` (2026-12-07), not the stamp line 699 describes. A reader who takes a note without its date is told the spec is an unconfirmed draft.

### LP06-F06 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:8`, `:846`, `:849`
- Evidence: "no row yet for the sword moves or for ***Watchful Restoration***" (8); "are written by the continuity-checker before Area 01 is drafted" under the Open note "the code blocks to be written (blocking)" (846); "Gate 1 will report a parent as pending (AMENDED-PENDING-RECONFIRM" (849).
- What is wrong: three statements of state no longer hold. (a) `ledger-named-moves/_index.md:96-116` holds rows for ***Watchful Restoration*** and all 20 sword moves, and every manual ID in the spec's Fight lines agrees with those rows. (b) `ledger-people-society-faction/aster-house.md:112` and `ledger-worlds-location/sapphire-ascent-foundation-yard.md:86` already carry the registered code blocks, so the "blocking" Open item is met. (c) The registry rows show Section Spec 1.1 CONFIRMED v1.10 and Novel-Part Spec 1.1.1 CONFIRMED v1.11, and `part-1-spec.md:81-95` already carries the amended Chapter 004 entry, so no parent is pending. The header line itself says "Where the spec and the ledger differ, the ledger stands", so nothing is wrong in the ledger.

### LP06-F07 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:756`, `:758`, `:841`
- Evidence: "(`varya` Section 12, deferred row 1, 2026-10-06; carried 2026-10-17)" (756); "(`yun-ashvale` Section 12, deferred row 1; carried 2026-10-17)" (758).
- What is wrong: both pointers land on nothing. The Deferred Check #21 tables are empty to their headers (`varya.md:1046-1049`, `yun-ashvale.md:945-948`, and `valia.md:1141-1145`). The ledgers record the same flags as ruled `[KEEP PROFILE]` on 2026-10-18 and closed (`varya.md:437`, `yun-ashvale.md:63`), and the spec's own line 904 records those rulings, yet lines 756, 758 and 841 still say the enquiries fall due at the Gate 1 of Area 01 and Area 06. The deferrals that are still in force (line 904: Varya's Voice Register and address-form items, Valia's element 7 and menu items 5 and 8, Kellan Rothe, the rest of Max Pryce) now live only in this spec, because the scrub emptied the ledger tables. Valia's pointer (line 757, to Chapter Spec 003 section 7) resolves (`chapter-003-spec.md:857`).

### LP06-F08 | Minor | category 7 | STRUCTURAL: no
- File and line: `chapter-004-spec.md:901`, `:902`, `:905`, `:908` (also the checker's decisions in `:904`)
- Evidence: "Area 01, Valia's crouch before the children — Settled: It is a fact of the scene only; it is not an off-register act" (901).
- What is wrong: these notes rule on or describe prose of the removed written Chapter, and no Area block holds a plan item to point back to. Grep shows "crouch", "two-limb", "polished", "nailed", "knees know", "runner's boots" and "answers what is asked" only in these notes. Line 902 settles "The children's polished two-limb lines"; line 905 says the First Grip and fourth width are "still in a nailed crate" (the plan says "not yet unpacked"); line 908 records what the children said of Aalia, Aeries and Varys. Line 904 also holds checker decisions at the old Gate 1 ("Decided by the checker with reasons recorded: ... Ansel Roke SILENT"). Clean-slate Remove list: notes that report what a written page showed, and Gate 1 records. The scrub rule says to keep a line it cannot sort and list it for the author, so these are listed here for the author.

### LP06-I01 | Info | category 7
- File and line: `chapter-004-spec.md:914-917`, `:922`
- Observation: Part 38 Rule 3.5.2 (`SKILL.md:550`) lists "changing a scene anchor" as a substantial amendment (AMENDED-PENDING-RECONFIRM and a fresh confirm). The amendments of 2026-12-11 changed the scene anchors of Areas 02 to 05 and kept CONFIRMED under the light exception "a change the author ruled live at a Decision Consultation Gate (Rule 3.6.1 items 2 and 5)". The author did rule it in chat; items 2 and 5 of Rule 3.6.1 are Gate 2 sync items, so whether they reach a chat ruling made between Areas is a reading for the author.

### LP06-I02 | Info | category 7
- File and line: `chapter-004-spec.md:433`
- Observation: "the reach by affinity of each pupil is a Tier D pick within Echo or below" in the Area 04 Engagement Ledger, while Bennet Kestle is Tier C (line 423). A wording slip; the Bennet row of the side index is the source for his affinity.

## Checked, no finding

- Form: header fields, `Spec Status: CONFIRMED`, `Last Sync: none`, stamp `story start`, `Build mode: whole`, Chapter pacing and size target; sections 1 to 7 in template order with "Audit and Settlement Notes" last; Completion Record reads "not yet written"; six Area blocks each with every template field and a Behavioral Plan; Signature tables read "—" in the Fired column; no inline `[SETTLED]`, `[OPEN]`, `[ASKED]` or provenance tag in the body (Grep).
- Size and arithmetic: Area targets 3,000, 3,000, 2,700, 2,700, 2,700, 3,000 sum to 17,100; 72 percent gives 2,160, 2,160, 1,944, 1,944, 1,944, 2,160, sum 12,312; scene budgets S11 3,000 and S12 14,100 (10,152 at 72 percent) agree. Custom targets are lawful in a `whole` Chapter (Part 38 Rule 2.3.5e, `SKILL.md:363`). Pacing in the header, the Scene Map and every Area block agree. Scene Map join states agree with each Area's Continuation.
- Chain and registry: Novel-Part Spec 1.1.1 entry (`part-1-spec.md:81-95`) agrees on title, purpose, window, threads, on the page, key events, hook, closing beat, pacing, word budget and the six-descriptor Area outline. Registry rows for Section Spec 1.1 (CONFIRMED v1.10) and Novel-Part Spec 1.1.1 (CONFIRMED v1.11) are CONFIRMED; Coverage 0/6 Areas matches six blocks. Every `**Area status:**` line is PLANNED (six blocks: lines 160, 240, 320, 411, 505, 613). Section Spec 1.1 carries the Chapter 4 guide line "The Measure of a Gift" (`section-1-spec.md:70`, variance at 389-411). Location and faction registries hold rows for the yard and Aster House (`ledger-worlds-location/_index.md:8,41,92`; `ledger-people-society-faction/_index.md:8,22,38`); `azorion.md` exists.
- Dates: Part 41 weekday table and month table give Day 1 Orvil, Day 2 Nuvil, Day 8 Orvil (Phase Day 8 is 1 mod 7); birthdays Arvelle Day 6 = Phase Day 98 and Sorvelle Day 10 = Phase Day 132 agree with `varya.md:21` and `aegon.md:20`; the Novel-Part window (Phase Day 92, `part-1-spec.md`) and Section window (1 to 365) hold the Chapter window Phase Day 2 to 8; the calendar ledger Current Position is empty and its Planned Windows hold Phase and Section only; Rules 41.6.1.2 and 41.6.2.3 say what the spec claims. Valia age 33 agrees with `valia.md:17`.
- Fights: gap of 4 minor steps (Senior Level 3 High against Level 2 High, four sub-levels a Level, Part 3 Area 1.2) and the reach of 6 and 2 (Part 3 Rule 7.5.3, `SKILL.md:1392-1396`) are right; Part 5 E1 (2 to 10 combatants), FD-Type 3, TT-2, TT-5, VC-4, VC-6 and Area 12.4 say what the spec claims; Part 44 Rules 44.5.1.1, 44.5.3.1 to .3 and 44.7.1.1 and Areas 4 and 5.2 exist and say it.
- Moves and persons: all 21 Named Move IDs agree with `ledger-named-moves/_index.md:96-116`; the First Grip and Brightwater Wash rows exist in `ledger-named-items/_index.md:129-130`; Ansel Roke, Kerra Tonkin, Bennet Kestle, Max Pryce (`max-pryce.md`), Kellan Rothe, Yun Ashvale, Valia, Varya and Aegon have ledger entries; Tier D rows exist for the ward cast and the pupils (`ledger-character-side/_index.md:220-248`); `azure-sky-kingdom.md` sections 5.5 and 5.16 and `azure-sky-kingdom-state.md` A16.4 exist; `aster-house.md` and `sapphire-ascent-foundation-yard.md` exist.
- Cross-spec: "level last shown in" references agree with Chapter Specs 001 and 003 (Varya 001 Area 03, Aegon 001 Area 02, Valia 003 Area 04, Yun 003 Area 05, Roke 003 Area 03, survivors and guards 003 Area 01).
- Rule citations verified to exist and to say what is claimed (about 45): Part 38 Rules 1.3.2, 2.3.5e, 2.3.8 to 2.3.10, 2.4.5 to 2.4.7, 2.4.12, 2.4.13, 3.3.2, 3.5.1, 3.5.2, 3.6.1, 6.1.3, 9.1.3, 9.3.3, 9.4.2, 9.4.3, 9.4.5, 9.10.2, 11.3.7, 11.4.3, 11.7.2, 38.2.2a.1; Part 6 Rules 6.5.3 and 6.5.5; Part 42 Rules 42.4.1.4, 42.11.7.1, 42.12.2.3, 42.13.1.3; Part 39 Rules 39.2.3.1, 39.23.1.5, 39.34.1.1; Part 29 Rules 29.2.1.1c, 29.2.1.1d, 29.2.1.7a, 29.4.4.1, Area 4; Part 28 Rules 12.3.2, 18.4.4, 18.7, 20.4, Area 20.3; Part 16 Rule 16.16.2.5; Part 19 Rule 19.1.2.1; Part 14 Area 4.1; Part 36 Rule 26.2.5.
- AL-6: no forbidden realm term anywhere in the file (case-insensitive Grep of all ten terms and "Nascent").
- Residue Grep (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`, `Last Sync`, `on page`, `the page`, `established in`, `Area block`): every hit is a plan idiom, a template label, the spec's own title ref (line 1) or the `Last Sync: none` header (line 6), except the items reported in F01, F05, F06, F07 and F08.

## FOR ANOTHER INSTANCE

- `ledger-named-moves/_index.md:97,102,103` (Leafdash, Leafhop, Midrib Stay) list Varya and Aegon as users through "the Manual Kit line of §3 of each, which points at the manual `MAN-BAS-STS-001`"; `varya.md:204` reads "Varya holds no manual and has no kit row (Part 42 Rule 42.11.7.1)", no hero file holds `MAN-BAS-STS-001`, and Part 42 `SKILL.md:1097` lists none for Varya and Aegon.
- `guardrails/quality/guardrail-situational-combat-selection.md:25,46` ("Not retroactive ... Chapters 001 to 005 are not checked against #24") against the author's answer of 2026-12-11 that Checks #23 and #24 apply to the rewritten Chapters 001 to 005 (`chapter-006-spec.md:980`, which already lists the guardrails, the skills and the agent file as carrying the older wording).
- `skills/worlds-calendar-law/SKILL.md:294` (Rule 41.6.2.1): "the Gate 1 count stays 22", against canon's 24 Gate 1 checks (stale count).
- Part 19 Rule 19.1.2.1's note (`skills/character-side-character-law/SKILL.md:70`: "A person the Chapter Spec names is never Tier D") against Part 38 Rule 38.2.2a.1 (`skills/spec-story-specification-law/SKILL.md:324`: "a spec that does name one records them as Tier D and carries no block"); the two cannot both be followed, and `chapter-004-spec.md:705` already reports it.
- Chapter Specs 001, 002, 003 and 005 carry the same filled "New named things" header line (see F01), and 003 and 005 lack Situation lines (see F02).

## READ IN FULL

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\chapter-004-spec.md (922 lines)

NOT READ: none.
