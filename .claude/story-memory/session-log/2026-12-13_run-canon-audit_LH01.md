# /run-canon-audit 2026-12-13: instance LH01 log

- Instance: LH01
- Lane: ALCA Mode B, ledger-facing (section D of the base protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- File group (under `.claude/story-memory/ledger-character-hero/`): `_index.md`, `aalia.md`, `aeries.md`
- Extra ownership: the hero index (all eight rows against the eight hero files; the other six files were only Grepped for header, level and identity lines, not read).
- Templates: Part 37 Area 2.3 Hero on 2.1 Side Character and 2.11 Registry entry; Sections 11 and 12 per Part 39 Area 41.
- Mode: read-only. This file is the only file written.

READ IN FULL: .claude/story-memory/ledger-character-hero/_index.md (195 lines)
READ IN FULL: .claude/story-memory/ledger-character-hero/aalia.md (1086 lines)
READ IN FULL: .claude/story-memory/ledger-character-hero/aeries.md (1084 lines)

## Findings

All are category 7. None is structural.

### LH01-F01 (Minor) _index.md:31-38
"| 2026-12-11 |" in the Last Updated column of all eight rows. All eight hero files read `**Last Updated:** 2026-12-12` (line 8 of each). The index row and its file disagree (AL-5). Also at: the Last Lore Update column, lines 188-195. STRUCTURAL: no.

### LH01-F02 (Minor) _index.md:121
"`varys.md` and `valia.md` each also carry the earlier **Part 29 Area 13** *How Others Address* block". `aalia.md:278` and `aeries.md:297` also carry a "Relational Address Standards ... (Part 29 Area 13)" block. STRUCTURAL: no.

### LH01-F03 (Minor) _index.md:115
"**one hero-side item remains open for the author**: **Aegon's dragon-kinship structure**". The pending table of the same file (lines 50-81) lists many open hero-side items, Part 29 register items among them (lines 53, 54, 68, 69, 70). Stale count. STRUCTURAL: no.

### LH01-F04 (Minor) aalia.md:29
"a `[DERIVED]` drop-depth that is a proposal flagged for author confirmation at Check #21". The flag was ruled `[KEEP PROFILE]` on 2026-10-19 and closed (`aalia.md:92`, `:94`; `_index.md:65` "(closed)"). STRUCTURAL: no.

### LH01-F05 (Minor) aalia.md:970
"Queen Aalia is one of its **five bound members**". `ledger-people-society-faction/gale-kingdom-state.md:155` lists seven members currently bound (Aeries, Aalia, Aegon, Brannic Ost, Vaneth, Gunnar Stavik, Magnus Dalsen). Also at: `aeries.md:981`. STRUCTURAL: no.

### LH01-F06 (Minor) aeries.md:498
"The formal pair at `L35-PAIR` is registered untested." `aeries.md:868` reads "`B39-L35-PAIR` — [N-A] Layer L35 is retired", and `_index.md:111` records no pair. STRUCTURAL: no.

### LH01-F07 (Minor) aeries.md:156
"consistent with his wind and gravity affinity style". He holds one affinity, Sovereignty (Wind); line 151 reserves Gravity for later Phases. STRUCTURAL: no.

### LH01-F08 (Minor) aeries.md:975
"**Aeries → mentors / rivals:** `[N-A]` — none established in canon". Part 42 (`skills/manual-and-weapon-style-law/SKILL.md:1104`) gives him a personal manual "from his master (`PER-AER-01`, source `MEN`)", and `ledger-manuals/character-kits.csv:11` reads "MEN:master of Aeries". The ledger records no master anywhere. Also at: `aeries.md:275` (Mentor(s): "Not yet established"). Minor, not Major: the kit pointer at line 187 still leads to the source. STRUCTURAL: no.

### LH01-F09 (Minor) aalia.md:485
The "PHASE 1 SETUPS CARRIED" block lists Rows 4 and 10 only. Part 30 setups row 13 (the hidden edge) is carried by "The four adult rulers", and `varys.md:584` lists it. Also at: `aeries.md:474`. `valia.md:588-589` shows the same two rows only (outside this group). Rows 11 and 12 also name the four rulers and no ruler file lists them (observation, not scored). STRUCTURAL: no.

### LH01-F10 (Minor) aalia.md:131
"**Meridian Root (Part 4):**" and line 138 "**Combat Level Advantage (Part 3/5):**". The template says field names are unchanged: "Meridian Root (Part 3 Area 5)" (Part 37 line 420; Part 4 line 522 agrees) and "Combat Level Advantage (Part 16 Rule 16.16.4.2)" (line 166). Also at: `aeries.md:148`, `:155`, and the same two labels in the other six hero files (Grep). STRUCTURAL: no.

### LH01-I01 (Info) aalia.md:27
"Sovereignty — Space, Level 8" is named among the determinants of her present speech. Level 8 is the ceiling; the current level at Ruler is lower (line 132; Part 4 Area 1.4 lines 548-555, which also rules that a recorded level reads as a ceiling).

### LH01-I02 (Info) _index.md:33
"Second in S6 under World Tree". Part 30 line 138 allows "S6, or the S6 → S7 transition". Also at line 36.

### LH01-I03 (Info) aeries.md:126
An interruption nuance is "raised as a possible Part 39 refinement for the author's sign-off, not applied" and has no row in the pending table of `_index.md`. It is not marked as a flagged item, so the table rule may not reach it.

## Checked and clean

- AL-6: no forbidden realm term in the three files.
- Index rows against the eight files: entity file, status, CS%/TS%, current level, version, total of 8 agree; end-states match Part 30 lines 136-143. Registration table: signature counts, layer counts and immutable counts agree for the heroes Grepped; Evolution Entry counts agree with the Lore registry.
- aalia and aeries: ages and birth years against the calendar table; end-state levels and ages; Manual Kit lines against `character-kits.csv`; court names against `_tier-d.md`; Motive Seed source in Chapter Spec 1.1.1.005; 18 and 14 Signatures tally with 11.2; drift trigger classes against Part 39 Area 42.2; Sections 10, 12 empty to headers; Section 13 story-start.
- Clean-slate residue: none found.

## NOT READ

None in the file group.

## FOR ANOTHER INSTANCE

- `ledger-people-society-faction/gale-kingdom-state.md:182` still says Aalia's 11.5 records the binding as "BLOCKED on this block's absence"; `aalia.md:971` records it closed (line 153 has the same wording).

## Counts

Critical 0, Major 0, Minor 10, Info 3.
