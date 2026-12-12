# /run-canon-audit 2026-12-12 — instance LX01 log

- Instance: LX01
- Lane: ALCA Mode B, ledger-facing (protocol section D, ledger instances)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only. This log is the only file written.
- File group A (under .claude/story-memory/): ledger-named-items/_index.md, ledger-named-moves/_index.md, ledger-energy-relics-artifacts/_index.md, ledger-technology-growth/_index.md, ledger-technology-scale/_index.md, ledger-technology-science/_index.md, ledger-technology-vehicle/_index.md, ledger-technology-weapon/_index.md, cdl2-density-tracking/phase-1/section-1-aggregate.md
- File group B (ledger-manuals/): _index.md, eligibility-rules.md, _design-cultivation-axis.md, characters.csv, character-kits.csv, weapons.csv, cultivation/affinities.csv, cultivation/kits.csv, kingdoms/brackenhold.csv, the eight files of personal/. Rest of the Manual Ledger: validate tool output (protocol section 1) plus targeted checks. names.json and the two _rename-map folders: targeted.
- Templates: 2.8, 2.9, 2.10, 3.5, 3.6, 3.7, 3.8, 3.9, 2.11 (and 3.12 for the Manual Ledger index).

## Entries (findings and READ IN FULL lines are added per batch; protocol rule 4 amended by the coordinator: small files may be read in one message and logged once per batch)

### Batch 0: guardrails and templates read before the group (not audited files)
- Read in full: guardrails/_index.md, guardrail-canon-scorecard.md, guardrail-alca.md, guardrail-ledger-schema-law.md, guardrail-ledger-update-law.md, guardrail-prohibited-creative-acts.md, guardrail-content-density-law.md, commands/clean-slate.md.
- Read from skills/ledger-schema-law/SKILL.md: lines 884-1201 (2.8 to 2.11), 1547-1849 (3.5 to 3.9), 2195-2299 (3.12, Area 4, Area 5).

### Batch A1: file group A (nine files, all read from first line to last)
READ IN FULL: .claude/story-memory/ledger-named-items/_index.md (143 lines)
READ IN FULL: .claude/story-memory/ledger-named-moves/_index.md (169 lines)
READ IN FULL: .claude/story-memory/ledger-energy-relics-artifacts/_index.md (91 lines)
READ IN FULL: .claude/story-memory/ledger-technology-growth/_index.md (97 lines)
READ IN FULL: .claude/story-memory/ledger-technology-scale/_index.md (109 lines)
READ IN FULL: .claude/story-memory/ledger-technology-science/_index.md (117 lines)
READ IN FULL: .claude/story-memory/ledger-technology-vehicle/_index.md (67 lines)
READ IN FULL: .claude/story-memory/ledger-technology-weapon/_index.md (67 lines)
READ IN FULL: .claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md (159 lines)

