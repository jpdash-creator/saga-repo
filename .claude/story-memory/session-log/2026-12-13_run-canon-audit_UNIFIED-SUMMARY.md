# Unified Audit Summary: second /run-canon-audit over all of `.claude/`, 2026-12-13

This is a log. It is not canon and no agent reasons from it. No audited file was edited: every finding is
reported for the author's decision.

## Overall

**Overall score: 40 of 100, band At risk, PARTIAL.** No Critical finding, so the Critical cap does not apply.

| # | Category | Score | Weight | Critical | Major | Minor | Files checked |
|---|---|---|---|---|---|---|---|
| 1 | Skills | 0 | 20 | 0 | 27 | 180 | 44 of 44 read in full |
| 2 | Guardrails | 85 | 15 | 0 | 0 | 5 | 29 of 29 read in full |
| 3 | Canon manifest and docs | 70 | 10 | 0 | 0 | 10 | 5 of 5 (skill-index.json by structure and samples) |
| 4 | Commands | 45 | 10 | 0 | 4 | 5 | 48 of 48 read in full |
| 5 | Agents and agent memory | 60 | 10 | 0 | 1 | 13 | 5 agents and 45 memory files; calibration 12 of 12 |
| 6 | Tools and settings | 73 | 5 | 0 | 0 | 9 | 6 scripts, requirements.txt, settings.local.json, leftovers |
| 7 | Ledgers and specs | 0, PARTIAL | 15 | 0 | 15 | 155 | 168 files read in full; rest of Manual Ledger by tool |
| 8 | Written story | N/A | (15) | | | | no written Area or Chapter exists |

Arithmetic (category = 100 - 10 per Major - 3 per Minor, Minor deduction capped at 30, floor 0):

- 1: 100 - 270 - 30 = 0 (floor). 2: 100 - 15 = 85. 3: 100 - 30 = 70. 4: 100 - 40 - 15 = 45.
- 5: 100 - 10 - 30 (13 Minor, capped) = 60. 6: 100 - 27 = 73. 7: 100 - 150 - 30 = 0 (floor).
- Overall = (0x20 + 85x15 + 70x10 + 45x10 + 60x10 + 73x5 + 0x15) / 85 = 3,390 / 85 = 39.9, rounded 40.

Totals after merging: 0 Critical, 47 Major, 377 Minor. Info items are not scored.

**PARTIAL.** Category 7 carries PARTIAL for the same reason as the first run: the `_rename-map` CSV files of
`ledger-manuals/` were read by neither the validate tool nor an instance, and `names.json` was only sampled.
Every other file of every lane was read by one instance. The scorecard's Manual Ledger clause may be read as
covering these; if the author reads it so, the word PARTIAL drops and no number changes.

**Severity note.** Several Majors are two rules that cannot both be followed (1.17, 1.22, 1.24, 1.25). On a
strict reading of the scorecard those are Critical. They are kept Major, as the instances rated them and as
the first run did. If ruled Critical, the overall stays 40 (below the cap of 69) and category 1 stays 0.

## How the run was made

- 57 instance logs, `2026-12-13_run-canon-audit_<ID>.md`: SK01 to SK19, CG01, CM01, HC01, HC02, HA01 to HA04,
  LH01 to LH05, LS01 to LS08, LV01, LF01 to LF03, LW01, LW02, LX01, LP01 to LP09, CAL1. No FCIA instance: no
  written story. All 57 report nothing unread in their groups.
- Manual Ledger check of the day: `RESULT: 0 FAIL, 1 INFO` (C-29), as recorded in `temp/audit2-protocol.md`.
- Disclosed by instances: LP06, LS06 and HA01 read a few lines past the header of the first run's log, and SK05
  saw one two-word match. Their findings rest on the files.
- The merge re-opened the cited lines for every Critical or Major candidate. 7 candidates were downgraded to
  Minor, none rejected. 6 cross-instance notes were rejected (listed at the end of the Major section).
- "Old" and "new" below come from a phrase check against commit 2df040e, the state before the fix pass.

## Calibration (CAL1)

12 passages, 12 CAUGHT, 0 MISSED.
cal-cs1 CAUGHT · cal-cs2 CAUGHT · cal-cs3 CAUGHT · cal-cs4 CAUGHT · cal-cs5 CAUGHT · cal-cs6 CAUGHT ·
cal-cs7 CAUGHT · cal-cs8 CAUGHT · cal-vs1 CAUGHT · cal-vs2 CAUGHT · cal-vs3 CAUGHT · cal-vs4 CAUGHT.

## Major (47)

