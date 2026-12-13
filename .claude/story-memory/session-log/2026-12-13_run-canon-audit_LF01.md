# /run-canon-audit 2026-12-13 (second run) : instance LF01 log

- INSTANCE: LF01
- LANE: ALCA Mode B, ledger-facing (section D of the base protocol)
- CATEGORY: 7 (Ledgers and specs)
- DATE: 2026-12-13
- FILE GROUP (under `E:\Code\saga-repo\.claude\story-memory\`):
  1. `ledger-people-society-faction\_index.md` (LF01 owns the both-way check against the entity files)
  2. `ledger-people-society-faction\azure-sky-kingdom-state.md`
  3. `ledger-people-society-faction\azure-sky-military.md`
  4. `ledger-people-society-faction\aster-house.md`
  5. `ledger-people-society-faction\azure-crafters-concord.md`
  6. `ledger-people-society-faction\redhaft-vanguard.md`
  7. `ledger-society-information\world-and-star-system-names.md` (new file, added by the second-run protocol)
- Templates: 2.6 Faction, 2.11 Registry entry, 3.4 Information (`skills/ledger-schema-law/SKILL.md`)
- Read-only run: no audited file is edited; this log is the only file written.
- Note: several Grep calls timed out during cross-reference checks and were re-run narrower.

## Reads

READ IN FULL: ledger-people-society-faction\_index.md (103 lines)
READ IN FULL: ledger-society-information\world-and-star-system-names.md (60 lines)
READ IN FULL: ledger-people-society-faction\aster-house.md (150 lines)
READ IN FULL: ledger-people-society-faction\azure-crafters-concord.md (103 lines)
READ IN FULL: ledger-people-society-faction\redhaft-vanguard.md (110 lines)
READ IN FULL: ledger-people-society-faction\azure-sky-kingdom-state.md (730 lines)
READ IN FULL: ledger-people-society-faction\azure-sky-military.md (857 lines)

## Findings (Critical 0, Major 0, Minor 11, Info 1)

Paths below are under `.claude\story-memory\`; MIL = `ledger-people-society-faction\azure-sky-military.md`, KS = `...\azure-sky-kingdom-state.md`.

- LF01-F01 | Minor | cat 7 | MIL:73 (also at 424, 554, 350, 846) | "No corporal, lieutenant, captain, major, colonel or brigadier of either order is named anywhere in canon" | Contradicted by MIL:71 (Captain Elowen Tregear). MIL:554 says no soldier below Sword-Sergeant is named (MIL:73 names seven). MIL:350 and 846 say no officer is named for the Wing post (MIL:315 records the 2026-10-22 ruling naming Vale and Stavik). Lower severity: the current fact stands beside each stale line. STRUCTURAL: no
- LF01-F02 | Minor | cat 7 | MIL:834 (also at 207, 448, 793, 847) | "nine commissioned ranks, six non-commissioned ranks" | Stale restatements: the commissioned table has eight rows; MIL:207 says nine rulings (header has ten); MIL:448 says seven address items open (A5 closed, MIL:761); MIL:793 says three bound Wing members (the Wing file line 235 says four); MIL:847 says retired terminology is in two character files (MIL:430: no ledger carries the word). STRUCTURAL: no
- LF01-F03 | Minor | cat 7 | MIL:425 (also at 172) | "the prose gives these men no rank at all — Sword-Sergeant Vale addresses each by his given name" | Clean-slate residue: the story is unwritten. MIL:172 says "the story's own text calls such a body a patrol". STRUCTURAL: no
- LF01-F04 | Minor | cat 7 | KS:42 | "Military Capacity (Part 16 ranks): Not yet established — to be defined in prose" | KS section 7.4 and the whole military file establish the military. STRUCTURAL: no
- LF01-F05 | Minor | cat 7 | KS:170 | "listed once, under Weapon Arsenal (§2)" | Weapon Arsenal is in Section 3 (KS:62). Broken internal pointer. STRUCTURAL: no
- LF01-F06 | Minor | cat 7 | KS:409 | "§7.10 records that 'the law counted her seal a signature entire'" | Section 7.10 (KS:200-210) holds no such sentence; it reads "the signet seal is a co-equal signing act in law". Quotation of a removed source. Also at ledger-character-hero\varys.md:333. STRUCTURAL: no
- LF01-F07 | Minor | cat 7 | KS:147-154 (also at 72) | "The kingdom is bound by the following canonical oaths and agreements" | The list omits the Southern March Framework, which ledger-people-society-affiliation\_index.md:53 records as Active with Azure Sky a party (ledger-worlds-location\nine-suns-continent.md:201 the same). KS:72 says relationships with other kingdoms are not established. STRUCTURAL: no
- LF01-F08 | Minor | cat 7 (AL-10) | KS:93 | "Depth Standard: Breadth-and-Depth per Part 28 Area 17.3 — full narrative depth" | Section 7 has no private-reality, signature-methods or recruitment axis, none read as open, and no axis-completeness line (Part 28 17.2 makes all eleven mandatory; the faction index row 84 says full depth). Lower than Major: the code block covers part of methods and induction. STRUCTURAL: no
- LF01-F09 | Minor | cat 7 | ledger-people-society-faction\aster-house.md:100 | "Forms ruled; the entry stays OPEN-AUTHOR" | KS:560 and KS:710 record that the Healer Prime row was placed on 2026-10-18; only the form with a name and the officers' forms stay open. STRUCTURAL: no
- LF01-F10 | Minor | cat 7 (AL-4) | ledger-people-society-faction\azure-crafters-concord.md:11 | "Sections 1–5 follow the Part 37 template exactly" | They do not: no Category Code, Scale Code, Succession, Charter Principles, FPT, Peak FPT, Special Status or Economy fields. The missing fields themselves are lawful until the next Gate 2 touch (schema-law guardrail); the claim is wrong. STRUCTURAL: no
- LF01-F11 | Minor | cat 7 (AL-5) | ledger-society-information\world-and-star-system-names.md:6 | "Last Updated: 2026-12-12" | Its registry row (ledger-society-information\_index.md:42) reads 2026-12-13. STRUCTURAL: no
- LF01-F12 | Info | cat 7 | KS:5 | "Scale Code (Part 22): Kingdom-scale; sub-continental; single-world" | Not an SCL code (Part 22 Area 2.3 gives SCL-5 for Kingdom). Older layout is kept by the 2026-12-12 ruling. STRUCTURAL: no

## Checks that passed

- Faction index both ways: 12 rows and 12 entity files; dates, versions, FPT and CS%/TS% cells agree with the file headers and the two kingdom-state files; lore registry has 12 rows.
- AL-6: no forbidden realm term in the seven files.
- Clean slate: Events Logs empty in all five entity files and the information entry; other Gate and "on the page" hits are rules or plan references.
- Collective code values (L19) quoted in KS match the member character files; Redhaft and military Named Moves have their 12 register rows; Aster moves exist in the Manual Ledger; Part 22 regiment and corps rows exist; Northern Accord two-hour rule agrees.
- World and star system names: hidden marks present on the location ledgers' containing fields (exceptions noted below); Part 28 17.3 stub rule satisfied.
- Recorded open items (A16.8 item 16 on the full style at petitions, A1 to A7, OPEN-AUTHOR cells) not reported.

## Not verified (outside the read set; targeted checks only)

- Chapter Spec section citations in redhaft-vanguard.md and aster-house.md were sampled, not all opened.

## FOR ANOTHER INSTANCE

- ledger-society-information\_index.md:6 header "Last Updated: 2026-12-11" is older than its row (2026-12-13).
- ledger-worlds-location\saha.md:26 Containing Star System carries no hidden mark, unlike the other location files.
- ledger-character-hero\varys.md:333 carries the quotation of LF01-F06.

NOT READ: none of the file group.
