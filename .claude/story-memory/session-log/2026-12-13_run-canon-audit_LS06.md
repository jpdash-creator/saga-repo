# /run-canon-audit (second run) 2026-12-13 — instance LS06 log

- INSTANCE: LS06
- LANE: ALCA Mode B, ledger-facing (base protocol section D)
- CATEGORY: 7 (Ledgers and specs)
- DATE: 2026-12-13
- TEMPLATE: ledger-schema-law 2.1 Side Character; Part 39 Area 41
- FILE GROUP (each read in full), under `.claude/story-memory/ledger-character-side/`:
  1. maren-cole.md
  2. ossian-kade.md
- `_index.md` of the folder belongs to another instance; targeted reads of the rows for these two only.
- Mode: read-only; this log is the only file written.
- DISCLOSURE: the header read of the first run's LS06 log used a 25-line limit and ran past the first `## ` line, showing its Status and Sweeps sections (no finding entries). The findings below were worked from the files themselves.

READ IN FULL: .claude/story-memory/ledger-character-side/maren-cole.md (995 lines)
READ IN FULL: .claude/story-memory/ledger-character-side/ossian-kade.md (957 lines)
NOT READ: none.

## Sweeps and checks

- AL-6: forbidden realm vocabulary, 0 hits in both files.
- Clean-slate residue tokens judged: rule text, schema labels and spec-as-plan references only. No record of written prose found. Kade §12 2026-10-23 ruling cites Chapter Spec 1.1.1.009 Area 06 as a plan; the spec plans that act (spec lines 789, 1066). Lawful.
- Dimension lines 291 in each file; ASKED 15 / 16 and N-A 32 / 32 agree with the stated tallies. 12 Signatures, layer spreads and 2 immutables agree with `_index.md` lines 245-246.
- Index rows 41-42, Manual Ledger `characters.csv` rows 10-11 and `character-kits.csv` rows 27-28 agree with the files.
- AL-10: character lore axes are the schema fields (Part 28 Area 17.2); all present, open ones marked.

## Findings (all category 7)

**LS06-F01 — Minor — STRUCTURAL: no**
ossian-kade.md:150. Quote: "`B39-L04-BREATH-99` — *audible on effort and unmanaged even at rank".
No such code: L04 has no BREATH dimension. The line is `B39-L01-BREATH-99` (ossian-kade.md:408; Part 39 catalog `L01-BREATH`, SKILL.md:545). It is named as a friction-beat source an agent would look up.

**LS06-F02 — Minor — STRUCTURAL: no**
maren-cole.md:141. Quote: "has converted the immutable Signature's blind spot into a secret and broken it."
`B39-L02-BLIND-99` is not immutable. Only `L10-REFUSE-99` and `L23-ROUTINE-99` are (maren-cole.md:431, 820, 826).

**LS06-F03 — Minor — STRUCTURAL: no**
maren-cole.md:901-906; also at ossian-kade.md:859-864. Quote: "**Deviation seam — `L19-SEAM-99`:** access".
Section 11.5 lacks the template line `Rank modulation (L19-RANKMOD)` (ledger-schema-law SKILL.md:312; Part 39 SKILL.md:5916). The other 15 side files carry it. Schema drift, rated Minor because the value stands in 11.1.

**LS06-F04 — Minor — STRUCTURAL: no**
maren-cole.md:871; also at ossian-kade.md:829. Quote: "| The enthusiasm room | The number: stated flatly at the peak".
Section 11.4 uses its own contexts instead of the eight registered ones (ledger-schema-law SKILL.md:306; Part 39 SKILL.md:150, 5894-5901). Child, subordinate, ceremony and observation have no row.

**LS06-F05 — Minor — STRUCTURAL: no**
ossian-kade.md:324. Quote: "the row of this block for her is routed to A16.5 and stays `[AUTHOR-PENDING]`".
The term is now filled: azure-sky-kingdom-state.md:565 gives "Marshal-Lieutenant Farrow" `[ASKED]` for court and service (MA.7, MA.10), and A16.8 item 12 (line 705) says military address is written. isolde-farrow.md:321-322 agrees.