Reading key: **Pn:line** is the `SKILL.md` of Part n under `.claude/skills/`. Ledger paths are under
`.claude/story-memory/` with `ledger-` prefixes dropped (`hero/`, `side/`, `villain/`, `faction/`); `spec/` is
`phase-section-part-chapter-area-specs/phase-1/section-1/`.

### Category 1, Skills (27)

- **1.1 Title Page cannot fit one page.** P2:742-744 and `tools/area_docx_creator.py:408`, :432. Square icons at
  4.5" and 3.0" total 7.5" on a page with 7.0" of text height; the rule says one page. Fix: cut the widths (for
  example 3.0" and 2.0") in Rule 6.3.1b and the script. (HA04-F01)
- **1.2 Tier D row "not rewritten", but it carries a Current Condition that must be.** P39:321 (also :234),
  P19:80, against P37:1145, :2283. A returning person's wound or debt can be lost. Fix: say in Parts 39 and 19
  that only the Code is written once and Current Condition is updated after every Area. (SK01-F01)
- **1.3 Check #20 never reads an Evolution Entry.** P39:6115, :6123 pass a changed behaviour only with a Section
  12 drift entry, while an `[EVOLVE]` ruling writes Section 14 and leaves Section 11 as it was (P39:6203). Fix:
  20-2 and 20-10 also accept a Section 14 entry. (SK02-F02)
- **1.4 Two threat tables disagree on firearms.** P8:1861-1864 (Level 3 kills Mortal Tier 1 by ambush) against
  P8:1026 and P33:331 (Tier 3 force is Mortal Tier 2 Senior to Warrior). Phase 1 fights use this. Fix: rewrite
  Table 21.4 to the force categories of Table 8.2. (SK03-F01)
- **1.5 Every Tier 8 weapon needs cultivation integration technology.** P33:497 requires Type 12 Level 8; P8:63
  says a civilization without cultivators may have none and still hold all 13 other domains. Fix: require Type 12
  only for integration weapons. (SK04-F01)
- **1.6 A soul-crafted relic is given a technology prerequisite.** P10:872 requires CI Technology Level 11;
  P12:206-210 makes it pure soul cultivation, and Part 10 Area 4.13 states no such rule. Fix: delete the clause
  from the row. (SK04-F02)
- **1.7 A faction prerequisite that does not exist.** P31:1295, :1317 say a Synergy Integration Institute must
  hold a Model C Integrated Practitioner and derive a CS%/TS% floor from it; Part 22 Area 9.3 lists no such
  prerequisite. Fix: remove the claim and the floor, or add it to Part 22. (SK05-F01)
- **1.8 FTR requirement misquoted.** P31:1309 "Tier 3+ technology and Core Formation+" against P24:167 (CCT-6 to
  CCT-11). Fix: quote Part 24. (SK05-F02)
- **1.9 Side-character integration model sent to a place that does not hold it.** P31:1308 (also :1280, :1307)
  "Side Character Profile Section 3"; P19:265 and P37:420 make it a hero-only field. Fix: correct the rows.
  (SK05-F03)
- **1.10 Technology decay misquoted.** P32:646 says one tier above the ceiling fails within decades; P9:607 says
  2 to 10 generations. Fix: use the 1-tier row. (SK05-F04)
- **1.11 An invented rival limit.** P3:2599 caps a rival within one Major Realm; Part 19 Rule 19.2.1.3 sets no
  such limit. Fix: delete the clause. (SK06-F01)
- **1.12 A relic rule that does not exist.** P3:2580 cites a "one-Tier-above activation rule during breakthrough
  state (Part 12, Area 4.2)". Fix: delete the clause. (SK06-F02)
- **1.13 LINK-PRIOR cannot be met by Signature kit manuals.** P42:448 needs the next lower grade; no Elite manual
  is open below Xiantian or Monarch, so the Mortal Tier 2 kit manuals of the heroes fail. `eligibility-rules.md:25`
  reads it as "an earlier manual". Fix: author to choose "any lower grade". (SK08-F01)
- **1.14 Effective Force Rating is never defined.** P6:1236, :1238 need it for an innate-move against technique
  collision, citing Part 3 Area 21, which has no such scalar. Fix: define it or state the comparison in realm
  terms. (SK08-F02)
- **1.15 Arrays are fed substances their Tier cannot hold.** P12:503-507 feeds Shards and Cores to Tier 1 and 2
  arrays; P12:678-679 and the vault rule require Tier 2 for Shards and Tier 3 for Cores. Fix: align the source
  column or exempt a fed array. (SK09-F03)
