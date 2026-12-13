# /run-canon-audit 2026-12-13 — instance LX01 log

- Instance: LX01
- Lane: ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only. This log is the only file written.
- File group A (under .claude/story-memory/): ledger-named-items/_index.md, ledger-named-moves/_index.md, ledger-energy-relics-artifacts/_index.md, ledger-technology-growth/_index.md, ledger-technology-scale/_index.md, ledger-technology-science/_index.md, ledger-technology-vehicle/_index.md, ledger-technology-weapon/_index.md, cdl2-density-tracking/phase-1/section-1-aggregate.md
- File group B (ledger-manuals/): _index.md, eligibility-rules.md, _design-cultivation-axis.md, characters.csv, character-kits.csv, weapons.csv, cultivation/affinities.csv, cultivation/kits.csv, kingdoms/brackenhold.csv, the eight files of personal/. Rest of the Manual Ledger: validate tool output (protocol) plus targeted checks. names.json and the two _rename-map folders: targeted.

## Entries

Read set: guardrails/_index.md, canon-scorecard, ALCA, ledger-schema-law, ledger-update-law, prohibited-creative-acts guardrails; commands/clean-slate.md; Part 37 templates 2.8-2.11, 3.5-3.9, 3.12, Area 4, Area 5.

### Group A

LX01-F01 | Minor | cat 7 | story-memory/ledger-named-items/_index.md:6 (also at ledger-named-moves/_index.md:6) | "**Last Updated:** 2026-12-12" while rows carry 2026-12-13 (named-items lines 125-127, 131, 132; named-moves lines 81, 82) | index header date not bumped when rows changed | STRUCTURAL: no

LX01-F02 | Minor | cat 7 | story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md:44-45 | "how the Area 1.2 definitions were read when the first Area was scored" | clean-slate residue: claims an Area was scored; the story is unwritten and the table is empty | STRUCTURAL: no

LX01-F03 | Info | cat 7 | ledger-technology-scale/_index.md:61 | "flown by two airmen of the Gale half (`ledger-worlds-location/twinpost.md`)" | twinpost.md records the shed and two gliders, no airmen; the flyers are in gale-kingdom-military.md:95 (Ivar Lund is a Corporal) | STRUCTURAL: no

Verified, no finding: register counts (items 8 of 8; moves 71 of 71, 2 Innate + 69 Lineage); all 69 manual-borne move rows' IDs and names against the CSVs; Tier C/D users all have registry rows; faction back-pointers (redhaft 10 moves, azure-sky-military 2); Innate Register-row lines in bison.md; hero and Tier B Manual Kit lines against the pointed manual IDs; named-item home entries (skyvein §5.5 items 2, 7, 9; aerie-plateau §5.2); CDL-2 S1 targets against Part 35 Area 3.2; guild, gale §5.6, faction and location cross-references of the technology and relic indexes.

READ IN FULL: .claude/story-memory/ledger-named-items/_index.md (143 lines)
READ IN FULL: .claude/story-memory/ledger-named-moves/_index.md (169 lines)
READ IN FULL: .claude/story-memory/ledger-energy-relics-artifacts/_index.md (91 lines)
READ IN FULL: .claude/story-memory/ledger-technology-growth/_index.md (97 lines)
READ IN FULL: .claude/story-memory/ledger-technology-scale/_index.md (109 lines)
READ IN FULL: .claude/story-memory/ledger-technology-science/_index.md (117 lines)
READ IN FULL: .claude/story-memory/ledger-technology-vehicle/_index.md (67 lines)
READ IN FULL: .claude/story-memory/ledger-technology-weapon/_index.md (67 lines)
READ IN FULL: .claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md (159 lines)

### Group B

LX01-F01 also at: ledger-manuals/_index.md:5 ("Last Updated: 2026-12-12" while lines 126 and 130 record 2026-12-13 changes).

LX01-F04 | Minor | cat 7 | ledger-manuals/_design-cultivation-axis.md:169 | "the weapon axis holds 4,442 manuals" | 4,442 is the pre-reduction column count of Part 42 Rule 42.9.3.3; the axis holds 4,348 generic plus 10 personal (validate: 4,358) | STRUCTURAL: no

LX01-F05 | Minor | cat 7 | ledger-manuals/personal/hrc-manuals.csv:5 | PER-HRC-04 notes end "origin stays in ledger fields only" | its 10 moves were renamed (_rename-map/PER-HRC-HAL.csv) but the row carries no "moves renamed" note that _index.md:126 says a touched row carries | STRUCTURAL: no

LX01-F06 | Minor | cat 7 | ledger-manuals/_design-cultivation-axis.md:181 | "Secondary (at least 15 percent Support moves...): PRT, WAT, WOD, SUN..." | list omits EAR, which cultivation/affinities.csv:2 marks Secondary (the column is the list of record, Part 42 line 1505) | STRUCTURAL: no

Verified, no finding: weapons.csv 79 rows; affinities.csv 65 rows, class counts 14/22/17/12 and per-class manual counts (total 2,837); brackenhold.csv 13 rows against 13 manuals; rename-map file counts 401 and 276+34=310; title renames (5 rows) agree with manual rows, notes and names.json sample; characters.csv realms against side ledgers, rows cover every Tier A and B side character; eligibility-rules worked examples against the manual and Azorion rows; no forbidden realm term; no clean-slate residue in ledger-manuals (Gate hits are rules). Manual Ledger otherwise checked through validate output and targeted checks (not read CSV by CSV).

READ IN FULL: .claude/story-memory/ledger-manuals/_index.md (145 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/eligibility-rules.md (60 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/_design-cultivation-axis.md (237 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/characters.csv (25 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/character-kits.csv (42 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/weapons.csv (80 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/cultivation/affinities.csv (66 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/cultivation/kits.csv (14 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/kingdoms/brackenhold.csv (14 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/personal/vrs-manuals.csv, vrs-moves.csv, aer-manuals.csv, aer-moves.csv, bsn-manuals.csv, bsn-moves.csv, hrc-manuals.csv, hrc-moves.csv (8 files)

### For another instance
- ledger-character-villain/the-man.md:125 and the-veiled-party.md:67,152,192,206 write Grayseed as ***Grayseed*** (bold-italic, the Named Move form); the energy index gives it the italic named-item form.
- Part 42 Rule 42.12.4.2 pointer block names only MV- and PER- IDs, not CMV- (copied into ledger-named-moves/_index.md:14).

### Totals
Critical 0, Major 0, Minor 5 (F01, F02, F04, F05, F06), Info 1 (F03). Unread in group: none.