**LS06-F06 — Minor — STRUCTURAL: no**
ossian-kade.md:20. Quote: "cultivation realm and technology tier (§2, supplied by the author".
Technology Tier was not supplied; §2 line 171 reads "Not yet established — author will supply." Same line calls Ruler Level 2 "near the top of the Mortal Tier 2 ladder"; Ruler is the fourth of five realms and Level 2 of nine (line 166; Part 3: Ruler 30 to 47.5, Monarch top 93).

**LS06-F07 — Minor — STRUCTURAL: no**
ossian-kade.md:27; also at 84, 97, 101, 119. Quote: "`[DERIVED]` and flagged for author confirmation".
Menu items 1 and 5 were ruled `[KEEP PROFILE]` on 2026-10-17 (lines 98, 120, "The flag on this value is closed"). The open flags remain and invite a second question.

**LS06-F08 — Minor — STRUCTURAL: no**
maren-cole.md:238; also at ossian-kade.md:174. Quote: "no advantage beyond that bound is available to anyone".
Stale against Part 3: limit break (Area 7.5, cultivation-power-and-lifespan-law SKILL.md:1386-1408) lifts up to 10 minor steps (hero 20) before the 3-Level Rule reads the gap, and a hero's advantage moves it (line 1359). The paragraph's list of modifiers omits limit break.

**LS06-F09 — Minor — STRUCTURAL: no**
maren-cole.md:408. Quote: "a function moved to her from the retired \"Master of Charters\" office".
azure-sky-kingdom-state.md:119: no office named "Master of Charters" exists. The "retired Paired Council caucus structure" (same line; also ossian-kade.md:349) is design history written as in-world history.

**LS06-F10 — Minor — STRUCTURAL: no**
ossian-kade.md:851; also at 247-249. Quote: "**Kade → Marshal-Lieutenant Isolde Farrow (his second).**"
Marshal-Lieutenant Bastion Crowe, the Grand Marshal's standing second in the Skysworn (azure-sky-military.md:213, 362), appears nowhere in this file. §7 and 11.4a carry no cell for him.

**LS06-F11 — Info — STRUCTURAL: no**
maren-cole.md:325-327; also at ossian-kade.md:264-266. Quote: "is this scene a formal court opening or a petition?"
Neither block points to azure-sky-kingdom-state.md A16.3.4 and open item 16 (lines 540-542, 709: stop and ask at a petition or court opening). The open question itself is the author's and lawful.

**LS06-F12 — Info — STRUCTURAL: yes**
maren-cole.md:972; also at ossian-kade.md:934. Quote: "**Debts and limits:** OPEN-AREA".
The same section says every field reads `none recorded at story start` (schema SKILL.md:122), while guardrail-ledger-schema-law says a field the template gains is written `OPEN-AREA`. Two rules give different tokens for this cell.

**LS06-F13 — Info — STRUCTURAL: no**
ossian-kade.md:910. Quote: "an immutable whose end condition is not `-01` may want review".
Entry C1's flag was answered by the later `L34-END-05` fence ruling (line 606), but §12 holds no superseding entry saying so.

COUNTS: Critical 0, Major 0, Minor 10, Info 3.

## FOR ANOTHER INSTANCE

- ledger-character-side/_index.md:296 asks Tier A files for a "Termination Plan" under Part 19 Rule 19.9.3.2; that rule (side-character-law SKILL.md:364) asks for no plan, template 2.1 has no such field, and neither of my files has one.
- ledger-character-side/_index.md:320-321: the "Depth-Test Certification" cells for Kade and Maren hold classification notes, not a certification.
- The F08 sentence and the F04 custom 11.4 rows are likely in other side files (12 of 17 lack the template context rows).

## Limits of verification

- Some repo-wide Grep calls timed out; they were rerun on single files where a finding depends on them.
- Not verified: the Part 31 Area 21 ranges and Part 8 rule numbers quoted in Section 2, and the full Rule 39.41.5.2 owed-beat list.