- **1.16 Two realms have no technique range.** P14:454-465 has no row for Core Assimilation or Core
  Solidification, which Area 4.1 lists and Part 6 Rule 3.10.1 reads. Fix: add the two rows. (SK10-F01)
- **1.17 A village-level technology gets instant planet-wide messages.** P14:505 (Tier 1 to 4 planetary) against
  P8:523-525. Fix: split the row by Part 8 tier. (SK10-F02)
- **1.18 Villain fields have no home.** P18:309-316, :541, :611, :636 require soul rung, military rank, WU class,
  integration model and loyalty type; the villain template P37:394-403 carries none. Fix: add them to Area 2.2.
  (SK11-F01)
- **1.19 Part 16 settles an open author matter.** P16:689 fixes Varya's and Aegon's Arc Phase 2 at Section 6;
  P17:185 holds that mapping OPEN-AUTHOR. Fix: drop the Arc Phase clause. (SK11-F02)
- **1.20 Two rules for reading another's realm.** P24:373, :391-392 give passive sense only "within one major
  realm"; P3:963-964 gives a higher or near Grade a precise read. Fix: Part 24 cites Rule 3.4.2. (SK14-F01)
- **1.21 A mapping cited but absent.** P21:1275 says the civilization-type to information-ecology mapping is in
  Part 24 Area 12.1; P24:598-606 maps secrecy culture, with one type example. Fix: add the mapping to Part 24.
  (SK14-F02)
- **1.22 Contrived disfluency: FAIL in one Part, report only in another.** P29:271 against P36:948, :555. Fix:
  Rule 29.4.4.4 says reported under 16-DP. (SK17-F01, CAL1)
- **1.23 Weapon and vehicle templates use fields their Parts do not have.** P37:991, :1012, :1015, :1062, :1083
  ("Weapon Grade", "Vehicle Grade", an aerial/ground type list). The first registration would invent values. Fix:
  take the fields from Parts 32 and 33. (SK18-F01, SK05 note)
- **1.24 Pacing is both required and forbidden in the upper specs.** P38:1177, :600 forbid it; :1070, :1160
  require it. Fix: amend Rules 10.3.8, 4.2.1, 9.5.3 and 11.x to the 2026-10-07 fields. (SK19-F01, HC01-F04,
  SK18 note)
- **1.25 The standing 3,000-word figure is not carried through. NEW.** P38:376 sets it; P38:364 still gives three
  figures as the default, and `commands/chapter-spec.md:313-320`, :367-384, `agents/outline-planner.md:582`,
  `continuity-checker.md:687` offer 1,600/1,800/2,000 and no stretch. A new whole Chapter Spec is built wrong.
  Fix: put the standing figure and stretch into the command and agents and amend Rule 2.3.5e. (SK19-F02,
  HC01-F01, HA01-F02)
- **1.26 Completion Record written with and without the author's questions.** P38:567 writes it at Gate 2 for a
  whole Chapter; :576, :910 require the questions first. Fix: author to choose; amend one. (SK19-F03)
- **1.27 A ledger rollback the cited protocol does not have.** P38:673 "Ledger Update rolled back"; P28:1487
  "nothing is held". Fix: drop the rollback words. (SK19-F04)

### Category 4, Commands (4)

- **4.1 Readers still look only for Area files.** `commands/find.md:16-17`; also `load-canon.md:60`,
  `run-canon-audit.md:43`, `consequence-audit.md:17`, `ideology-audit.md:17`, `update-ledger.md:33`,
  `timeline.md:82`. A whole-built Chapter, the default, is never read. Fix: add `Chapter NNN - *.md` to each.
  What is left of first-run Major 4.1. (HC02-F01, HC01 note)
- **4.2 The ledger audit would drop index-only rows.** `commands/force-ledger-audit.md:75` regenerates every
  `_index.md` from entity files; named items, named moves and Tier C persons exist only in indexes. The Step 5
  preview gates it. Fix: exempt index-only rows. (HC02-F02)
- **4.3 `/load-canon` cannot finish. NEW.** `commands/load-canon.md:40` reads `skill-index.json` in full; the fix
  pass grew it from 14,437 to about 88,000 lines. Fix: read it by targeted lookup. (HC02-F03)
- **4.4 A redraft that changes Build mode leaves or blocks files.** `commands/redraft-chapter.md:28`, :39. A
  condensed Chapter pair is not archived before a whole write, which is then refused; a whole-built pair is not
  moved when the mode goes back to by-area. Fix: archive whatever Chapter files and Area files exist. (HC02-F04)

### Category 5, Agents and agent memory (1)

