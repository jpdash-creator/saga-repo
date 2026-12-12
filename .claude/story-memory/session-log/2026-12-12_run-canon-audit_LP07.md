# /run-canon-audit LP07 log, 2026-12-12

- Instance: LP07
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only audit; this log is the only file written
- File group (read in full), under `E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\`:
  - `chapter-005-spec.md` (ref 1.1.1.005; registry row: CONFIRMED, v1.0, 2026-12-11, 0/6 Areas; 869 lines counting the trailing blank)
- Parent for chain check: `part-1-spec.md` (same folder), targeted Grep for the Chapter's entry.

## Status

- Protocol read: yes (`.claude/temp/run-canon-audit-protocol.md`, 257 lines)
- Guardrail reads done: `_index.md`, `guardrail-canon-scorecard.md`, `guardrail-alca.md`, `guardrail-story-spec-law.md`, `guardrail-prohibited-creative-acts.md`, `commands/clean-slate.md`
- chapter-005-spec.md: all lines 1 to 869 read (Read calls at offsets 1, 121, 231, 331, 431, 531, 631, 731, 801). Verification complete; final findings are below (the interim list that follows is superseded: C1 became F02, C2 became F04, C3 became F01, C4 is not a finding (lawful custom size target, I03), C5 became F06, C6 became F05, C7 and the Witness Ring/location items became F07 and I02, C8 became I01; F03 was found later in the ledger cross-check).

## Candidate findings (interim, superseded by the final list below)

- C1 Area 03 costly-behavior payment: body (Anchor 2b line 369, Behavioral Plan line 426, Open note line 825) still plans the payment; line 389 contradicts itself ("planned as paid here" then "is not rendered as a cost"); Deferred note line 864 (2026-10-19) says not rendered.
- C2 Header line 46 and level table row 5.0a (line 156) hold names that the plan body never sets (Ragna Holm, Elbow, Ranulf Skeld ... Ewan Mabry, Gudrun Nyland, Leif Bakke): written-prose residue? verify by Grep against the body and ledgers.
- C3 Level table 5.0a has no Mention column and no level-last-shown column (Level-Once, Canon Amendment 2026-10-31).
- C4 Size target 3,000 per Area (protocol form check says 1,600/1,800/2,000): verify Part 38.
- C5 Area 06 line 599 and Variance line 865 "the queen's from the boy's": undefined person; line 90 says no child on the page.
- C6 Notes lines 866 to 868 (author, 2026-10-20) look like completion-time notes of a written Chapter (carry-forward, lapsed setups); "Valia's third line, answered at the gate".
- C7 Line 675 note on Built-against stamp describes the old stamp.
- C8 Part 45 Situation line absent in fight Areas 01 and 02 (exempt "from Chapter 006"?).

## Verification done (interim)

- Registry row (`_index.md` line 107): CONFIRMED, v1.0, 2026-12-11, 0/6 Areas: agrees with header (lines 4-6) and the six Area blocks.
- Parent `part-1-spec.md` v1.11 (registry line 96) and `section-1-spec.md` v1.10 (line 90): both CONFIRMED, chain in force. Parent Chapter 005 entry (part-1-spec.md:97-110): name, calendar window, pacing Medium, 18,000 words, opening hook, closing beat and the six-line Area outline agree. The Chapter's departures are logged as Variance in both parents (section-1-spec.md:457-466; part-1-spec.md:611-612), so the pointer at chapter-005 line 775 holds.
- All 29 Manual Ledger move IDs named in Areas 01, 02, 03, 04 resolve to the stated names (moves/*/HAL.csv, SAB.csv, GRS.csv, SHS.csv); kit rows for MAN-SIG-GRS-007/-009/-010, SHS-009, BFS-009, HKS-008, DAG-010, HAL-013 exist in character-kits.csv.
- Calendar: Part 41 weekday table (Sanvil, Mavil, Orvil, Nuvil, Yevil, Mirovil, Alovil; Phase Day 1 = Orvil): Day 9 Nuvil, Day 12 Alovil, Day 14 Mavil all correct; Arvelle Day 6 = PD 98 and Sorvelle Day 10 = PD 132 correct; window nests in PD 1-92.
- Ledger agreements: Aeries Ruler Level 2 Mid, Aalia Ruler Level 1 Mid, Rask Warrior Level 9 Peak agree; Highgale about 12 km ESE of the palace (DIST-011) agrees; codes THE OPEN EDGE (aerie-palace.md:113) and THE RECITAL (gale-kingdom-military.md:887) are Registered 2026-10-18 as the spec says; Hadric Stoll Tier C row exists; *Kite Line*, *First Grip*, *Hourline* are in ledger-named-items.
- AL-6: no forbidden realm term (case-insensitive Grep, 0 hits). No inline [SETTLED]/[OPEN]/[ASKED]/[SKIPPED]/[FROM] tag. `(Ref: 1.` only in the title line (the spec's own ref). Gate 1/Gate 2 mentions (50 lines) are all plan references or the schema column label; none records a performed gate. All six `**Area status:**` lines read PLANNED. Section 6 Completion Record reads "not yet written". Last Sync none.
- Part 38 Rules 2.3.9/2.3.10 allow a raised or custom Area size target in a whole Chapter, so the 3,000-word targets are lawful (not a finding).

## Findings (final; every cited line re-opened and every quote re-checked by Grep)

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\chapter-005-spec.md (868 lines of text plus a trailing blank line 869)

Counts: Critical 0, Major 3, Minor 4, Info 4.

### LP07-F01 [Major] Category 7 (spec form, Part 38 Rule 2.4.13): no Level Table, no Mention answers; the older 5.0a table still plans restated levels
- File and line: chapter-005-spec.md:63-65 (the Chapter Header Block ends at the Protagonist Thread Map and `## 2` follows with no Level Table); 5.0a at :121-158; standing exclusion at :94.
- Evidence: header row of the only level table, :125, `| Area | Person (tier) | Level | How the reader learns it | Cross-level moment |` (no "Mention", no "Level last shown in"). Restating rows: :142 "his reading of her by soul sense, once ("high in the seventh")" (Korth, whose level Area 01 already gives); :139 Stoll "a level string once in Rask's count ("the sixth"), as Chapter 003 gave it"; :143 Wold, Ulm, Mott "a worded range in his count"; :151-152 Aeries and Aalia in Area 05 "as in Area 03" / "as in Area 04". :94 still states the rule that Canon Amendment 2026-10-31 superseded ("every named person who appears has a stated cultivation level"). A Grep for the amendment's tokens (2026-10-31, Level-Once, Mention) finds none in this file.
- What is wrong: Part 38 Rule 2.4.13 and the template (`spec-story-specification-law/SKILL.md:184-188, 430-432`) require a Level Table in the Chapter Header Block with Mention and Level-last-shown columns, and the Mention ask at creation and at every revision. The story is now unwritten, so "not retroactive" (`guardrail-level-once.md:27`) no longer shelters a spec that will drive the rewrite. As it stands the plan tells the drafter to restate levels that Check #8 element 8-V reports as repetition.
- Severity reasoning: Major because it steers the Area Maker against a Tier 0 rule and the ask has not been made; Gate 1 reports it as information, so not Critical.
- also at (Grep only, other instances' files): `**Level Table` exists only in part-2/chapter-001-spec.md:70; "Mention" appears in chapter-004 (6), 007 (5), 008 (3) as annotations; chapters 001, 002, 003, 006 carry none.
- Fix for the author's decision: `/chapter-spec revise` with the Mention ask, then add the Level Table; nothing applied.
- STRUCTURAL: no

### LP07-F02 [Major] Category 7 (internal consistency): the Area 03 costly-behavior payment is planned, deferred and lapsed at once
- File and line: chapter-005-spec.md:369 (anchor 2b), :389 (Planted here), :426 (Behavioral Plan), :825 (Open note) against :864 (Deferred, 2026-10-19) and part-1-spec.md:726.
- Evidence: :426 "planned as the first payment on the page, and the author may defer it"; :389 "planned as paid here; the author may defer it); the hearing that runs past its hour is not rendered as a cost" (one bullet, two opposite statements); :369 "the hearing runs past its hour and costs him the evening's margin"; :864 "The first payment is not rendered at the hearing that runs past its hour. Deferred by the author to: the Chapter Spec of a later Chapter"; parent :726 "the payment of Aeries's `B39-L36-COST` ... Settled (lapsed)" (the author, 2026-10-31).
- What is wrong: the 2026-10-19 ruling was applied to one clause of :389 only. The Behavioral Plan (a core item at Check #18), anchor 2b and the Open note :825 still plan the payment, and the parent now says the item is lapsed. The note headings at :825 and :864 say "Areas 03 and 04" but Area 04 holds no such plan item.
- Severity reasoning: Major, because a core Behavioral Plan line and a settled or deferred note cannot both be followed at Gate 1; the dated ruling makes the intended reading clear, which keeps it from Critical.
- STRUCTURAL: no

### LP07-F03 [Major] Category 7 (AL-5, ledger supersedes spec): the Chapter cites the superseded NO MARK text and is silent on the red band the amended ledger code now attaches to its torn and shed coats
- File and line: chapter-005-spec.md:783 (also :238, :336, :171) against `ledger-people-society-faction/redhaft-vanguard.md:85-91, :100` and chapter-009-spec.md:512.
- Evidence: :783 "the code's NO MARK holds that the hafts stay wrapped in sacking until the sign and that the sacking comes off in one pull"; ledger :91 "Superseded text, kept as history (not in force; dated 2026-10-22)" and :90 "under the plain outer clothes each member wears a plain red band with no device, unseen until a coat is torn or thrown open". :783 also says "the code's coats are "brown and grey and undyed wool", bought at three markets": that wording is in no ledger file (Grep of ledger-people-society-faction and ledger-worlds-kingdom-state, 0 hits; also 0 in chapter-003-spec.md). Area 01 anchor 5, :171: "is hauled out of his coat by his own side, and another whose sleeve her cut leaves hanging". chapter-009-spec.md:512 calls the red band "the first colour any defender has seen on them".
- What is wrong: the spec was last changed on the plan side on 2026-10-20 and the code was amended on 2026-10-22; no note, variance or open item records what the band does in the two moments of Area 01 that the amended code names (a coat shed, a sleeve cut). A drafter either shows the band in the captain's viewpoint (spoiling Chapter 009's first sight) or hides it with no rule. Three statements about the code (:238, :336, :783) still describe NO MARK as it stood on 2026-10-18.
- Severity reasoning: Major, because no text contradicts another but the plan is silent exactly where a later Chapter's reveal depends on it; a Gate 1 catch is possible, not certain.
- also at (not read by this instance): chapter-003-spec.md plans the same company in plain coats and may need the same reconciliation.
- STRUCTURAL: no

### LP07-F04 [Minor] Category 7 (residue): as-written names stand under "New named things met by the reader" in an open Chapter, against the spec's own "planned by role" statements
- File and line: chapter-005-spec.md:46 (also :156, :867).
- Evidence: :46 "the persons Ranulf Skeld, Ottar Haug, Hallgerd Vorn and Ivar Lund" (with Knut Dahl, Torkel, Elbow, Ragna Holm, Sverre Vik, Gudrun Nyland, Leif Bakke, Marta Kell and Ewan Mabry); :8 "the Tier D people are planned by role and carry no name in this spec"; also :680 and :818. None of these names occurs in any Area block (Grep: only lines 46, 156, 867). Part 38's template (`SKILL.md:173`) fills this field "at completion ... — while the Chapter is open".
- What is wrong: the field reads as a completion record of a Chapter that is unwritten (CONFIRMED, 0/6), and :156 gives levels to Gudrun Nyland and Leif Bakke although Area 05 plans only "the Stone Vigil's garrison (Tier D, background)". The names are real ledger rows (`ledger-character-side/_index.md:255-307`) and chapter-009-spec.md:47 relies on Marta Kell and Ewan Mabry, so they are not wrong, only unlabelled.
- Severity reasoning: Minor; information-only field, names agree with the ledger. The author ruled the treatment for Chapter 006 on 2026-12-11 (chapter-006-spec.md:47 and :979, "available, not planned"); no equivalent here.
- STRUCTURAL: no

### LP07-F05 [Minor] Category 7 (residue): completion-time rulings of 2026-10-20 remain and differ from the parent's later ruling
- File and line: chapter-005-spec.md:866-867 against part-1-spec.md:726.
- Evidence: :866 "Every Open, Deferred and unpaid item is carried forward" (lists Aegon's "how long yet", the payment of `B39-L36-COST`, the wire clamp); :867 "The keeper Ragna Holm and the queen's lateness are lapsed (both are texture and need no payoff)"; parent :726 "Settled (lapsed): all of these are marked lapsed (the author, 2026-10-31)".
- What is wrong: both notes are answers to a completion question about "unpaid" items, a step that needs written text; :867 carries a name (Ragna Holm) found only in written prose. :866 and the parent give opposite statuses for three of the same items.
- Severity reasoning: Minor; both readings need no payoff inside Chapter 005.
- STRUCTURAL: no

### LP07-F06 [Minor] Category 7 (ambiguity): "the boy" carries the queen's letter, but no boy is planned and the spec says no child is on the page
- File and line: chapter-005-spec.md:599 and :865 against :90 and :653.
- Evidence: :599 "the king's from his own hand, the queen's from the boy's"; :90 "No child is on the page in this Chapter; the carters and the escort are adults."; :653 "none (no child is on the page)"; Area 06 Present (:629) lists no such person.
- What is wrong: the 2026-10-19 variance (:865) added the image with no Present entry, Debut, age band or Tier D role, and it conflicts with the standing no-child line. An agent must guess who "the boy" is.
- STRUCTURAL: no

### LP07-F07 [Minor] Category 7 (AL-5, stale ledger-step statements): the spec lists as owed or pending what the ledgers already hold
- File and line: chapter-005-spec.md:859 (also :401, :403, :815, :829), :8 and :230, :826.
- Evidence: :859 "The ledger's working name "Witness Ring" stays in `aerie-palace` until the Gate 2 ledger step renames it" while `ledger-worlds-location/aerie-palace.md:74` already reads "The Stone Ring. The author's own name (Chapter Spec 1.1.1.005, Settled and Names, 2026-10-18)" and no "Witness Ring" remains in ledger-worlds-*; :8 and :230 plan "new files" for Whistledeep, the Seam Road, Stirrup Ford while `whistledeep-mine.md`, `seam-road.md`, `stirrup-ford.md` exist; :826 "(`characters.csv` and `character-kits.csv`) are not yet written" while `ledger-manuals/characters.csv:23` holds Wulfric Rask and `wulfric-rask.md:73` says the rows were written on 2026-10-18.
- What is wrong: the ledger stands where the two differ (spec header, :8), so nothing breaks, but a planner reading :826 would think a pre-draft step is still blocking.
- Severity reasoning: Minor; stale wording that steers nothing once the ledger is read.
- STRUCTURAL: no

### Info
- LP07-I01 (category 2, STRUCTURAL: yes): no fight Area (01, 02) carries a Situation line. Lawful today: `guardrail-situational-combat-selection.md:25` and `:46` say "Chapters 001 to 005 are left as written". The carve-out assumes written chapters; after the clean slate its premise no longer holds, so the author may want to rule whether Part 45 now applies to Chapter 005's rewrite.
- LP07-I02: notes cite "Section Spec 1.1 (CONFIRMED, v1.4)" and "Novel-Part Spec 1.1.1 (CONFIRMED, v1.6)" (:673-675, :843); the registry holds v1.10 and v1.11, both CONFIRMED, so the chain is in force (Check #18(a)). Historical build provenance only.
- LP07-I03: Area size targets of 3,000 (:50, :169 and the five other Area blocks) are outside the protocol's list of 1,600/1,800/2,000 but lawful: Part 38 Rules 2.3.9 and 2.3.10 let the author state a raised or custom figure in a whole Chapter. Totals add up (6 x 3,000 = 18,000; 72 percent = 12,960).
- LP07-I04: cross-reference :459 describes 1.1.1.003.04 as "Valia's four lines to Aalia, sealed with plain wax"; chapter-003-spec.md Area 04 plans "a short note ... seals it" (:439) and never says four lines or wax. The count is held only by this spec.

## FOR ANOTHER INSTANCE
- chapter-004-spec.md:6 header `Last Updated: 2026-12-12` against registry `_index.md:106` `2026-12-11` (a row older than its header).
- chapter-003-spec.md:181 and :294 call the clamp "unconfirmed" while :578 and :588 give it as a found fact; chapter-005-spec.md:522, :764 and :837 treat it as confirmed.
- No Part 1 Chapter Spec carries the `**Level Table` block (only part-2/chapter-001-spec.md:70 does; see F01 also at); chapters 001 to 004 headers (lines 36, 36, 48, 49) hold as-written "New named things met by the reader" lists without the "(planned)" label that the author gave 006 on 2026-12-11.
- part-1-spec.md:719-729 ("The author's answers of 2026-10-31 on the items standing at the end of the Novel-Part") are completion-time rulings made after writing.

## NOT READ

none. Group read in full: 1 of 1 files. Targeted passages read elsewhere: part-1-spec.md:97-110, :718-729; section-1-spec.md and part-1-spec.md by Grep; ledger and Part 38/41/45 passages by Grep and short Reads.