Checks run on batch A1 and their results (Grep per folder; the first brace-glob sweeps matched nothing for any term, so the sweeps were repeated per explicit path):
- AL-6 forbidden realm vocabulary (all ten terms, case-insensitive) over each of the nine files: no hit.
- Clean-slate residue terms (Gate 2, Gate 1, as-built, rollback, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, Last Sync, on page, the page, established in, Area block): every hit judged. All are rules (Update Protocol "at Gate 2"), template wording ("as established in prose"), or "not yet established in prose". No record of written prose. Lawful.
- AL-4 table shape: named-items register: header, separator and 8 rows, every row 10 cells (10 of 10 lines match). Named-moves register: header, separator and 71 rows, every row 9 cells (73 of 73). Header Total Entries 8 and 71 (Innate 2, Lineage or school 69) both equal the rows. The six technology and relic indexes: Total Entries 0 and empty registry tables with header, separator, Lore Section Compliance Registry header. Section structure agrees with templates 2.8, 2.9, 2.10, 3.5, 3.6, 3.7, 2.11 (six standard columns first, then the folder's extra columns).
- Substance Introduction Register: five rows, all "not yet" and N. Lawful reset state (template 2.8 note: a reset returns each row to not yet and N).
- cdl2 aggregate: the empty template. Per-Area scores table has header and separator and no data row (25 pipe-lines in the file equal the 25 header, separator and fixed rows of the five tables); "No scored units yet."; Anchor Floor and eleven-category tables read "?"; advisory notes, findings and projection read "No ... yet"; Aggregate history has no row. The eleven Section 1 targets equal Part 35 Area 3.2 (skills/narration-content-density-law/SKILL.md lines 267 to 279). The eight sections equal Part 35 Area 4.5 items 1 to 8. No finding.
- Named-item pointers checked in the target files: Skyveil, Ironhush, Thornweft are items 2, 7, 9 of skyvein-forest.md section 5.5 and that section says they are entered in ledger-named-items (both ways, pass). Kite Line is the third bullet of aerie-plateau.md section 5.2 and the file says it is registered in the named-item register (pass). Olympus Suppression Seal appears in sol-star-system.md, hercules.md, bison.md, hero _index.md, minotaur.md (pass). Hourline is a new wire (nine-suns-continent.md line 153, "A new wire, the *Hourline*, is going up"), a different thing from the old telegraph of the technology-scale index; no conflict. Other pointers verified to exist: azure-sky-kingdom-state.md sections 7.4 and 7.8 (in ledger-people-society-faction/), azure-sky-kingdom.md and gale-kingdom.md section 5.6 Technology Profile (ledger-worlds-location/), highgale.md section 5.3 with Frame Row, the-veiled-party.md and the-man.md (ledger-character-villain/), Veinmane in ledger-character-monster/_index.md, Ivo Lathram in ledger-character-side/_index.md.

Findings from batch A1:

LX01-F01 | Major | cat 7 | ledger-named-moves/_index.md:153 | STRUCTURAL: no
- Evidence: "`ledger-manuals/cultivation/kits.csv` ... does not exist yet" (Kit row flag); also at line 84 and line 96, Users cells: "the kit row is owed, see the kit row flag below".
- What is wrong: the file exists and holds the VLA kit row (cultivation/kits.csv line 2: VLA, CMAN-ADV-HEA-006, CAZ-ADV-HEA-006, source ORG:Skysworn, learned_via L-1, mastery Adept, assign_status DERIVED). The flag still says the row is owed, that mastery is Novice by default and that source and learned_via are OPEN-AUTHOR. A stale status that tells an updater to create a file and a row that are already there; the values it predicts disagree with the row. Cross-reference mismatch (AL-5).
- Why Major and not Minor: it steers an update (a duplicate or overwritten VLA row), and three cells repeat it. The tool's validate output (protocol section 1) already counts this kit row. The user's entry, which owns the fact, says the row is written: valia.md:207 "Kit row (author ruling, 2026-10-18): `cultivation/kits.csv` row for `VLA` and `CMAN-ADV-HEA-006` ... mastery Adept (derived ...), DERIVED." The register flag is the side that is wrong.

LX01-F02 | Minor | cat 7 | ledger-named-items/_index.md:131 | STRUCTURAL: no
- Evidence: "ledger-worlds-location/aerie-plateau.md (?5.2, the third landmark)"
- What is wrong: the section sign is damaged to a question mark in the Entity File pointer of the Kite Line row (every other row writes the sign, for example "§5.5"). The target exists and is correct (aerie-plateau.md line 75, third bullet of 5.2). Encoding damage in a pointer; only this line in the nine files (Grep of six files for "(?digit" and U+FFFD).

LX01-F03 | Info | cat 7 | ledger-energy-relics-artifacts/_index.md:45 (also :42) | STRUCTURAL: no
- Severity: between Minor and Info; the lower is taken because the bold-or-bold-italic ban is stated for Area text, specs and Gate 1 Check #12, and only described, not enforced, for this ledger file.
- Evidence: "***Grayseed*** (set in italic, the named-item form)" and, in line 17 of the same file, "Its name is set in italic, not bold".
- What is wrong: the name is written bold-italic (three asterisks), which is the Named Move form; the file's own rule and guardrail-entity-naming-law.md (Audit bullet: an item name that "is bold or bold-italic" fails) say italic only. Line 42 writes "**The Accord signet**" bold with the article inside the label. Probably a bullet-label artifact (bold lead-in plus italic name); low confidence. The same bold-label style is used for unwritten entities in the weapon, scale and vehicle indexes, where no italic rule is stated in the file, so those are not counted.

LX01-F04 | Info | cat 7 | ledger-named-items/_index.md:132 | STRUCTURAL: no
- Evidence: "the short word Seal is used for this binding in `empire-of-gods.md`, `ledger-named-moves/_index.md` and the kit notes"
- Observation: Grep finds no "Seal" in ledger-named-moves/_index.md (empire-of-gods.md 1 hit, character-kits.csv 12 hits). The sentence is part of a dated collision-scan note (2026-10-22), so it records a past scan; reads as a present-tense claim that is no longer true for one of three files. Harmless.

### Batch B1: file group B (Manual Ledger), every file named in the launch prompt read from first line to last
READ IN FULL: .claude/story-memory/ledger-manuals/_index.md (109 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/eligibility-rules.md (60 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/_design-cultivation-axis.md (231 lines)
READ IN FULL: .claude/story-memory/ledger-manuals/characters.csv (25 lines: header and 24 rows)
READ IN FULL: .claude/story-memory/ledger-manuals/character-kits.csv (54 lines: header and 53 rows)
READ IN FULL: .claude/story-memory/ledger-manuals/weapons.csv (80 lines: header and 79 rows)
READ IN FULL: .claude/story-memory/ledger-manuals/cultivation/affinities.csv (66 lines: header and 65 rows)
READ IN FULL: .claude/story-memory/ledger-manuals/cultivation/kits.csv (2 lines: header and 1 row)
READ IN FULL: .claude/story-memory/ledger-manuals/kingdoms/brackenhold.csv (14 lines: header and 13 rows)
READ IN FULL: .claude/story-memory/ledger-manuals/personal/vrs-manuals.csv (2), vrs-moves.csv (16), aer-manuals.csv (2), aer-moves.csv (15), bsn-manuals.csv (5), bsn-moves.csv (48), hrc-manuals.csv (5), hrc-moves.csv (49): the eight files of personal/, 142 lines in all
NOT READ: none of the named files. Opened only in part, as the launch prompt allows: _rename-map/PER-VRS.csv (all 16 lines), _rename-map/BAS-SHS.csv (lines 1 to 8), cultivation/_rename-map/SIG-STR.csv (lines 1 to 6). names.json was Grepped in small windows only, never read.

How the Manual Ledger was checked: by the validate tool (protocol section 1: 804 weapon-axis and 1,044 cultivation-axis files read, 0 FAIL, 1 INFO) plus the files above, NOT file by file. Neither the tool nor I covered: the text of the other ~2,500 CSV rows (move descriptions, function fit, names against the Move-Naming Law on the weapon axis, where the tool reads no length), the two _rename-map folders (401 and 309 files) and names.json (the tool did not read them; I opened three map files), kingdoms/azorion.csv, kingdoms/gale.csv and cultivation/kingdoms/* beyond the tool's structural checks, and the two checks the tool does not implement (C-22 registered rows, C-10 per-grade defaults). I did C-22 by hand for the Named-Move register (below).

Hand checks and results (batch B1):
- AL-6 forbidden realm vocabulary: all ten terms, case-insensitive, over the whole ledger-manuals folder (every CSV, md and json): no hit.
- Clean-slate residue over the whole folder: "(Ref: 1.", "Ref: 1.1", "1.1.1.0nn": no hit. "Chapter 0nn": 2 hits (_index.md:26, character-kits.csv:37). "on the page" forms: 2 hits (character-kits.csv:37, cultivation/kits.csv:2). "Gate 1/Gate 2" in eligibility-rules.md:11 is rule text, lawful. No Events Log, Section 12 or status residue (the folder has no such sections).
- first_area cells: every move row of moves/ and cultivation/moves/ ends in "d" (Not yet established); no manuals/ or cultivation/manuals/ row carries a first_area other than "Not yet established" (Grep of status-then-first_area, 0 hits); personal/ rows all read "Not yet established". Reset state is correct on both axes. reset_story.py lines 602 to 632 restore both axes.
- Counts in the design record against the data: weapons.csv 79 rows (_index.md says 79); brackenhold.csv 13 rows (_index.md says 13); affinities.csv 65 rows, 50 affinities + 11 soul + 4 other (design says 65); prominence classes equal counts per class (Prominent 10/8/7(4+3)/6/5/4/3/2, Standard, Niche, Rare) and adv_n = adv_common_n + adv_kingdom_n in every row; personal moves 15+14+47+48 = 124 (_index.md ruling 13 says 124 personal); every personal manual's move_count equals its composition string and its move rows (I4 A4 E3 S2 C2 and the B/I/A/E/S forms, all ten manuals). Headers of characters.csv, weapons.csv, brackenhold.csv, personal/*, affinities.csv and kits.csv equal the canonical lines of _index.md (weapon axis) and of _design-cultivation-axis.md section 5 (cultivation axis).
- characters.csv against the character ledgers (owner over mirror, Part 37 Area 5): the eight hero realms agree with the hero files (Varys Ruler L3 Mid, Valia Ruler L1 Mid, Aeries Ruler L2 Mid, Aalia Ruler L1 Mid, Hercules and Bison Demigod L1 Mid with Champion L8 High effective, Varya and Aegon T1 Unawakened); 14 of 15 side rows and the Rask row agree; Tamsin Holt does not (LX01-F08). All 24 ledger_file pointers resolve. Brannic Ost and Vaneth are Tier C, so no row is owed.
- Manual Kit pointer lines in the hero, side and villain files against character-kits.csv and cultivation/kits.csv: every kit line equals the kit rows of its char_id (VRS, VLA, AER, AAL, HRC, BSN, BSC, CRV, GNS, ISF, MGD, MXP, OSK, WLR); Varya and Aegon read "none" and have no row (C-20 forbids one); Tier A people with "none" have no row. Documented absences: the-man.md ("characters.csv row owed, not written"), osgar-brack.md and the-veiled-party.md (none).
- Named-Move register C-22 by hand: all 69 manual-borne rows resolve. 54 weapon-axis ids (moves/ and personal/) and 14 cultivation ids (cultivation/moves/) found by name; each move_id, manual_id and file named in the row's Entity File cell equals the CSV row; PER-VRS-01-01 reads Lustrous Foible (vrs-moves.csv:2). The two innate moves point both ways (bison.md lines 310 and 320 and minotaur.md lines 129 and 139 each end in a "Register row" line naming the register row). The 22 named Tier C and Tier D users and the five villain users have rows in ledger-character-side/_index.md and ledger-character-villain/_index.md. Failures of the user side: LX01-F07.
- eligibility-rules.md examples against the CSVs: MAN-BAS-SAB-012 (Senior L1 Mid, CIRC), MAN-ADV-STS-006 (Champion L4 Mid, A2), MAN-SIG-STS-001 (Warrior L1 Low, A2) and the seven Soldiers of the Ninth code RLM-SENIOR-5-LOW (8 hits in the side index) all agree.
- The 12 kit rows "whose manual file is not yet generated", judged: they are not pending. They are character-kits.csv lines 38 to 49, six Hercules and six Bison rows with CMAN- ids (the cultivation axis). All twelve manuals exist (cultivation/manuals/ rows read for CMAN-BAS-BDY-001, BAS-STR-001, BAS-STR-003, BAS-STR-004, INT-STR-007, ADV-STR-001, INT-BDY-007, BAS-WND-002, BAS-WND-008, INT-WND-002, INT-WND-007; ADV-HEA-006 is the kits.csv row). The tool counts them as pending because the weapon-axis loader does not know the cultivation files (manual_ledger_query.py lines 1233 to 1240: an unfound MAN/PER/FND-kind id with a "missing" file is pend, never FAIL). Finding LX01-F06.
- cultivation/characters-ext.csv, judged: absent, and expected. Part 42 Rule 42.16.3.2 lists it; _design-cultivation-axis.md section 10 says hero and Tier A and B kit rows (and so the soul-rung and heart-level extension) "are written later (DERIVED, flagged), not by this build"; the validator reports it INFO. _index.md expects nothing of it because it still says the axis is not generated (LX01-F05). No finding on the absence itself.
- What _rename-map/ and names.json are (answer to the launch prompt): _rename-map/<GRD>-<WPN>.csv (401 files, weapon axis, plus PER-VRS, PER-AER, PER-BSN, PER-HRC, PER-HRC-HAL, PER-HRC-SAB) and cultivation/_rename-map/<GRD>-<AFF>.csv (309 files) are the record of the Move-Naming Law rename pass of 2026-10-08 (cultivation axis the same pass): header move_id,old_name,new_name,form,naming_level,tier, one row per renamed or frozen move (BAS-SHS.csv: Plain Forward Thrust becomes Stabblow; PER-VRS.csv row 1 is old = new = Lustrous Foible, form FROZEN). names.json is one flat JSON array of retired stock names (it holds "Plain Forward Thrust" and "Entering Shoulder Hammer"; it does not hold the live "Lustrous Foible" or "Shoulder Hammer"). Something depends on them: notes cells of the manuals CSVs say "old names in _rename-map" (the first 60 files of a Grep for the word were mostly such manuals CSVs under manuals/ and cultivation/manuals/, and the list was cut at 60), ledger-named-moves/_index.md:87 relies on them for a collision-scan statement, and agent-memory notes treat "retired names in _rename-map or names.json" as non-collisions. They are documented nowhere in canon: Grep of skills/, tools/, guardrails/ for _rename-map and names.json: 0 hits; not in _index.md, the design record or eligibility-rules.md. Finding LX01-F10.

Findings from batch B1 (and the register pointer checks of both groups):

LX01-F05 | Major | cat 7 | ledger-manuals/_index.md:6 (also :26, :28; _design-cultivation-axis.md:3) | STRUCTURAL: no
- Evidence: "Index Version: 1.0 (design record; generation in progress)"; line 28 "Folder `cultivation/`; not generated yet (design only)"; design record line 3 "DESIGN ONLY. No manual or move row exists yet."
- What is wrong: the registry and design record say the cultivation axis is unbuilt. The validate output in the protocol shows it built: 1,044 files read, 65 of 65 disciplines with files, 2,837 manuals (the design's own total), 26,785 moves, 3,484 kingdom rows, kits.csv with 1 row, 0 of 520 manuals files and 0 of 520 moves files absent. The folder map (lines 32 to 46) lists no cultivation/, no _rename-map/ (two folders), no names.json, no _design-cultivation-axis.md; the ID scheme (lines 54 to 62) has no CMAN-, CMV-, CAZ-, CGA- or PCM- id. Part 42 Rule 42.16.3.2 (SKILL.md:1476) sends the reader to _index.md for the cultivation header lines ("Exact header lines are in the design record and in `_index.md`"); _index.md carries none. Ledger schema drift (AL-4) and a stale status (AL-3) in the folder's registry, so a reader of the registry is told 40 percent of the folder does not exist.
- Also at, same cause, smaller: ruling 11 (line 23) says "is to be changed so a reset restores the CSV `first_area` cells" and reset_story.py already does it (lines 602 to 632); ruling 13 (line 26) says the stock "stands until the author orders a rename pass" and "a replaced name is kept in the `notes` cell" while the data show a pass was done and the names are in _rename-map; the rulings list is out of order (items 10, 11, 12, then 9, then 13, lines 22 to 26); the open questions OPEN-1 to OPEN-6 (design record section 13) are unanswered in the record although the axis was generated to the recommended defaults.

LX01-F06 | Major | cat 7 | ledger-manuals/character-kits.csv:38-49 | STRUCTURAL: no
- Evidence: "HRC,CMAN-BAS-BDY-001,,LIB:common manual with route OPEN-AUTHOR,L-2,Expert,DERIVED" (lines 38 to 43 are Hercules, 44 to 49 Bison, all CMAN- ids).
- What is wrong: twelve cultivation-axis kit rows sit in the weapon-axis kit file. Part 42 Rule 42.16.3.2 and the design record (sections 3, 5 and 10) put cultivation kit rows in cultivation/kits.csv, whose check C-23 (manual_ledger_query.py:1565 to 1566) requires a CMAN- or PCM- id; the weapon file's check C-20 (:1239 to :1240) requires MAN-, PER- or FND-. Valia's one cultivation row is in kits.csv; the two heroes' twelve are not. Because the weapon-axis loader does not know the cultivation files, validate files all twelve under "kit rows whose manual file is not yet generated: 12" (INFO), which is false (all twelve manuals and their moves exist) and hides the misplacement. By the code (read, not run): the cultivation usable report reads only kits.csv and finds "no cultivation kit rows" for HRC and BSN, and the weapon-axis kit and usable reports cannot resolve a CMAN- id at the weapon root. hercules.md:280 and bison.md state the same placement ("whose kit rows are in `ledger-manuals/character-kits.csv`"), so ledger text and file agree with each other and not with Part 42.
- Why Major and not Minor: two heroes' whole cultivation kit is invisible to the cultivation Usable report and the validator reports it as pending.

LX01-F07 | Major | cat 7 | ledger-named-moves/_index.md:97 (also :102, :103; :85-:90, :94, :95, :120, :122, :123, :126) | STRUCTURAL: no
- Evidence (Varya and Aegon): "the Manual Kit line of §3 of each, which points at the manual `MAN-BAS-STS-001`" against varya.md:204 "Manual Kit (Part 42):** none. Varya holds no manual and has no kit row" (aegon.md the same).
- What is wrong: the Users cells of ***Leafdash***, ***Leafhop*** and ***Midrib Stay*** name Varya and Aegon and a kit line that does not exist in their files; neither file holds any trace of the three moves (Grep 0 hits for the names, 0 for MAN-BAS-STS-001, 0 for "Primer"). Part 42 Rule 42.11.7.1 says the two children hold no manual and have no kit row; the hero index lines 185 and 188 (another instance) still say "the Primer moves of Section 3 are manual-borne pointers", which the files no longer contain. The user's entry stands over the register (Part 37 Area 3.9, one owner), so the register is wrong or the entries were stripped.
- Same cause, the faction rows: ten rows (***Rushing Axeblade***, ***Levering Hookpull***, ***Shoulder Hammer***, ***Hide Brace***, ***Brawnhaft***, ***Rubble Axefall***, ***Keen Axeblade***, ***Stalling Haft***, ***Cinderheave***, ***Stalwart Socketring***) name ledger-people-society-faction/redhaft-vanguard.md and two (***Unmoving Backbrace***, ***Angled Counterguard***) name azure-sky-military.md as the user. Quote: "`ledger-people-society-faction/redhaft-vanguard.md` (the company's skirmisher, unnamed, so no entry of his own)". redhaft-vanguard.md holds none of the ten move names or the manual ids (Grep 0 hits; its only manual text is lines 54 and 103 about brackenhold.csv); azure-sky-military.md has no mention of a manual or Named Move. guardrail-ledger-update-law.md ("the row and the entry each pointing at the other") and Part 37 Area 3.9 are not met for these twelve.
- Why Major: a broken two-way reference on 15 of 71 rows, one part of which contradicts a Part 42 rule about the two children.

LX01-F08 | Minor | cat 7 | ledger-manuals/characters.csv:17 | STRUCTURAL: no
- Evidence: "TAH,Tamsin Holt,ledger-character-side/tamsin-holt.md,A,Azure Sky,OPEN-AUTHOR,OPEN-AUTHOR" (snapshot_date 2026-10-05) against tamsin-holt.md:28 "Senior Level 4 High** (supplied by the author on 2026-10-17)".
- What is wrong: the mirror was not updated when the author set her realm (Part 42 Rule 42.11.8.1; Part 37 Area 5: the character ledger owns the realm). No kit row uses it, so nothing reads the stale cell today.

LX01-F09 | Minor | cat 7 | ledger-manuals/character-kits.csv:37 (also cultivation/kits.csv:2, _index.md:26) | STRUCTURAL: no
- Evidence: "used on the page in Chapter 003: MV-SIG-HAL-013-04 and MV-SIG-HAL-013-10"; kits.csv:2 "Practised Hand and Watchful Restoration shown on the page"; _index.md:26 "after the Chapter 003 draft review".
- What is wrong: notes that report what written pages showed. The story is unwritten. /clean-slate keeps ledger-manuals/ CSVs untouched by its Keep list, so the scrub never reached them. The register rows for those moves read "Not yet established", so the notes now disagree with the register. A provenance note that steers nothing today, hence Minor.

LX01-F10 | Minor | cat 7 | ledger-manuals/_rename-map/ and cultivation/_rename-map/ (710 files) and ledger-manuals/names.json | STRUCTURAL: yes
- Evidence: personal/vrs-manuals.csv:2 "moves renamed 2026-10-08, old names in _rename-map" against Part 42 (SKILL.md:1016) "keeps the old name in the manual row's `notes`".
- What is wrong: the rename pass kept retired names in two folders and a 951 KB array that no canon text defines (Part 42, Part 37 Area 3.12, guardrails, tool, _index.md, design record, eligibility-rules.md: none names them) and that validate does not read, while other files and agent memory depend on them. Practice differs from the stated rule (notes cell). The fix is a rule in Part 42 and Part 37 Area 3.12 (structural) plus a folder-map entry in _index.md. Nothing is broken today; the answer is documentation and one rule.

LX01-F11 | Minor | cat 7 | ledger-manuals/grep.exe.stackdump, ledger-manuals/sh.exe.stackdump, story-memory/grep.exe.stackdump | STRUCTURAL: no
- Evidence: line 1 of each reads "Stack trace:" followed by "Frame Function Args" (an MSYS crash dump).
- What is wrong: three stray crash dumps from a shell tool, in a ledger folder and in story-memory. Reported, not deleted. A Glob of the Manual Ledger for md, json, txt, log, bak and tmp files finds only the four expected documents and these two dumps.

LX01-F12 | Info | cat 7 | validate output | STRUCTURAL: no
- Observations only: the validator's single INFO "C-29 cultivation/moves/*/EAR.csv: EAR: Support share 9% is below the Secondary target 15%" is a guide post (numbers inform; nothing to fix). cultivation/characters-ext.csv absent and expected (judged above).

LX01-F13 | Info | cat 7 | ledger-manuals/kingdoms/brackenhold.csv:2-14 | STRUCTURAL: no
- Observation: nine rows read "OPEN-AUTHOR vanguard" and four "OPEN-AUTHOR army". _index.md ruling 12 says they stay open "until the Redhaft Vanguard is ledgered"; redhaft-vanguard.md exists, and keeps the question open on purpose (line 54: "Whether the Vanguard is an organ of Brackenhold's army or a separate body is `OPEN-AUTHOR`"). An open author question, not a defect.

LX01-F14 | Info | cat 7 | ledger-character-villain/the-man.md | STRUCTURAL: no
- Observation: "the man", a Tier B villain, has no characters.csv row; his Manual Kit line records it as "Owed, not written" (affinity type and weapon class OPEN-AUTHOR; Part 42 Rule 42.11.4.1). A documented deferral.

FOR ANOTHER INSTANCE (not audited by me):
- skills/manual-and-weapon-style-law/SKILL.md:1193, guardrails/quality/guardrail-entity-naming-law.md:173, skills/ledger-schema-law/SKILL.md:1839, agents/area-maker.md:279 and agents/continuity-checker.md:300 still name ***Open Guard Reading Cut*** as the one grandfathered name; the ledgers (ledger-named-moves/_index.md:29, ledger-manuals/_index.md:26, _rename-map/PER-VRS.csv:2) say the move was renamed Lustrous Foible by the author on 2026-12-11 and that no name is grandfathered.
- skills/manual-and-weapon-style-law/SKILL.md:1022 says the reset restores first_area cells under manuals/, moves/ and personal/; tools/reset_story.py:602-632 also restores cultivation/manuals and cultivation/moves.
- ledger-character-hero/_index.md:185 and :188 say "the Primer moves of Section 3 are manual-borne pointers"; varya.md and aegon.md hold no "Primer" text (Grep 0 hits each).
- tools/manual_ledger_query.py:1233-1240 (a CMAN- or PCM- id in character-kits.csv is only ever "pending"), and :2221-2228 plus :2350 (resolve_manual docstring says MAN-, PER-, FND-; cmd_kit reads man['weapon_id']); code read, not run.

## Close of instance LX01

INSTANCE: LX01 | LANE: ALCA Mode B, ledger-facing | CATEGORY: 7
FILES: read in full 26 of 26 named in the launch prompt (9 of group A; 9 of group B named singly plus the 8 files of personal/ = 17 of group B). The three guardrails, the clean-slate command and the template ranges were read as well. NOT READ: none of my group.
Partly opened by instruction: _rename-map/PER-VRS.csv (all), _rename-map/BAS-SHS.csv (lines 1 to 8), cultivation/_rename-map/SIG-STR.csv (lines 1 to 6); names.json by small Grep windows only.
COUNTS: Critical 0 · Major 4 · Minor 5 · Info 5

Findings in order:
- Major LX01-F01 named-moves Kit row flag is stale (kits.csv exists with the VLA row).
- Major LX01-F05 ledger-manuals/_index.md and the design record say the cultivation axis is not generated; folder map and canonical headers omit it.
- Major LX01-F06 twelve cultivation kit rows (Hercules and Bison) sit in the weapon-axis character-kits.csv; validate shows them as "not yet generated".
- Major LX01-F07 Named-Move register Users cells name Varya, Aegon, the Redhaft Vanguard and the Azure Sky military as users whose entries hold no pointer back (15 of 71 rows).
- Minor LX01-F02 damaged section sign in the Kite Line row of the named-item register.
- Minor LX01-F08 characters.csv Tamsin Holt realm OPEN-AUTHOR against Senior Level 4 High in her ledger.
- Minor LX01-F09 Manual Ledger notes that claim a page showed or used moves (kit rows, _index.md ruling 13).
- Minor LX01-F10 _rename-map folders and names.json defined nowhere in canon; practice differs from the notes-cell rule. STRUCTURAL: yes.
- Minor LX01-F11 three stray stackdump files.
- Info LX01-F03, F04, F12, F13, F14.

Plain statement for the author: the Manual Ledger (ledger-manuals/, 2,564 files) was checked by the validate tool (1,848 files) and by the files named above, not file by file. Neither covered: the per-row text of the other ~2,500 CSVs, the two _rename-map folders (710 files) and names.json beyond the opened samples, kingdoms/azorion.csv, gale.csv and cultivation/kingdoms/* beyond the tool, and C-22 and C-10, which the tool does not implement (C-22 done by hand for the 69 registered rows only).

No instance edited any audited file. This log is the only file written.