- **5.1 The name lookup has nobody who can run it.** `agents/outline-planner.md:741` sends
  `manual_ledger_query.py find-name` to the Gate 1 checker, which has no shell; no command runs it, and Part 42
  Rule 42.12.6.1 requires the comparison. Fix: the orchestrating command runs `find-name` for each new name.
  (HA01-F01, HA03 note)

### Category 7, Ledgers and specs (15)

- **7.1 A posting length the other files hold open.** `faction/gale-kingdom-state.md:120` "about a month" against
  `gale-kingdom-military.md:483` (OPEN-AREA); also `side/corin-vale.md:429`. Fix: delete the figure. (LF02-F01,
  LS03-F03)
- **7.2 The oath-word both exists and does not.** `hero/bison.md:215` (also :219, :499, :576, :595) against :68.
  Fix: update element 2 and the lexicon lines to the five recorded fragments. (LH03-F01, LF03 note)
- **7.3 "No address term exists" for peers.** `hero/bison.md:486` (also :501, :511, :517, :589). Part 29 CAT-8
  gives the given name; no hero file carries CAT-8 (`hero/hercules.md:429-437` stops at CAT-7). Fix: add the
  CAT-8 row to the hero blocks. (LH03-F02, LH04-F04)
- **7.4 An impossible span in a locked Signature.** `hero/varys.md:781` (also :994, :1063) "eleven years" of
  conduct toward Varya, who is 8. Signature 7 is author-locked. Fix: author to reword. (LH05-F01)
- **7.5 A callback to a line never planned.** `spec/part-1/chapter-007-spec.md:550`, :561, :563 "as she said once
  before"; no spec plans the remark. Fix: drop the callback or plan the line in Spec 003. (LP03-F01)
- **7.6 The plan body contradicts the author's ruling.** `chapter-008-spec.md:163`, :153 put the far ford first;
  the ruling at :811 is the dead first. Fix: reorder anchor 3. (LP04-F01)
- **7.7 Specs still owe ledger rows that exist.** `chapter-002-spec.md:325`, `chapter-006-spec.md:914`, :925;
  also `chapter-003-spec.md:316`, `chapter-004-spec.md:106`, `chapter-005-spec.md:241`, `chapter-008-spec.md:303`.
  A drafter would pick second codes or write duplicate rows. Fix: mark the steps done. Part of first-run Major
  7.10 remains. (LP04-F03, F05; LP08-F02; LP06-F04; LP07-F03; LP05-F02)
- **7.8 The hedge the author removed is still planned.** `chapter-003-spec.md:193`, :212, :230, :324 against :96,
  :812; also `side/_index.md:170`, `villain/_index.md:67`. Fix: replace with the forest edge. (LP05-F01)
- **7.9 Withdrawn names that the ledger and a later spec still use.** `chapter-004-spec.md:920` against
  `side/_tier-d.md:57-64` and `chapter-007-spec.md:8`, :52. Fix: author to keep the names or release the rows.
  (LP06-F01, LP03 note)
- **7.10 Superseded turn-length wording in eight specs.** `chapter-006-spec.md:92` "two to four connected
  sentences (shorter only for a real interruption or shock)", also Specs 003 to 009 and Part 2 Spec 001.
  Fix: replace with the Rule 29.2.1.7a(3) wording. The guardrail form was first-run Major 2.3. (LP08-F01)
- **7.11 Character files still speak the full style at petitions.** `side/doran-fell.md:279`,
  `tamsin-holt.md:302`, against `faction/azure-sky-kingdom-state.md:542` (author, 2026-10-06); also :420, :512
  there, `edran-voss.md:290`. What replaces it is the open item 16; that part is not charged. Fix: mark the
  petition use withdrawn and point at item 16. (LS04-F01, LS07-F02, LS02-F06)
- **7.12 A file denies its own address block.** `side/isolde-farrow.md:89` says Section 7 has no Relational
  Address block; it is at :277. Fix: delete the sentence. (LS05-F01)
- **7.13 A required register entry is missing.** `side/selene-marrow.md:140` item 7 has no drop depth, locked
  trigger or exemption (Part 29 Rule 29.4.4.1a). Fix: author to set the drop depth. (LS07-F01)
- **7.14 A cited code that the location does not hold.** `side/tamsin-holt.md:855` (also :20, :606, :645, :768)
  cites `signet-court.md` 5.1 for a docket rhythm, clerestory light and a dress consequence; none is there. Fix:
  register them on the location or remove them. (LS07-F03, LS05-F02)
- **7.15 Villain registration allowed too late.** `villain/_index.md:121` (and P37:400) says before the second
  acting appearance; Part 39 Rule 39.4.3.1 and the same file at :129 say before the first act. Fix: reword both.
  (LV01-F01)

