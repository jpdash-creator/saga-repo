# /run-canon-audit LS07 log (second run)

- Instance: LS07
- Run: /run-canon-audit of 2026-12-13 (read-only audit instance; this log is the only file written)
- Lane: ALCA Mode B, ledger-facing (base protocol section D)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Template: 2.1 Side Character (skills/ledger-schema-law/SKILL.md lines 114-383); Part 39 Area 41
- File group: ledger-character-side/selene-marrow.md, ledger-character-side/tamsin-holt.md
- Note: two Grep runs over story-memory also surfaced matching lines from session logs; they were not opened and nothing here rests on them.

## Reads and findings

READ IN FULL: .claude/story-memory/ledger-character-side/selene-marrow.md (961 lines)
READ IN FULL: .claude/story-memory/ledger-character-side/tamsin-holt.md (958 lines)

Checked with no finding: all fourteen sections present and in template order in both files; seven Section 11 blocks plus 11.3a and 11.4a; 291 Layer Register lines in each file; 13 Signatures each, table and tags agree; Tamsin N-A count 56 as tallied; index rows (lines 48, 49, 252, 253) agree on tier, status and date; characters.csv TAH and SLM realms agree; 13 members bound in the kingdom code; forbidden realm vocabulary: no hit (Phase 1 forbidden entities named only inside a prohibition at tamsin-holt.md:186); no written-history residue.

### LS07-F01 | Major | category 7 | STRUCTURAL: no
- File: ledger-character-side/selene-marrow.md:140 (element 5(c), item 7)
- Evidence: "ITEM 7 — TECHNICAL-REGISTER DEFAULT: YES, AND IT IS HER FIRST REACH."
- Wrong: Part 29 Rule 29.4.4.1a(b) and (e) (skills/narration-dialogue-and-social-interaction-law/SKILL.md:259, 265) require an item 7 entry to register a drop depth, a locked trigger or an exemption. The file has none of the three (no "drop depth", "29.4.4.1a" or OFF state anywhere), so how far her trade words fall away in social talk must be guessed. The rule calls this a ledger-completeness failure.

### LS07-F02 | Major | category 7 | STRUCTURAL: no
- File: ledger-character-side/tamsin-holt.md:302
- Evidence: "A petitioner without office reaching the floor stands at the HIGHEST depth and speaks all four spoken elements (1, 3, 4 and 5)"
- Wrong: the author's direction of 2026-10-06, ledger-people-society-faction/azure-sky-kingdom-state.md:542 (A16.3.4), says "the sovereign's full style is for royal ceremonies and is not spoken at a petition"; line 512 of that file says so again. The direction was not carried into this file.
- Also at: tamsin-holt.md:298-299 and 348-349; selene-marrow.md:290-295 (petition opens Layer 2; her own depth is element 1 only, so hers is the weaker case).

### LS07-F03 | Major | category 7 | STRUCTURAL: no
- File: ledger-character-side/tamsin-holt.md:855 (Section 11.5)
- Evidence: "the warm-hall doctrine ..., the shadowless clerestory light, the docket rhythm (signet-court.md §5.1 structural portions)"
- Wrong: ledger-worlds-location/signet-court.md Section 5.1 (lines 75-79) holds none of this; 5.2 has only a heated hall, undirected light and bells. No location file has a docket rhythm or the "Binding staff consequence" (dressing lighter than the weather). The hall's registered code (signet-court.md:113) is the palace block, not the "working code" described here. Grep of ledger-worlds-location for "lighter than|clerestory|docket rhythm|shadowless": no relevant hit.
- Also at: tamsin-holt.md:20 (stated as physical description, no OPEN mark), 606, 645 (L23-DRESS-99), 768 (L36-TEXTURE-01), 859.

### LS07-F04 | Minor | category 7 | STRUCTURAL: no
- File: ledger-character-side/selene-marrow.md:200
- Evidence: "Tier 3 active (any Tier 4 peak domains are named in the Phase 1 technology profile)"
- Wrong: ledger-worlds-kingdom-state/azure-sky-kingdom.md:35 says "no domain is above Level 3 in the Phase 1 technology profile; any Tier 4 peak domain would be added by author ruling". Minor: her own tier is unset.

### LS07-F05 | Minor | category 7 | STRUCTURAL: no
- File: ledger-character-side/tamsin-holt.md:319
- Evidence: "Any military addressee — Marshal-Lieutenant, courier, guard on the hall's own door ... the forms in this row stay [AUTHOR-PENDING]"
- Wrong: stale for Marshal-Lieutenant. azure-sky-kingdom-state.md:565 carries an [ASKED] court form, "Marshal-Lieutenant" / "Marshal-Lieutenant Farrow" (MA.7, MA.10), and Farrow works in Holt's hall. Minor: the effect is a needless stop, not invention.

### LS07-F06 | Minor | category 7 | STRUCTURAL: no
- File: ledger-character-side/selene-marrow.md:414
- Evidence: "the E-numbers cited in this ledger are its own numbered evidence points"
- Wrong: no numbered evidence list exists in the file; E1 to E11 are cited some forty times as [DERIVED] evidence (Part 39 Rule 39.45.1.2), several with no inline gloss. A pointer to a list that is not there.
- Also at: tamsin-holt.md:481 ("F6", undefined).

### LS07-F07 | Info | category 7 | STRUCTURAL: no
- File: ledger-character-side/selene-marrow.md:435
- Evidence: "[ASKED] ... (concept text: \"she sits when her feet hurt\""
- Observation: several [ASKED] lines quote "concept text" that the registered concept block at line 419 does not contain (feet hurting; the bell-timed eating, line 475; "that will not hold", line 529; "the same in both places", line 655). The block may be a shortened form of the interview text.

### LS07-F08 | Info | category 7 | STRUCTURAL: no
- File: ledger-character-side/selene-marrow.md:98
- Evidence: "The first, third, fourth and fifth are Layer L06, L10 and L15 conduct"
- Observation: the fifth item listed is B39-L02-THREAT-08, Layer L02.

## FOR ANOTHER INSTANCE
- ledger-character-side/isolde-farrow.md:633 and 845 carry the same "staff consequence" as LS07-F03.
- ledger-people-society-faction/azure-sky-kingdom-state.md: A16.2/A16.3 text and line 512 still put the style at a petition against A16.3.4 (line 542); line 300 names a "Signet Court's own working code" that the location file does not register.
- ledger-character-side/_index.md:211 says an unruled reading of the queen calling her "Tamsin" sits in her address block; tamsin-holt.md Section 7 has no such item.

## Totals
Critical 0, Major 3, Minor 3, Info 2. Unread in group: none.