### Candidates downgraded to Minor (7)

| Candidate | Reason |
|---|---|
| SK02-F01, P39:5246 immutables need a Canon Amendment | Both routes end at the author's ruling; wording only differs |
| SK09-F01, P11:265 Core creation realm | The numbered Rule 12.5.3.2 at :1146 is stricter and explicit |
| SK09-F02, P11:993 Rare beast Cores | Rule 4.3.3 gives a definite answer; a plausibility tension, not two rules |
| SK09-F04, P12:632 fragmentation repair Tier | "Tier 2 to 3" at :635 contains the Tier 3 of :632 |
| LH05-F02, `hero/valia.md:25` affinity Level 8 | Part 4 rules that a recorded level reads as a ceiling |
| LP04-F02, `chapter-008-spec.md:24` story clock | A plan statement that is true once Chapter 007 is written |
| LS03-F01, `side/corin-vale.md:742` age band N-A | The same line states the ruled band |

No Major candidate was rejected. Rejected cross-instance notes: Part 8 early Model D at Tier 10 (Part 31:1065
agrees); Part 31:709 against Part 8 CPM; Part 3 14.6 chamber Tier (agrees with Part 12); Part 43 manifest row
without `canon_version` (all 44 carry it); Part 36:946 contraction citation (it names Part 29 too);
`clean-slate.md` missing a status rollback (line 37 cites Rules 7.2.1 and 9.8.1).

## Minor (377)

One entry is one finding. Lines are as the instance logs give them.

### Category 1, Skills (180)

- Merged: header cross-reference lists omit cited Parts: P11:11, P12:11, P40:11, P13:11, P15:11, P29:11, P38:12.
- Merged: Tier D rows still placed in `side/_index.md` after the move to `_tier-d.md`: P44:177, P38:323, and
  ledger pointers (`aerie-palace.md:49`, `bluecleft-mine.md:50`, `whistledeep-mine.md:50`,
  `ks/gale-kingdom.md:130`, `chapter-002-spec.md:168`).
- Merged: Off-Register Allowance lacks "used this Section": P37:298, :321 and P39:5876.
- P39: :1821 stale friction guide; :713 sensory "quota"; :5246 immutable route; :6189 checker carve-out missing;
  :5986 third Code Status value; :6470 example lacks L34 codes; :6563 wrong option code; :6012 "in full" against
  "partial"; :6428 no Part 45 row.
- P8: :1115 telephony tiers; :938 Type 12 at low tiers; :1507 sensor detection; :1070 Tier 5 cratering; :1387
  Civ-7 for robots; :2643 authorization alternative; :2553 Phase 1 leaves out Tier 4; :1330 villain tier
  requirement overstated; :1748 cites a Part 5 rule; :1757 pure cultivation has no Type 12; :1423 megastructure
  Level; :605 lifespan figure.
- P9: :385 tier speed rationale; :665 two-tier ceiling; :856 far-tier deployment; :895 CMS 12 range.
  P10: :485 DC-3 authorization; :873 Sacred Ground energy class; :543 affinity names; :885 CPC against CPT.
- P33: :316 Soul-Sever access; :678 restriction tiers; :716 WS-VII floor; :344 threshold column; :435 WU-I-D;
  :600 Three-Tier Gap misuse; :795 WU class has no ledger field; :543 missing configuration codes.
- P32: :259 crew sizes; :329 FTL speeds; :763 navigation error; :237 missing categories; :926 link omits
  Area 21.
- P31: :1305 CHV-A as Model A; :176 two tiers above; :1297 wrong Area; :906 Hybrid Classes pointer; :505
  multipliers have two owners; :1857 missing CS%/TS% rows.
- P3: :1991 Divine Liquid at Core; :234 against :2138 Core targeting; :2097 surge effect unclear; :1347 unit
  note; :2053 3-Level Rule across realms; :2500 sense ranges; :2588 Absolute God called Core.
  P4: :972 "permanently"; :1036 wrong Areas.
- P44: :109 level exception list. P7: :851 banned phrase in a model passage; :942 Model D tier; :953 pointers to
  absent content; :162 Fusion Move stage. P5: :291 planetary attack at E6.
- P6: :446 Mythic only at Divine; :135 missing caps; :149 Heart rate gaps; :1279 composite type; :1296 bad Area
  refs; :1215 healing curve pointer; :775 naming step 6 omitted; :1022 DP-9 elements.
- P42: :1499 affinity Latent against Part 6; :1146 QI cost class; :880 Area-only reference form; :1451 answered
  questions listed open. P37:1837 Entity File rule allows no CSV path.
- P11: :265 and :1146 Core creation realm; :993 Rare beast Cores; :328 against :270; :67 fourth source left
  out; :751 wrong rule borrowed; :949 external power; :659 no P11-6; :1444 Part 14 radii; :1442 wrong Area.
- P12: :632 repair Tier; :1066 "Sacred Ground Approximation"; :556 array class limit; :857 Primordial Tier;
  :698 vessel material; :607 garbled; :180 Tier 2 inscriber. P40: :81 six against twelve traits; :54 Part 12
  holds no such being; :159 ability has no home.
- P13: :136 Divine Liquid at S1 to S4; :676 quadrants per galaxy; :433 no Active Zone class; :390 two
  thresholds. P14: :335 Empire span; :343 circumference; :482 sight range; :404 AU against km; :774 detection
  against projection; :968 lag categories. P15: :935 channel ids; :916 wrong Area; :365 wrong Areas. P41:416
  rollback omits whole Chapters.
- P16: :633 "a villain" unqualified; :740 no integration tier scale (also Part 6:1172). P17:588 bold for
  bold-italic; P18:3 stale polarity; P19: :106 entry test against gate; :392 profile for all; :456 missing
  fields; :352 non-human exception; P17:526 equal CSS bands.
- P27: :136 wrong standard; :810 STATUS has no CSS step; :230 omits Section 8; :827 unnamed scale. P26: :957
  wrong Areas; :962 PIS scale; :945 command reads. P20: :412 no override; :983 Ideological Void.
- P21: :545 and :601 examples break the rules; :1208 CCT number in prose; :935 missing archetypes. P22: :497 Gem
  grades; :201 sect Core grades; :1038 FPT gap. Reference skill: :606 rank tier; :509 Midshipman code; :576
  NATO grades.
- P23: :82 against :108; :1503 AFF for villains; :1502 Section 6 relational map. P24: :1027 wrong dimension;
  :868 against :73; :691 two tiers; :100 against :114; :127 reach rule; :56 selective disclosure; :1010 audit
  check absent.
- P25: :1248 vehicle names; :1228 rows with no body. P30: :705 against :693; :555 villain level; :631 P28-11.
- P28: :839 element count; :228 doubled clause; :97 Parts 36 to 45 omitted; :1049 scored for reported. P35:
  :420 no Chapter figure; :421 no word bracket.
- P29: :106 no threshold on the Directness rule; :336 garbled; P29:81 and P2:1018, :1024 three-word move
  examples. P2: :1357 indent rule; :1469 Area-only references.
- P36: :405 sensory anchor; :679 section pointers; :825 full re-audit; :130 Area-only unit. P37: :104 three or
  four short names; :24 eleven templates; :1213 Part 8/35; :2380 entity-file claim; :2032 no sentient monster
  form.
- P38: :89 writers omit `[SKIP SPEC]`; :846 writers omit C-38; :534 findings (e), (g) unclassed; :1477 late entry
  confirm; :626 garbled.

### Category 2, Guardrails (5)

- `guardrail-battle-plausibility.md:20` no realm limit on limit break.
- `guardrail-entity-naming-law.md:34-35` settles the open Tier A placement (also P28:1567).
- `guardrail-authorized-scripts-only.md:35` "only /chapter-builder" after whole mode was added.
- `guardrail-audit-gate-law.md:23`, :142 "(Area 9)", "(Area 10)" resolve to nothing.
- `guardrail-story-spec-law.md:53` bare Part 28 citations.

### Category 3, Canon manifest and docs (10)

- Merged: `skill-index.json` related edges miss cited Areas and appendix rows (:74468, :2024, :51355, :55064,
  :68928, :69881).
- `docs/index.html`: :1459 reset cards omit steps; :989 revise-area archive; :280 "11 destructive"; :559
  AskUserQuestion on an agent without it; :1224 load-canon read window.
- `dependency-graph.json`: :584 Part 37 edges missing; :1222 "end of the Area"; :998 "at least 6" for a guide;
  :1026 Area-tier bracket that Part 38 does not store.

### Category 4, Commands (5)

`section-spec.md:329-339` who writes the registry row (also `part-spec.md:306-319`); `create-chapter.md:66`
stale-file path ends in a refusal; `clean-slate.md:31` calendar Total Entries not reset; `restore-archive.md:10`
omits `/revise-area`; `run-canon-audit.md:55` "a sixth agent".

### Category 5, Agents and agent memory (13)

- `continuity-checker.md`: :593 Manual Ledger writes not listed; :255 pre-Level-Once FAIL line; :764 token
  recipe; Section-close report lacks the promotion-candidate list (P38:583).
- `area-scorer.md:203` Chapter-level Voice block; `outline-planner.md:527` garbled.
- Agent memory: `outline-planner/reference_chapter009_draft_lessons.md:19` stale code state;
  `reference_step0_grounding_checks.md:16` contraction note; `reference_chapter009_confirm_write.md:10` write
  lane; `reference_proposal_drafting_tricks.md:12` no `archive` folder; `chapter-editor/
  reference_chapter_007_pass_lessons.md:25` unwritten text as present; `reference_word_count_and_band.md:20`
  line numbers; `continuity-checker/reference_gate1-audit-method.md:29` missing precedent.

### Category 6, Tools and settings (9)

`temp/prose-facts.md:1` leftover (and the decisions file); `manual_ledger_query.py:2196` cultivation
Conditional handling, :2331 `kit` omits cultivation rows, :1559 cultivation kit pointers unchecked;
`reset_story.py:139` plan references read as written ones (also `reset-ledgers.md:39`);
`saga_image_creator.py:51` cannot make 300x360, :129 `response_format` likely rejected (external, not
verified); `area_md_creator.py:6` wrong rule numbers; `area_docx_creator.py:1233` docstrings.

### Category 7, Ledgers and specs (155)

Merged roots:
- Index date cells older than their files: `hero/_index.md:31-38`, :188-195; `society-information/_index.md:6`;
  spec `_index.md:6`; `worlds-travel/_index.md:75`; `named-items`, `named-moves`, `manuals/_index.md` headers;
  `world-and-star-system-names.md:6`.
- "Flagged for confirmation" left after the ruling: aalia:29, bison:31, hercules:167, ossian-kade:27,
  yun-ashvale:32, kellan-rothe:19, bramwell-cog:57.
- Written-history residue: azure-sky-military:425, gale-kingdom-state:204, aegon:1137, chapter-001-spec:621,
  chapter-008-spec:141, part-2/chapter-001-spec:85, chapter-009-spec:747, wulfric-rask:19, cdl2
  section-1-aggregate:44, ember-reach:35.
- Setups row 13 missing (aalia:485, aeries:474, valia:587); Wing rung still "OPEN" (brannic-ost:14,
  vaneth:14); "Tier 4 peak domains" wording (selene-marrow:200, yun-ashvale:177); no Termination Plan
  (side/_index:296, doran-fell, edran-voss); custom 11.4 contexts (kellan-rothe:990, maren-cole:871);
  "Meridian Root (Part 4)" label (aalia:131, aegon:169, varya:172); E-numbers with no list (hercules:580,
  selene-marrow:414); retired-layer pointers (aeries:498, varys:785); named items in roman
  (chapter-002-spec:29, chapter-005-spec:101); missing Rank modulation line (hercules:1110, maren-cole:901).

Faction, civilization, affiliation:
- azure-sky-military: :73 stale "nobody named"; :834 stale counts.
- azure-sky-kingdom-state: :42 military "not yet established"; :170 pointer; :409 quotation not there; :147 oath
  list omits the Southern March Framework; :93 depth standard overstated.
- aster-house:100; azure-crafters-concord:11 template claim; redhaft/sect: dark-moon-sect:59 (and two sisters).
- gale-kingdom-state: :658 count; :110 wrong section; :182 stale BLOCKED; :409 garbled splice.
  gale-kingdom-military: :21 stale "one rung"; :154 rank tier against Part 22.
- civilization/_index:69 STUB files with no Lore section; nine-halls: :53 against :55, :149 misquote, :11
  "sole", :15 dropped reference; affiliation/_index:53 dash cells.

Hero:
- hero/_index: :121 missed block; :115 stale count.
- aeries: :156 gravity; :975 no master recorded. aalia:970 bound-member count.
- aegon: :1093 age; :1089 "minimum". varya: :113 age band; :1050 dimension count; :529 ceiling.
- bison: :906 held affinity level; :136 missing row; :305 unnamed move blocks; :312 bold form; :663 Section 6
  pay-off; :436 closest tier open.
- hercules: :874 kit file; :231 weapon forms; :30 "three places"; :532 named-move timing; :1201 append-only
  exception.
- valia: :25 ceiling read as held; :339 against :340. varys: :807 stale CA/TA; :160 "entries above"; :651 two
  reign lengths.

Side, villain, monster:
- side/_index: :154 self-contradiction; :166 stale; :194 no Yun row.
- max-pryce: :53 stale; :67 Latent claim (also chapter-004-spec:514). magnus-dalsen:310 count.
- bastion-crowe: :20 two gaits; :785 pointer. bramwell-cog: :700 build; :534 cut sentence.
- corin-vale: :742 band N-A; :19 sabre. brannic-ost: :204 cited wording absent; :88 "fails a line"; :34 cut
  sentence; :38.
- edran-voss: :402, :884, :152 stale text. kellan-rothe: :901, :676, :362. selene/tamsin: tamsin-holt:319
  Marshal-Lieutenant form stale.
- maren-cole: :141 immutable; :238 limit break omitted; :408 retired office. ossian-kade: :150 no such code;
  :324 stale pending; :20 technology tier; :851 no Crowe.
- vaneth: :954 block now exists; :940 unnamed leader; :133 punctuation. yun-ashvale: :14 "sole authority";
  :87; :37; :909.
- villain/_index: :67 no prosodic entry; :166 garbled; :67 no move pointer. monster/_index: :41, :12.
  Kind files :153 short Section 13 (all six).
- side/_tier-d:27-39, :114-118 descriptor cells read as written scenes (author's call).
- the-man:125, the-veiled-party:67 Grayseed in the Named Move form.

Worlds, registers, Manual Ledger:
- azure-sky-palace:86; azorion:189, :174; greenhollow-cross:81; azure-sky-kingdom (location):225; highgale:72;
  central-highlands:37; location/_index:150, :226; long-coast (with ember-reach, above).
- nine-suns-continent:44 Gale technology; skyvein-forest:75; stirrup-ford:73 missing 5.2; ks/gale-kingdom:105;
  calendar/_index:39 omits `/clean-slate`; distance/_index:53 columns; saha:26 no hidden mark.
- manuals: _design-cultivation-axis:169, :181; hrc-manuals:5. `manual_ledger_query.py:1884` accepts two unlock
  values, so a split ledger passes (HA03-F02).

Specs:
- section-1-spec: :486, :130. part-2-spec:166 "4" read as a Chapter. part-1-spec: :203, :238, :218, :163, :148
  lapsed thread.
- chapter-001-spec:35 closing beat. chapter-002-spec: :369 flat question, :176 provenance.
- chapter-003 to 009: 007-spec:43, :171; part-2/001-spec:65; 004-spec:8, :166; 005-spec:189, :195, :521;
  006-spec:227, :981, :24; 008-spec:458, :121; 009-spec:33, :202, :522, :265.

## Files not audited, and files not read in full

Not audited, by the scorecard and the run protocol: `tools/__pycache__/`, `*.lock`
(`scheduled_tasks.lock`), `story-memory/session-log/`, `story-memory/calibration/` passages (CAL1 only),
`temp/canon-fix/`, `temp/audit2-protocol.md`.

Not read in full:

- `ledger-manuals/`: checked by the validate tool and 17 named files. `_rename-map/` and
  `cultivation/_rename-map/` read by neither (the reason for PARTIAL); `names.json` sampled.
- `canon-manifest/skill-index.json`: structure, titles, line counts and sampled edges (protocol change 3; not
  counted as unread).
- `temp/prose-facts.md`, `temp/prose-facts-decisions.md`: identified from their first lines.
- Written story: none exists.

## Comparison with the first run (2026-12-12)

| Category | First | Second | Majors first to second |
|---|---|---|---|
| 1 Skills | 0 | 0 | 10 to 27 |
| 2 Guardrails | 6 | 85 | 4 to 0 |
| 3 Manifest and docs | 50 | 70 | 2 to 0 |
| 4 Commands | 53 | 45 | 2 to 4 |
| 5 Agents and memory | 55 | 60 | 0 to 1 |
| 6 Tools and settings | 72 | 73 | 1 to 0 |
| 7 Ledgers and specs | 0 | 0 | 12 to 15 |
| Overall | 24 | 40 | 31 to 47 (Minor 364 to 377) |

**New faults from the fix pass (2 Majors):** 1.25 (the 3,000-word amendment was not carried into the command,
agents or Rule 2.3.5e) and 4.3 (the rebuilt skill index outgrew `/load-canon`).

**Left over from a first-run Major that was only partly fixed (3):** 4.1 (first-run 4.1), 7.7 (first-run 7.10),
7.10 (first-run 2.3, in the specs).

**Reported by the first run below Major, still open (at least 4):** 7.1 (then a Minor), 7.4 (in the LH05 log),
1.4 (then Info), 1.16 (noted in the SK04 log).

**Old faults the first run did not raise (the rest, about 38):** the wording of each was already there before the
fix pass. Most are in category 1, where a second full read found 27 Majors against 10. The first-run score of
category 1 and 7 was at the floor and stays there, so these two numbers cannot show progress or loss; the Major
and Minor counts do.
